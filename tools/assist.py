#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
# Wasl - a verifiable nasab. Copyright (C) 2026 Hendra Saputra.
"""Draft with a model, verify with Wasl's own checks, escalate only what fails.

Most of this project's text work is bulk and mechanical: translating hundreds of short
English lines into Indonesian and Malay, pulling formula sentences ("wa-ummuhu X bint Y")
out of thousands of pages, sorting candidates into yes and no. A large hosted model does it
well. Drafting goes to the Codex CLI (`codex exec`, read-only sandbox, no saved session),
which replaced a small local model (qwen3.5 and Gemma on Ollama) in December 2026: those were
free but got the grammar terms wrong over and over. Whatever drafts, this module makes its
mistakes harmless:

  1. SHRINK THE CONTEXT FIRST. A model sees a page slice, never a book (`window`). Context
     is most of the cost of any model call, and a short context also makes a small model
     more accurate.
  2. DRAFT IN PARALLEL. A line takes codex ~13 s, so independent lines run side by side, and
     the prompt carries the LEXICON rows for the terms in the line.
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

    python3 tools/assist.py check                       is codex there and sane?
    python3 tools/assist.py translate-learn --lang id   draft the learning section in Indonesian
    python3 tools/assist.py extract-mothers IbnSad 3:5 3:30
    python3 tools/assist.py review-sheet --lang id      the passed drafts, for one review pass
    python3 tools/assist.py audit-summaries             verify the committed id/ms translations
    python3 tools/assist.py escalations [--clear]       what the model could not do
    python3 tools/assist.py stats                       what ran where, and what it saved

Stdlib only, plus the `codex` command on PATH, signed in. Settings: WASL_CODEX_MODEL (default
gpt-6-luna, the fast utility model), WASL_CODEX_EFFORT (default low).
"""
import collections, hashlib, json, os, re, subprocess, sys, tempfile, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path[:0] = [HERE, ROOT]
import nasab

# A stronger model is still a draft (CLAUDE.md rule 6): the same verifiers, the same review.
# The task is short and fully specified - one line, its terms given in the prompt - so it gets
# Codex's fast utility model at low reasoning, set per call: the user's own default (the large
# model, medium effort) is left alone. Measured: ~11 s a line, the same answer as the large one.
CODEX_MODEL = os.environ.get("WASL_CODEX_MODEL", "gpt-6-luna")
CODEX_EFFORT = os.environ.get("WASL_CODEX_EFFORT", "low")
MODEL = f"codex:{CODEX_MODEL}:{CODEX_EFFORT}"     # the cache key: a different model never matches
CACHE = os.path.join(ROOT, ".cache", "assist")
DRAFTS = os.path.join(ROOT, "drafts")


# ------------------------------------------------------------------------------ the model
class LocalUnavailable(RuntimeError):
    """The codex command is missing, signed out, or failed."""


def generate(prompt, timeout=300):
    """One completion from the Codex CLI, run non-interactively in a read-only sandbox with no
    saved session. The final message is read from -o; the first JSON object in it is the
    answer (the CLI has been seen to write the message twice)."""
    t = time.time()
    with tempfile.NamedTemporaryFile("r", suffix=".txt", encoding="utf-8") as out:
        try:
            r = subprocess.run(["codex", "exec", "-m", CODEX_MODEL, "-c",
                                f"model_reasoning_effort={CODEX_EFFORT}", "-s", "read-only", "--ephemeral",
                                "--skip-git-repo-check", "-o", out.name, "-"],
                               input=prompt, capture_output=True, text=True, timeout=timeout, cwd=ROOT)
        except (OSError, subprocess.TimeoutExpired) as e:
            raise LocalUnavailable(f"codex exec failed ({e}) - is the Codex CLI installed and signed in?")
        text = open(out.name, encoding="utf-8").read().strip()
    if r.returncode or not text:
        raise LocalUnavailable(f"codex exec exited {r.returncode}: {r.stderr[-300:]}")
    i = text.find("{")
    if i >= 0:
        try:
            text = json.dumps(json.JSONDecoder().raw_decode(text[i:])[0], ensure_ascii=False)
        except ValueError:
            pass
    return text, {"prompt_tokens": tokens(prompt), "tokens": tokens(text),
                  "seconds": round(time.time() - t, 2)}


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
    minimum: the slice, not the book. `model_call` is for tests, to stand in for the model."""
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
            return Result(True, draft, [], "model" if attempt == 1 else "model-retry")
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


# The terms the local model (qwen3.5) got wrong in review, with the rendering the reviewed translations use. It
# is both the model's CONTEXT (only the entries whose English is in the line go into the
# prompt) and a CHECK (a draft that drops the rendering, or uses a known wrong one, fails).
# Each entry is a mistake that reached review at least once - lesson 5's drafts made the dual
# "jamak", the sound plural "muannats" and the broken plural "mudaf" in both languages. Add a
# row when a review finds a new repeated mistake; calibrate on learn_i18n.py first.
# (English pattern, {lang: accepted renderings}, [(wrong rendering, unless the English has)])
LEXICON = [
    (r"\bduals?\b", {"id": ("mutsanna",), "ms": ("muthanna",)}, [("jamak", r"plural")]),
    (r"sound masculine plural", {"id": ("mudzakkar salim",), "ms": ("muzakkar salim",)},
     [("muannats", r"feminine"), ("muannas", r"feminine")]),
    (r"sound feminine plural", {"id": ("muannats salim",), "ms": ("muannas salim",)}, []),
    (r"broken plural", {"id": ("jamak taksir",), "ms": ("jamak taksir",)},
     [("mudaf", r"annex"), ("mufrad", r"singular")]),
    (r"\bmasculine\b", {"id": ("mudzakkar",), "ms": ("muzakkar",)}, []),
    (r"\bfeminine\b", {"id": ("muannats", "feminin", "perempuan"), "ms": ("muannas", "feminin", "perempuan")}, []),
    (r"\bannex", {"id": ("disandarkan", "idhafah", "mudhaf"), "ms": ("disandarkan", "idafah", "mudaf")},
     [("isyār", r"$^")]),
    (r"\bindefinite\b", {"id": ("nakirah",), "ms": ("nakirah",)}, []),
    (r"\bdefinite\b(?! article)", {"id": ("makrifat", "ma'rifah"), "ms": ("makrifah",)}, []),
    # a verse of the Qurʾān is an ayat, never a bait - bait is a line of poetry
    (r"\b(verse|āya)\b", {"id": ("ayat", "āya"), "ms": ("ayat", "āya")}, [("bait", r"poe")]),
    (r"\bby God\b", {"id": ("demi Allah",), "ms": ("demi Allah",)}, [("dengan Allah", r"$^")]),
    # Codex (lesson 7): "rabbi is bare" - of al- and tanwīn - came back as "unvowelled"
    (r"\bbare\b", {"id": ("tanpa",), "ms": ("tanpa",)}, [("berbaris", r"vowel")]),
    (r"\badjectiv", {"id": ("naʿt", "sifat", "taushifi"), "ms": ("naʿt", "sifat", "tausifi")},
     [("adjektival", r"$^"), ("adjectival", r"$^")]),
    # Codex (lesson 8): the joined word made "kata sambung" (a conjunction) or "kata majmuk"
    (r"\bjoined word", {"id": ("dihubungkan", "disambungkan"), "ms": ("disambungkan",)},
     [("kata sambung", r"$^"), ("kata majmuk", r"$^"), ("kata gabung", r"$^")]),
    # Codex (lesson 10): three Malay names in one lesson - ayat nominal, ayat namaan, ayat isim
    (r"nominal sentence", {"id": ("jumlah ismiyyah",), "ms": ("jumlah ismiyyah",)}, []),
    # Codex (lesson 14): "built on ḍamma" in six renderings - dibina, dibangun, dibentuk, mabnī dengan
    (r"\bbuilt on ḍamma\b|\bbuilt, not\b", {"id": ("mabnī", "mabni"), "ms": ("mabnī", "mabni")}, []),
    # Codex (lesson 12): a term of an iḍāfa made "istilah", a technical term, in fourteen lines
    (r"\b(first|second|last|two) terms?\b|\bterms? of an", {"id": ("unsur", "mudhaf"), "ms": ("unsur", "mudaf")},
     [("istilah", r"$^")]),
    # Codex (lesson 11): the pronoun came back as "pronomina" and "isim pengganti" in one lesson
    (r"(?<!relative )\bpronouns?\b", {"id": ("kata ganti", "dhamir", "isim istifham"),
                             "ms": ("kata ganti", "damir", "isim istifham")},
     [("pronomina", r"$^"), ("isim pengganti", r"$^")]),
    (r"Day of (Judgement|Judgment|Recompense)", {"id": ("Hari Pembalasan",), "ms": ("Hari Pembalasan",)}, []),
]


def lexicon_rows(src):
    return [r for r in LEXICON if re.search(r[0], src, re.I)]


def lexicon_hint(src, lang):
    """The prompt lines for the terms in this line, so the model is told before it errs."""
    rows = lexicon_rows(src)
    if not rows:
        return ""
    out = ["Use these renderings of grammar terms:"]
    for pat, ok, bad in rows:
        en = re.sub(r"\\b|s\?|\(\?!.*?\)|[()?]", "", pat).replace("|", " / ")
        never = [w for w, unless in bad if not re.search(unless, src, re.I)]
        out.append(f"- {en} -> {' or '.join(ok[lang])}" + (f" (never {', '.join(never)})" if never else ""))
    return "\n".join(out) + "\n"


def terms_ok(src, out, lang):
    """A known term rendered as the reviewed translations render it, and never as a mistake
    already caught once."""
    o, err = out.lower(), []
    for pat, ok, bad in lexicon_rows(src):
        if not any(x.lower() in o for x in ok[lang]):
            err.append(f"'{pat}' must be rendered as one of {list(ok[lang])}")
        err += [f"'{w}' is a known mistranslation here" for w, unless in bad
                if re.search(rf"\b{w.lower()}", o) and not re.search(unless, src, re.I)]
    return err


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
            + glossary(src, out) + (terms_ok(src, out, lang) if draft else []))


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
              + lexicon_hint(src, lang) +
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


# The formula has a fixed shape, so FINDING it is a pattern's job, not a model's: on Ibn Sa'd
# 3:5-40 the model found 18 statements and the pattern 20 - the two it missed were 'Ali's
# mother and the mother of al-Hasan and al-Husayn. Each exclusion below is a shape the corpus
# really has, sampled before it was written:
#   li-abihi wa-ummihi        - "full brother", not the formula ("لأبيه وأمه، تزوجها")
#   wa-ummuhu wa-hum ...      - narrative ("and his mother, while they were tortured")
#   ummuhu without wa-        - narrative or isnad ("عن أمه عمرة"): not the formula
# and the inclusions: a comma or colon after the word ("وأمه، سمية", "وأمهم: أم عمرو"), and a
# mother whose own name begins with wa- ("وأمهما وهبة").
MOTHER = re.compile(r"(?:^|(?<=[\s(«]))(?<!لأبيه )(?<!لأبيها )(?<!لأبيهما )(?<!لأبيهم )"
                    r"وأم(?:ه|ها|هم|هما)\s*[،:]?\s+"
                    r"(?!(?:وهم|وهو|وهي|وتزوج|وبايع|وكان|ولدت|تزوج)\S*)")
STARTS_MOTHER = re.compile(r"^وأم(?:ه|ها|هم|هما)\s*[،:]?\s")
# where a lineage ends: a stop, an Arabic comma, a semicolon - or an ASCII comma, unless it
# introduces a second name for the same woman ("الصهباء, وهي أم حبيب بنت ربيعة")
END = re.compile(r"[.،؛:]|,(?!\s*وهي\s)")
# Words that open a new clause, which a lineage never contains. Where the text has no
# punctuation (Ibn Sa'd vol. 10 often has none) the cut runs on into one of them. "wa-hiya" is
# a clause unless an ASCII comma makes it a second name ("الصهباء, وهي أم حبيب").
CLAUSE = re.compile(r"(?:\s|^)(?:\S*زوج\S*|ولدت|فولدت|وكانت|وكان|وله|ولها|قتل|\S*هاجر\S*|"
                    r"بايع\S*|توفي\S*|أسلم\S*|أطعم\S*|ثم|قال|وهو|فيما|لم)(?=\s|$)|(?<!,)\sوهي\s")
LINK = {"بن", "بنت", "ابن", "ابنة"}
LEAD = re.compile(r"^(?:كلهم|جميعا|أيضا)\s+")


def doubtful(q):
    """Is this cut worth a second look? The shapes, measured on all 3,538 in Ibn Sa'd: a
    lineage runs through bn/bint, then at most a nisba and 'min Bani X' (five words at most);
    one with no link is 'umm walad', 'min Bani X' or a name of a word or two. Anything else -
    a clause word, a long tail, a longer unlinked phrase ('tabki wa-hiya taqul', 'his mother
    weeping') - is doubtful, not wrong: it goes to the model to trim or reject."""
    w = mother_name(q).split()
    links = [i for i, x in enumerate(w) if x in LINK]
    if CLAUSE.search(" " + " ".join(w) + " "):
        return True
    if links:
        return len(w) - links[-1] - 2 > 5
    return len(w) > 2 and not (w[0] == "من" or w[:2] in (["أم", "ولد"], ["امرأة", "من"]))


def mothers_in(text):
    """Every mother statement in a page of text, cut where its lineage ends: [(quote, doubtful)].
    The quote is verbatim."""
    out = []
    for m in MOTHER.finditer(text):
        q = (text[m.start():m.end()] + END.split(text[m.end():], maxsplit=1)[0]).strip().rstrip(",")
        out.append((q, doubtful(q)))
    return out


def mother_name(quote):
    """The mother as written: the statement without its opening formula."""
    return LEAD.sub("", STARTS_MOTHER.sub("", quote, count=1).lstrip("،: ")).strip()


def trim_ok(full, short):
    """A trim is acceptable if it is the statement cut short, still opens with the formula and
    a name, and is no longer doubtful - or is empty, the model's way of saying 'not a mother
    statement', which only ever loses a row, never adds one."""
    if short == "":
        return []
    errs = []
    if not full.startswith(short):
        errs.append("not a prefix of the statement - the model rewrote it")
    if not STARTS_MOTHER.match(short) or not mother_name(short):
        errs.append("does not open with the formula and a name")
    elif doubtful(short):
        errs.append("still runs on past the lineage")
    return errs


def extract_mothers(work, vol, page, model_call=None):
    """Mother statements on one page: (verified, rejected), each row {"quote", "mother", "vol",
    "page"}. The pattern finds them; the model is called only for a doubtful cut - about one in
    twenty - and may only shorten it or answer that it is not a mother statement, so it cannot
    invent a word. What it turns down is kept in `rejected` for a person to see."""
    verified, rejected = [], []
    for q, doubt in mothers_in(page_raw(work, vol, page)):
        if doubt:
            prompt = ("This Arabic text from a biographical dictionary begins with وأمه (his "
                      "mother) or a variant. If it names someone's mother, return its opening part "
                      "only, up to the end of the mother's name and lineage (a tribe such as من بني "
                      "X may stay), copied exactly - cut it, do not change a letter. If it does not "
                      'name the mother (a story about her), return "".\n'
                      'Reply with JSON only: {"quote": "..."}\n<<<\n' + q + "\n>>>")
            res = run(f"mother-trim-{work}", prompt, lambda d: trim_ok(q, d["quote"].strip()),
                      model_call=model_call, pack={"task": "trim a mother statement",
                                                   "work": work, "vol": vol, "page": page, "text": q})
            if not res.ok or not res.value["quote"].strip():
                rejected.append({"quote": q, "vol": vol, "page": page,
                                 "why": res.errors or ["the model: not a mother statement"]})
                continue
            q = res.value["quote"].strip()
        problems = in_page(q, work, vol, page)
        row = {"quote": q, "mother": mother_name(q), "vol": vol, "page": page}
        (rejected if problems else verified).append({**row, **({"why": problems} if problems else {})})
    return verified, rejected


# ------------------------------------------------------------------------------ commands
def cmd_check():
    try:
        res = translate("A [[ism]] is known by its signs: al-ḥamdu takes the article al-.", "id")
    except LocalUnavailable as e:
        print(f"FAIL - {e}")
        return 1
    print(f"ok - {MODEL}; a test translation {'passed' if res.ok else 'FAILED'} ({res.via}): {res.value}")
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
        how = L.get("how") or {"title": None, "steps": []}
        for t in [L.get("why"), how["title"], *how["steps"], *L.get("recap", [])]:
            if t:
                out.setdefault(t, f"lesson {L['n']} why, how or recap")
        for i, st in enumerate(L["steps"], 1):
            for k in ("title", "en", "note"):
                if st.get(k):
                    out.setdefault(st[k], f"lesson {L['n']} step {i} {k}")
            for ex in st["examples"]:
                out.setdefault(ex[2], f"lesson {L['n']} step {i} example {ex[0]}")
    for i, t in enumerate(lessons.CURRICULUM, 1):
        out.setdefault(t.en, f"topic {i} title")
        for _, kind in t.examples:
            out.setdefault(lessons.SHOWS[kind], f"topic {i} example claim")
    for k, t in lessons.TERMS.items():
        out.setdefault(t.en, f"term {k} english")
        out.setdefault(t.definition, f"term {k} definition")
    # the practice explanations: every R("...") in the page's script
    with open(os.path.join(HERE, "learn_template.html"), encoding="utf-8") as f:
        for m in re.finditer(r'\bR\("([^"]*)"', f.read()):
            out.setdefault(m.group(1), "practice explanation")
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
    todo = [src for src in strings if not old.get(src, {}).get("reviewed")]
    for src, where in strings.items():
        if src not in todo:
            out[src] = {**old[src], "where": where}
            tally["reviewed"] += 1
    # lines are independent; codex is slow per call but runs side by side
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(6) as pool:
        for src, res in zip(todo, pool.map(lambda x: translate(x, lang), todo)):
            tally[res.via] += 1
            out[src] = {"where": strings[src], "draft": (res.value or {}).get("text") if isinstance(res.value, dict) else res.value,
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
            if not MOTHER.search(page_raw(work, v1, p)):
                skipped += 1
                continue
            v, r = extract_mothers(work, v1, p)
            good, bad = good + len(v), bad + len(r)
            for row in v + r:          # rejected rows carry "why"; a person reads both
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
