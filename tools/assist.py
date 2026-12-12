#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
# Wasl - a verifiable nasab. Copyright (C) 2026 Hendra Saputra.
"""Draft with a local model, verify with Wasl's own checks, escalate only what fails.

Most of this project's text work is bulk and mechanical: translating hundreds of short
English lines into Indonesian and Malay, pulling formula sentences ("wa-ummuhu X bint Y")
out of thousands of pages, sorting candidates into yes and no. A large hosted model does it
well and expensively. A small local model (Qwen or Gemma on Ollama) does it for nothing, fast, and
less reliably. This module lets the small one do the bulk and makes its unreliability
harmless:

  1. SHRINK THE CONTEXT FIRST. A model sees a page slice, never a book (`window`). Context
     is most of the cost of any model call, and a short context also makes a small model
     more accurate.
  2. DRAFT LOCALLY. Temperature 0 and thinking off: the same input gives the same output,
     and a one-line translation takes about a second.
  3. VERIFY EVERY DRAFT, with deterministic checks built from nasab.py: the Arabic is
     verbatim on the page, the [[term]] markup and {count} placeholders survived, numbers and
     transliterated names are unchanged, the output is in the language asked for.
  4. RETRY ONCE WITH THE FAILURES FED BACK, then ESCALATE: write a minimal pack - the slice,
     the task, the failed draft, the reasons - to .cache/assist/escalate.jsonl. Only that
     reaches the large model or a person. `python3 tools/assist.py escalations` prints it.
  5. CACHE everything by (task, model, prompt), so a rerun costs nothing.

Nothing here writes to people.jsonl, claims.jsonl or any content file. Drafts go to drafts/
(gitignored) for a person to approve - CLAUDE.md rule 6: model proposes, script verifies,
human approves. Passing verification means a draft is not wrong in any way a script can see;
it does not mean it is right. A translation can keep every marker and still be bad Malay.

    python3 tools/assist.py check                       is the local model there and sane?
    python3 tools/assist.py translate-learn --lang id   draft the learning section in Indonesian
    python3 tools/assist.py extract-mothers IbnSad 3:5 3:30
    python3 tools/assist.py review-sheet --lang id      the passed drafts, for one review pass
    python3 tools/assist.py audit-summaries             verify the committed id/ms translations
    python3 tools/assist.py escalations [--clear]       what the local model could not do
    python3 tools/assist.py stats                       what ran where, and what it saved

Stdlib only. Settings: WASL_OLLAMA (default http://localhost:11434), WASL_LOCAL_MODEL
(default qwen3.5:9b).
"""
import collections, hashlib, json, os, re, sys, time, urllib.error, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path[:0] = [HERE, ROOT]
import nasab

OLLAMA = os.environ.get("WASL_OLLAMA", "http://localhost:11434")
MODEL = os.environ.get("WASL_LOCAL_MODEL", "qwen3.5:9b")
CACHE = os.path.join(ROOT, ".cache", "assist")
DRAFTS = os.path.join(ROOT, "drafts")


# ------------------------------------------------------------------------------ the model
class LocalUnavailable(RuntimeError):
    """Ollama is not running, or the model is not pulled."""


def generate(prompt, model=MODEL, fmt="json", timeout=300):
    """One completion from the local model: (text, {prompt_tokens, tokens, seconds}).

    Temperature 0 so a draft is reproducible, and thinking off: with it on, Gemma 4 spent
    ~575 tokens reasoning before a one-sentence answer; with it off, 26 tokens in 0.9s."""
    body = {"model": model, "prompt": prompt, "stream": False, "think": False,
            # capped: in JSON mode qwen3.5 can run on until the timeout; a cut-off answer
            # fails to parse and is retried, which beats a five-minute stall
            "options": {"temperature": 0, "num_predict": 1024}}
    if fmt:
        body["format"] = fmt
    t = time.time()
    try:
        req = urllib.request.Request(f"{OLLAMA}/api/generate", data=json.dumps(body).encode(),
                                     headers={"Content-Type": "application/json"})
        r = json.load(urllib.request.urlopen(req, timeout=timeout))
    except (urllib.error.URLError, OSError) as e:
        raise LocalUnavailable(f"no answer from {OLLAMA} ({e}) - is `ollama serve` running?")
    if "error" in r:
        raise LocalUnavailable(r["error"])
    return r["response"], {"prompt_tokens": r.get("prompt_eval_count", 0),
                           "tokens": r.get("eval_count", 0), "seconds": round(time.time() - t, 2)}


# ------------------------------------------------------------------------------ accounting
def tokens(s):
    """A rough count of what text would cost a large hosted model. Arabic tokenises far worse
    than English (about 2.5 characters a token against 4), which is why shrinking an Arabic
    context matters more than shrinking an English one."""
    arabic = len(re.findall(r"[ء-ي]", s))
    return round(arabic / 2.5 + (len(s) - arabic) / 4)


def _ledger(row):
    os.makedirs(CACHE, exist_ok=True)
    with open(os.path.join(CACHE, "ledger.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def _key(task, prompt):
    return hashlib.sha256(f"{task}\0{MODEL}\0{prompt}".encode()).hexdigest()[:24]


def _cached(task, prompt):
    p = os.path.join(CACHE, "answers", _key(task, prompt) + ".json")
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else None


def _store(task, prompt, answer):
    d = os.path.join(CACHE, "answers")
    os.makedirs(d, exist_ok=True)
    json.dump(answer, open(os.path.join(d, _key(task, prompt) + ".json"), "w", encoding="utf-8"),
              ensure_ascii=False)


# ------------------------------------------------------------------------------ the loop
Result = collections.namedtuple("Result", "ok value errors via")


def run(task, prompt, verify, parse=json.loads, model_call=None, pack=None):
    """Draft, verify, retry once with the failures, else escalate. Returns Result.

    `verify(value)` returns a list of error strings; empty means the draft passed. `pack` is
    what a person or a large model would need to finish the job by hand - keep it to the
    minimum: the slice, not the book. `model_call` is for tests, to stand in for Ollama."""
    call = model_call or (lambda p: generate(p))
    hit = _cached(task, prompt)
    if hit is not None:
        # re-verified, never trusted: the checks get stricter, and a draft that passed an
        # older version must pass this one or be drafted again
        try:
            if not verify(hit):
                return Result(True, hit, [], "cache")
        except (ValueError, KeyError, TypeError):
            pass
    errors, draft, attempt_prompt = [], None, prompt
    for attempt in (1, 2):
        text, stats = call(attempt_prompt)
        try:
            draft = parse(text)
            errors = verify(draft)
        except (ValueError, KeyError, TypeError) as e:
            draft, errors = text, [f"could not read the answer: {e}"]
        _ledger({"task": task, "attempt": attempt, "ok": not errors, **stats,
                 "large_tokens_avoided": 0 if errors else tokens(prompt) + tokens(text)})
        if not errors:
            _store(task, prompt, draft)
            return Result(True, draft, [], "local" if attempt == 1 else "local-retry")
        # the second attempt is told exactly what failed: cheaper than a fresh guess
        attempt_prompt = (prompt + "\n\nYour previous answer was rejected for these reasons. "
                          "Fix them and answer again in the same format:\n- " + "\n- ".join(errors))
    os.makedirs(CACHE, exist_ok=True)
    with open(os.path.join(CACHE, "escalate.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps({"task": task, "pack": pack or prompt, "draft": draft,
                            "errors": errors}, ensure_ascii=False) + "\n")
    return Result(False, draft, errors, "escalated")


# ------------------------------------------------------------------------------ verifiers
# Each returns a list of failures, empty if the draft passes. They see only text, so each
# proves something narrow; together they catch what a small model gets wrong most often.
MARKUP = re.compile(r"\[\[[^\]]+\]\]|\{[a-z]+\}")
NUMBER = re.compile(r"\d+(?:[.,:]\d+)*")
# a transliterated name or term carries a macron, an underdot or an ayn/hamza - English and
# Indonesian words do not, so these must come through a translation untouched
TRANSLIT = re.compile(r"[\w-]*[āīūḥṣḍṭẓʿʾĀĪŪḤṢḌṬẒ][\w-]*")
ARABIC_RUN = re.compile(r"[ء-ي][ء-ي\u064B-\u0652\s]*[ء-ي]")
ENGLISH = set("the of and to is are was were which that this with from for not by be as "
              "it its at an or but have has".split())
# Common function words of each language. Calibrated against the 824 committed summary
# translations: a shorter list called correct lines ("Ia lahir tiga belas tahun setelah Tahun
# Gajah") not Indonesian. A checker that cries wolf gets ignored, so it is tuned on known-good
# text, and test_assist.py keeps it rejecting the real failures.
_SHARED = ("yang dan dari di ini itu dengan untuk tidak atau pada ke juga sebuah satu dia mereka "
           "kami kita sebelum kepada agar tanpa bagaimana oleh akan sudah telah maka lalu "
           "kemudian bagi hingga sampai seperti dalam atas antara para seorang ada lebih "
           "tiga dua empat lima tahun anak putra putri ibu ayah saudara nama hari ketika "
           "beliau baginda diri")
TARGET = {"id": set((_SHARED + " ia setelah bahwa karena saat adalah kata sesudah").split()),
          "ms": set((_SHARED + " selepas bahawa kerana ialah perkataan semasa sesudah putera "
                     "puteri daripada").split())}
# the words a grammar class uses; a translation that renders "noun" any other way has gone
# off the vocabulary the learner meets in the Terms part
GLOSSARY = {"noun": ("isim", "kata benda"), "verb": ("fiil", "fi'il", "kata kerja"),
            "particle": ("huruf", "partikel")}


def _marks(text):
    """[[key|display]] as [[key; {placeholder} whole. The display text after | is what the
    reader sees, so it is translated; the key and the placeholder are code, and are not."""
    return collections.Counter(m.split("|")[0].rstrip("]") if m.startswith("[[") else m
                               for m in MARKUP.findall(text))


def markup_kept(src, out):
    a, b = _marks(src), _marks(out)
    return [] if a == b else [f"markup changed: lost {list((a - b).elements())}, "
                              f"added {list((b - a).elements())}"]


def numbers_kept(src, out):
    a, b = collections.Counter(NUMBER.findall(src)), collections.Counter(NUMBER.findall(out))
    return [] if a == b else [f"numbers changed: {sorted(a)} became {sorted(b)}"]


# Religious and calendar words that Indonesian and Malay write in their own standard spelling.
# Accepted only from this list, so a proper name still has to come through with its
# diacritics: "Ibn Ajurrum" for Ibn Ājurrūm stays a failure. Each entry was read in the
# committed summary translations before it was added; add to it the same way.
LOCALISED = {
    "jāhiliyya": ("jahiliah", "jahiliyah"), "ramaḍān": ("ramadan",), "iḥrām": ("ihram",),
    "muḥarram": ("muharram", "muharam"), "qurashī": ("quraisy",), "dīnār": ("dinar",),
    "shūrā": ("syura",), "rakʿa": ("rakaat", "rakaah"), "takbīr": ("takbir",),
    "zakāt": ("zakat",), "ʿumra": ("umrah",), "muhājir": ("muhajir",), "baṣra": ("basrah",),
    "qāḍī": ("kadi", "kadhi", "qadi"), "shawwāl": ("syawal", "syawwal"),
    "shaʿbān": ("syaaban", "syakban", "syaban"),
}


def names_kept(src, out):
    """Every transliterated name or term in the source survives: exactly, or as the singular of
    an English plural (Hāshimīs -> Hāshimī), or without a nisba -ī (Ḥimyarī -> Ḥimyar), or in a
    standard local spelling from LOCALISED. Case is ignored."""
    low = out.lower()

    def kept(w):
        w = w.lower()
        forms = {w, w[:-1] if w.endswith("s") else w}
        forms |= {f[:-1] for f in list(forms) if f.endswith("ī")}
        return any(f in low for f in forms) or any(
            loc in low for f in forms for loc in LOCALISED.get(f, ()))
    gone = sorted(w for w in set(TRANSLIT.findall(MARKUP.sub(" ", src))) if not kept(w))
    return [f"transliterated words lost or altered: {gone}"] if gone else []


_lexicon = None


def lexicon():
    """Every transliterated word this project already spells: names and kunyas in the data,
    the terms, the lessons, the summaries. Built once. A transliteration in a draft that is
    not in here is one the model made up."""
    global _lexicon
    if _lexicon is None:
        text = []
        for name in ("people.jsonl", "claims.jsonl"):
            text.append(open(os.path.join(ROOT, name), encoding="utf-8").read())
        # not summaries_i18n.py: those are translations, and a translation must not be the
        # authority for its own spelling - the audit of them would vouch for itself
        for name in ("lessons.py", "summaries.py", "roots.py"):
            text.append(open(os.path.join(HERE, name), encoding="utf-8").read())
        _lexicon = {_bare(w) for w in TRANSLIT.findall("\n".join(text))}
        _lexicon |= {loc for locs in LOCALISED.values() for loc in locs}
    return _lexicon


def _bare(w):
    """A word without the article, Indonesian/Malay affixes, or an English plural - the part
    whose spelling matters: al-Ṣiddīq, berʿiddahlah, al-ʿAbbās-lah -> ṣiddīq, ʿiddah, ʿabbās."""
    w = w.lower()
    w = re.sub(r"^(?:wa-?)?(?:a[ln]-|wal-)", "", w)
    w = re.sub(r"^(?:ber|di|ke|se)(?=[ʿʾ])", "", w)
    w = re.sub(r"-?(?:lah|nya|ku|mu)$", "", w)
    w = w[:-1] if w.endswith("s") else w
    # Indonesian and Malay write a final ta marbuta as -ah: rifādah, Kaʿbah, Ḥijābah
    return w[:-1] if w.endswith("ah") else w


def names_added(src, out):
    """A transliterated word in the answer must be one the source or this project already
    spells. A model that writes its own transliteration writes it wrong: "the accusative"
    came back as "yang mansūb", the underdot of manṣūb lost. Checked against the project's
    lexicon rather than the source alone, because a good translation may name what the English
    glossed (the Truthful -> al-Ṣiddīq)."""
    have = {_bare(w) for w in TRANSLIT.findall(src)} | lexicon()
    new = sorted({w for w in TRANSLIT.findall(MARKUP.sub(" ", out)) if _bare(w) not in have})
    return [f"transliterations this project has never spelt: {new}"] if new else []


# Grammar words that a translation must render, never leave in English - a small model likes
# to keep them in brackets: "yang mansūb (accusative)".
ENGLISH_GRAMMAR = set("noun nouns verb verbs particle particles accusative nominative genitive "
                      "jussive pronoun pronouns adjective sentence utterance participle "
                      "morphology syntax".split())


def english_left(out):
    left = sorted({w for w in re.findall(r"[a-z]+", MARKUP.sub(" ", out.lower())) if w in ENGLISH_GRAMMAR})
    return [f"English grammar words left untranslated: {left}"] if left else []


def arabic_from(out, source):
    """Every run of Arabic in the output must be in the source: a model may copy Arabic, never
    write it."""
    src = nasab.normalise(source)
    bad = [r for r in ARABIC_RUN.findall(out) if nasab.normalise(r) not in src]
    return [f"Arabic not in the source: {bad[:3]}"] if bad else []


def language(out, lang):
    """Is the answer in the language asked for? Names are neither language, so only ordinary
    words count: not capitalised, no diacritics. A line that is mostly names ("Ibunya Zaynab
    binti Maẓʿūn") has too few ordinary words to judge and passes."""
    plain = TRANSLIT.sub(" ", MARKUP.sub(" ", out))
    words = [w.lower() for w in re.findall(r"\b[A-Za-z']+\b", plain) if not w[0].isupper()]
    if not words:
        # a label like "Huruf" or "Fiil" has nothing to judge; only a blank is empty
        return [] if out.strip() else ["empty answer"]
    eng = sum(w in ENGLISH for w in words) / len(words)
    # Indonesian and Malay hang pronouns on the word (atasnya, ayahku): look the stem up too
    tgt = sum(w in TARGET[lang] or re.sub(r"(nya|ku|mu|lah)$", "", w) in TARGET[lang]
              for w in words)
    err = []
    if eng > 0.12:
        err.append(f"still largely English ({eng:.0%} English function words)")
    if len(words) >= 8 and tgt == 0:
        err.append(f"no common {lang} words - is this {lang} at all?")
    return err


def length_ok(src, out, lo=0.6, hi=2.2):
    if len(src) < 20:   # "the article al-" -> "al-": a ratio of a few letters means nothing
        return [] if out.strip() else ["empty answer"]
    r = len(out) / max(len(src), 1)
    return [] if lo <= r <= hi else [f"length is {r:.1f}x the source"]


def glossary(src, out):
    s, o = src.lower(), out.lower()
    return [f'"{en}" must be rendered as one of {list(ok)}' for en, ok in GLOSSARY.items()
            if re.search(rf"\b{en}s?\b", s) and not any(x in o for x in ok)]


def in_page(quote, work, vol, page):
    """The quotation is verbatim on that page of that work (or runs onto the next)."""
    text = nasab.normalise(nasab.page_text(work, vol, page) + " " + nasab.page_text(work, vol, page + 1))
    return [] if nasab.normalise(quote) in text else ["quotation is not verbatim on the page"]


def check_translation(src, out, lang, draft=True):
    """Every check a translation of Wasl's English must pass.

    For a model's DRAFT, a transliteration the project has never spelt is a failure - that is
    how "mansūb" got in - and escalating it is cheap. For a translation a person has already
    reviewed (draft=False), it is a spelling to look at, not an error: the audit lists those
    separately."""
    return (markup_kept(src, out) + numbers_kept(src, out) + names_kept(src, out)
            + (names_added(src, out) if draft else []) + english_left(out)
            + arabic_from(out, src) + language(out, lang) + length_ok(src, out)
            + glossary(src, out))


# ------------------------------------------------------------------------------ tasks
LANG_NAME = {"id": "Indonesian (Bahasa Indonesia)", "ms": "Malay (Bahasa Melayu, Malaysian usage)"}


def translate(src, lang, model_call=None):
    """One English line into Indonesian or Malay, verified. Returns Result."""
    prompt = (f"Translate this line from a lesson on Arabic grammar into {LANG_NAME[lang]}.\n"
              "Rules:\n"
              "- Keep every [[...]] marker and {...} placeholder exactly as written.\n"
              "- Keep transliterated Arabic words (with ā, ī, ū, ḥ, ṣ, ʿ and similar) unchanged.\n"
              "- Keep any Arabic script exactly as written.\n"
              "- Say noun as isim, verb as fiil, particle as huruf.\n"
              "- Translate meaning, not word for word. Do not add or drop anything.\n"
              'Reply with JSON only: {"text": "..."}\n'
              # delimited, so a retry note appended below is not mistaken for more text to
              # translate: Gemma translated "Your previous answer was rejected" into Malay
              "Translate only the text between the markers.\n<<<\n" + src + "\n>>>")
    return run(f"translate-{lang}", prompt,
               verify=lambda d: check_translation(src, d["text"], lang),
               parse=lambda t: json.loads(t), model_call=model_call,
               pack={"task": f"translate into {lang}", "source": src})


def window(work, vol, page, around=None, chars=1800):
    """The smallest slice a model needs: one page, or `chars` around a phrase on it. This is
    where most of the saving is - a page of Ibn Sa'd is a few hundred tokens, the book is
    millions."""
    text = nasab.strip_noise(nasab.page_text(work, vol, page))
    if around:
        i = text.find(nasab.normalise(around))
        if i >= 0:
            return text[max(0, i - chars // 3): i + chars]
    return text[:chars] if len(text) > chars else text


def page_raw(work, vol, page):
    """One page as the file has it - punctuation kept, which a model needs to see sentences.
    Gathers every segment of a repeated milestone, as nasab.page_text does."""
    raw = open(os.path.join(nasab.CORPUS, work + ".txt"), encoding="utf-8").read()
    out, start = [], 0
    for m in nasab.PAGE_RE.finditer(raw):
        if (int(m.group(1)), int(m.group(2))) == (vol, page):
            out.append(raw[start:m.start()])
        start = m.end()
    text = " ".join(out)
    text = re.sub(r"#META#.*", " ", text)
    text = re.sub(r"^###\s*[|$]*|^#\s*|^~~", " ", text, flags=re.M)
    return re.sub(r"\s+", " ", nasab.strip_noise(text)).strip()


# Two patterns, two jobs. MAYBE_MOTHER decides whether a page is worth a model call; missing a
# page loses data for good, so it is permissive about the punctuation around the word.
# STARTS_MOTHER decides whether a returned quotation is the formula at all; accepting a wrong
# one adds an error, so it is strict: the quotation must OPEN with it. ("wa-hiya ummuhu,"
# - "she is his mother," - is narrative, not the formula.)
MAYBE_MOTHER = re.compile(r"(?:^|[\s(«])و?أم(?:ه|ها|هم|هما)(?=[\s،:.؛)»]|$)")
STARTS_MOTHER = re.compile(r"^و?أم(?:ه|ها|هم|هما)\s")


def trim_formula(quote):
    """Cut a 'wa-ummuhu ...' statement where the mother's lineage ends: at the first full
    stop, comma or semicolon. The model is asked to stop there and often runs on; trimming
    is deterministic, so it is done here rather than trusted to the model."""
    return re.split(r"[.،؛:]", quote, maxsplit=1)[0].strip()


def extract_mothers(work, vol, page, model_call=None):
    """Mother statements on one page: [{"quote", "mother", "vol", "page"}], each verified.

    Skips the model entirely on a page with no 'wa-ummuhu' formula - most pages - which is
    the cheapest call of all. Returns (verified, rejected)."""
    text = page_raw(work, vol, page)
    if not MAYBE_MOTHER.search(text):
        return [], []
    prompt = ("Below is a page of a classical Arabic biographical dictionary. List every "
              "statement that names someone's mother: it begins with وأمه or وأمها or أمه. "
              "Copy each statement EXACTLY as written, character for character, from its first "
              "word to the end of the mother's name and lineage. Also give the mother's name "
              "as written.\n"
              'Reply with JSON only: {"items": [{"quote": "...", "mother": "..."}]}\n\n' + text)
    verified, rejected = [], []

    def verify(d):
        errs = []
        for it in d["items"]:
            q = trim_formula(it["quote"])
            problems = in_page(q, work, vol, page)
            if not STARTS_MOTHER.match(q):
                problems.append("does not begin with the mother formula")
            if nasab.normalise(it["mother"]) not in nasab.normalise(q):
                problems.append("the mother's name is not inside the quotation")
            (rejected if problems else verified).append({"quote": q, "mother": it["mother"],
                                                         "vol": vol, "page": page,
                                                         **({"why": problems} if problems else {})})
            errs += [f"{q[:30]}...: {p}" for p in problems]
        # a page where some items pass is a success: the failures are recorded, not retried
        return [] if verified or not d["items"] else errs or ["no items"]
    res = run(f"mothers-{work}", prompt, verify, model_call=model_call,
              # the escalation carries only the sentences around each formula, not the page: a
              # person or a large model needs those to finish the job, and nothing else
              pack={"task": "mother statements", "work": work, "vol": vol, "page": page,
                    "text": " … ".join(text[max(0, m.start() - 160): m.end() + 200]
                                       for m in MAYBE_MOTHER.finditer(text))})
    if res.via == "cache":                       # replay the verdicts on a cached answer
        verified, rejected = [], []
        verify(res.value)
    return verified, rejected


# ------------------------------------------------------------------------------ commands
def cmd_check():
    try:
        r = json.load(urllib.request.urlopen(f"{OLLAMA}/api/tags", timeout=5))
    except (urllib.error.URLError, OSError) as e:
        print(f"FAIL - Ollama not reachable at {OLLAMA}: {e}")
        return 1
    names = [m["name"] for m in r.get("models", [])]
    if MODEL not in names:
        print(f"FAIL - {MODEL} not pulled. Have: {', '.join(names)}. Set WASL_LOCAL_MODEL.")
        return 1
    res = translate("A [[ism]] is known by its signs: al-ḥamdu takes the article al-.", "id")
    print(f"ok - {MODEL} at {OLLAMA}; a test translation {'passed' if res.ok else 'FAILED'} "
          f"({res.via}): {res.value}")
    return 0 if res.ok else 1


def learn_strings():
    """Every English string of the learning section, once each, with where it is used."""
    sys.path.insert(0, HERE)
    import lessons
    out = collections.OrderedDict()
    for L in lessons.LESSONS:
        for k in ("title_en", "goal"):
            out.setdefault(L[k], f"lesson {L['n']} {k}")
        out.setdefault(L["practice"]["ask"], f"lesson {L['n']} practice")
        for i, st in enumerate(L["steps"], 1):
            for k in ("title", "en", "note"):
                if st.get(k):
                    out.setdefault(st[k], f"lesson {L['n']} step {i} {k}")
            for ex in st["examples"]:
                out.setdefault(ex[2], f"lesson {L['n']} step {i} example {ex[0]}")
    for t, d in lessons.COMING:
        out.setdefault(t, "coming title")
        out.setdefault(d, "coming description")
    for k, t in lessons.TERMS.items():
        out.setdefault(t.en, f"term {k} english")
        out.setdefault(t.definition, f"term {k} definition")
    return out


def cmd_translate_learn(lang):
    """Draft the learning section in one language. Writes drafts/learn_<lang>.json: each
    English string with its draft, whether it passed, and why not."""
    strings = learn_strings()
    os.makedirs(DRAFTS, exist_ok=True)
    path = os.path.join(DRAFTS, f"learn_{lang}.json")
    # a line a person has reviewed is kept while its English is unchanged: re-drafting must
    # never throw away a review
    old = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
    out, tally = {}, collections.Counter()
    t0 = time.time()
    for src, where in strings.items():
        if old.get(src, {}).get("reviewed"):
            out[src] = {**old[src], "where": where}
            tally["reviewed"] += 1
            continue
        res = translate(src, lang)
        tally[res.via] += 1
        out[src] = {"where": where, "draft": (res.value or {}).get("text") if isinstance(res.value, dict) else res.value,
                    "ok": res.ok, **({"errors": res.errors} if res.errors else {})}
    json.dump(out, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    passed = sum(v["ok"] for v in out.values())
    print(f"{passed}/{len(out)} strings drafted and verified in {time.time() - t0:.0f}s "
          f"({dict(tally)}); {len(out) - passed} escalated. Wrote {os.path.relpath(path, ROOT)}")
    return 0


def cmd_extract_mothers(work, a, b):
    """Run the mother extraction over a page range, vol:page to vol:page within one volume."""
    (v1, p1), (v2, p2) = [tuple(map(int, x.split(":"))) for x in (a, b)]
    if v1 != v2:
        raise SystemExit("give a range within one volume")
    os.makedirs(DRAFTS, exist_ok=True)
    path = os.path.join(DRAFTS, f"mothers_{work}.jsonl")
    good = bad = pages = skipped = 0
    t0 = time.time()
    with open(path, "a", encoding="utf-8") as f:
        for p in range(p1, p2 + 1):
            if not page_raw(work, v1, p):
                continue
            pages += 1
            if not MAYBE_MOTHER.search(page_raw(work, v1, p)):
                skipped += 1
                continue
            v, r = extract_mothers(work, v1, p)
            good, bad = good + len(v), bad + len(r)
            for row in v:
                f.write(json.dumps({"work": work, **row}, ensure_ascii=False) + "\n")
    print(f"{pages} pages, {skipped} with no mother formula (no model call), "
          f"{good} statements verified verbatim, {bad} rejected, in {time.time() - t0:.0f}s. "
          f"Appended to {os.path.relpath(path, ROOT)}")
    return 0


def cmd_audit_summaries():
    """Verify the committed Indonesian and Malay of the summaries with the same checks a draft
    must pass. No model involved: this is the library checking work already done."""
    import summaries_i18n
    bad, review = [], collections.Counter()
    for en, (id_, ms) in summaries_i18n.TR.items():
        for lang, out in (("id", id_), ("ms", ms)):
            # the summaries are prose, not grammar lessons: the class glossary does not apply
            errs = [e for e in check_translation(en, out, lang, draft=False) if not e.startswith('"')]
            if errs:
                bad.append((lang, en[:60], errs))
            for e in names_added(en, out):
                review.update(eval(e.split(": ", 1)[1]))
    n = len(summaries_i18n.TR) * 2
    print(f"{n - len(bad)}/{n} translations pass")
    for lang, en, errs in bad[:20]:
        print(f"  {lang}  {en}...\n      " + "\n      ".join(errs))
    if review:
        print(f"{len(review)} spellings to review by eye (used in a translation, nowhere else in "
              f"the project): {', '.join(sorted(review))}")
    return 1 if bad else 0


def cmd_review_sheet(lang):
    """The drafts that PASSED, as one compact sheet for a single review by a person or a large
    model. Scripts catch broken markup, invented spellings and the wrong language; they cannot
    catch a wrong meaning ("it would take sa-" drafted as "it REQUIRES sa-"). Reviewing every
    draft in one pass costs a few thousand tokens; translating them with the large model would
    cost every token of every prompt."""
    d = json.load(open(os.path.join(DRAFTS, f"learn_{lang}.json"), encoding="utf-8"))
    rows = [(i, en, v["draft"]) for i, (en, v) in enumerate(d.items(), 1) if v["ok"]]
    print(f"# Review: {len(rows)} verified {lang} drafts. Reply with the numbers that are wrong "
          f"in MEANING, each with a corrected line. Markup, names and spelling are already checked.\n")
    for i, en, dr in rows:
        print(f"{i}. {en}\n   {dr}")
    print(f"\n(about {tokens(chr(10).join(e + d for _, e, d in rows))} tokens)", file=sys.stderr)
    return 0


def cmd_escalations(clear=False):
    p = os.path.join(CACHE, "escalate.jsonl")
    rows = [json.loads(l) for l in open(p, encoding="utf-8")] if os.path.exists(p) else []
    for r in rows:
        print(json.dumps(r, ensure_ascii=False))
    print(f"{len(rows)} escalated, about {sum(tokens(json.dumps(r, ensure_ascii=False)) for r in rows)} "
          f"tokens for a large model to finish them", file=sys.stderr)
    if clear and rows:
        os.remove(p)
    return 0


def cmd_stats():
    p = os.path.join(CACHE, "ledger.jsonl")
    rows = [json.loads(l) for l in open(p, encoding="utf-8")] if os.path.exists(p) else []
    by = collections.defaultdict(lambda: collections.Counter())
    for r in rows:
        c = by[r["task"]]
        c["calls"] += 1
        c["passed"] += r["ok"]
        c["local_tokens"] += r.get("prompt_tokens", 0) + r.get("tokens", 0)
        c["large_tokens_avoided"] += r.get("large_tokens_avoided", 0)
        c["seconds"] += r.get("seconds", 0)
    for task, c in sorted(by.items()):
        print(f"{task:22} {c['calls']:5} calls  {c['passed']:5} passed  "
              f"{c['local_tokens']:8} local tokens  ~{c['large_tokens_avoided']:7} large-model "
              f"tokens avoided  {c['seconds']:.0f}s")
    return 0


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd, rest = argv[0], argv[1:]
    if cmd == "check":
        return cmd_check()
    if cmd == "translate-learn":
        lang = rest[rest.index("--lang") + 1] if "--lang" in rest else "id"
        return cmd_translate_learn(lang)
    if cmd == "extract-mothers":
        return cmd_extract_mothers(*rest[:3])
    if cmd == "audit-summaries":
        return cmd_audit_summaries()
    if cmd == "review-sheet":
        return cmd_review_sheet(rest[rest.index("--lang") + 1] if "--lang" in rest else "id")
    if cmd == "escalations":
        return cmd_escalations("--clear" in rest)
    if cmd == "stats":
        return cmd_stats()
    print(f"unknown command {cmd}; see --help")
    return 2


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except LocalUnavailable as e:
        print("FAIL -", e)
        sys.exit(1)
