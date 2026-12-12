# SPDX-License-Identifier: GPL-3.0-or-later
# Wasl - a verifiable nasab. Copyright (C) 2026 Hendra Saputra.
"""The roots library: where each root's entry sits in three dictionaries, and what it means.

For each root the page shows three classical voices, each a quotation re-read from the
pinned text, plus one English gloss of ours:

  Maqayis  Ibn Faris (d. 395) gives the ONE core sense a root's words share - the best
           first look at a root for a learner, and what our English gloss rests on.
  Mufradat al-Raghib (d. 502) gives the sense the root carries in the Quran.
  Lisan    Ibn Manzur (d. 711), the full dictionary: the place to go on reading.

The Arabic is never typed here. Each dictionary entry is PINNED by its heading, exactly as
tools/entries.py pins a biography, and the quotation is cut from the file: the opening
sentence of the entry. The heading spellings differ between the books (Ibn Faris writes a
doubled root with two letters, (رب); Lisan writes three, ربب) and between roots of the same
book, so each is pinned by hand rather than guessed.

`gloss` is our English and the one thing here a script cannot check: it rests on the
quotation named by `gloss_from`, and validate.py proves that quotation is on the page - not
that the English renders it fairly. That stays a human judgement (CLAUDE.md, rule 6).

None means the entry is absent from the pinned TEXT, which is then said on the page. Ibn
Faris's entries run (عوي)...(عوض) and then go straight to the next chapter on the same page
188, so عون and its neighbours are missing from this digital text. Filling the gap from
another book would make the page claim Ibn Faris said it.

    python3 tools/roots.py     print every pinned quotation beside its check, for reading
"""
import collections, os, re, sys

sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)),
                os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
import nasab, entries

# A pin is the heading as the book spells it, plus optional suffixes:
#   '#n'  the n-th entry under that heading (1-based), where the text has more than one
#   '+n'  take n sentences rather than one, where the first only names the root's letters
#         and the sense follows ('the ra and the ba point to several roots. The first is...')
Root = collections.namedtuple("Root", "maqayis mufradat lisan gloss gloss_from")

# root (the corpus's encoding) -> where its entry is in each book, and our English
ROOTS = {
    "smw": Root("سمو", "سما", "سما",
                "One root, meaning height.", "Maqayis"),
    "Alh": Root("أله", "أله", "أله",
                "One root: worship and devotion.", "Maqayis"),
    "rHm": Root("رحم", "رحم", "رحم",
                "One root, meaning tenderness, compassion and kindness.", "Maqayis"),
    "Hmd": Root("حمد", "حمد#2", "حمد",
                "One word and one root: the opposite of blame.", "Maqayis"),
    "rbb": Root("رب+2", "رب", "ربب",
                "Several roots; the first is setting a thing right and taking charge of it.",
                "Maqayis"),
    "Elm": Root("علم", "علم#2", "علم",
                "One sound root: a mark on a thing that sets it apart from others.", "Maqayis"),
    "mlk": Root("ملك", "ملك", "ملك",
                "A sound root meaning strength and soundness in a thing.", "Maqayis"),
    "ywm": Root("يوم", "يوم", "يوم",
                "One word: the day, one of the days; it is also borrowed for a momentous "
                "matter.", "Maqayis"),
    "dyn": Root("دين+2", "دين", "دين",
                "One root to which all its branches return: a kind of submission and "
                "humbling.", "Maqayis"),
    "Ebd": Root("عبد", "عبد", "عبد",
                "Two sound roots that look like opposites: one of softness and humility, the "
                "other of hardness and roughness.", "Maqayis"),
    "Ewn": Root(None, "عون", "عون",
                "Help and backing.", "Mufradat"),
    "hdy": Root("هدي", "هدى", "هدي",
                "Two roots: going ahead to guide, and something sent as a kindness.", "Maqayis"),
    "SrT": Root("صرط", "صرط", "صرط",
                "A case of one letter standing for another, already treated under sin: it is "
                "the road.", "Maqayis"),
    "qwm": Root("قوم+2", "قوم", "قوم",
                "Two sound roots: one a group of people, the other standing upright, or "
                "resolve.", "Maqayis"),
    "nEm": Root("نعم", "نعم", "نعم",
                "Many branches, which in his view all return to one root: comfort, a pleasant "
                "life and well-being.", "Maqayis"),
    "gyr": Root("غير", "غير", "غير",
                "Two sound roots: one of setting right and benefit, the other of two things "
                "being different.", "Maqayis"),
    "gDb": Root("غضب", "غضب", "غضب",
                "A sound root meaning severity and force.", "Maqayis"),
    "Dll": Root("ضل", "ضل#2", "ضلل",
                "A sound root with one meaning: a thing being lost and going where it should "
                "not.", "Maqayis"),
    # al-Ikhlas (112), for lesson 2. al-Raghib's real ahad and kana entries open on a bare
    # '# heading' line after headings displaced into the entry before: #3 and #2.
    "qwl": Root("قول", "قول#2", "قول",
                "One sound root with few words: speaking, the act of utterance.", "Maqayis"),
    "AHd": Root("أحد", "أحد#3", "أحد",
                "A branch, says Ibn Fāris: its root is w-ḥ-d, treated under the wāw.",
                "Maqayis"),
    "Smd": Root("صمد", "صمد", "صمد",
                "Two roots: one is making for a thing, the other is firmness in it.", "Maqayis"),
    "wld": Root("ولد", "ولد", "ولد",
                "A sound root: offspring and descent, with other words drawn from it by "
                "analogy.", "Maqayis"),
    "kwn": Root("كون", "كان#2", "كون",
                "A root that tells of a thing coming about, in time past or present.",
                "Maqayis"),
    # Ibn Faris spells it كفء; his كفا is k-f-y, sufficiency - another root
    "kfA": Root("كفء", "كفؤ", "كفأ",
                "Two roots: one is two things being equal, the other is leaning and bending.",
                "Maqayis"),
    # al-Kafirun (109), al-'Asr (103) and al-Masad (111), for lesson 3. Lisan's digital text
    # has lost the heading of some entries, whose text then runs on unheaded inside the entry
    # before (its uns is inside man, its ab inside aba); w-s-y has no heading at all. Those are
    # None: an entry that cannot be pinned by its heading is not pinned by guessing.
    "kfr": Root("كفر", "كفر", "كفر",
                "A sound root with one meaning: covering and concealing.", "Maqayis"),
    "Amn": Root("أمن", "أمن", "أمن",
                "Two related roots: trustworthiness, the opposite of betrayal, whose sense is "
                "the heart at rest; and believing.", "Maqayis"),
    "Ans": Root("أنس", "إنس#2", None,
                "One root: a thing coming into view, and all that is unlike the way of the "
                "wild.", "Maqayis"),
    "ESr": Root("عصر", "عصر", "عصر",
                "Three sound roots: a span of time; pressing a thing until its juice runs; and "
                "holding fast to a thing.", "Maqayis"),
    "Eml": Root("عمل", "عمل", "عمل",
                "One sound root, general to every deed that is done.", "Maqayis"),
    # Ibn Faris's haqq entry is split mid-word by a stray heading line (### | حك, from إحكام):
    # quoting it would show half a word, and rejoining it would be editing the text
    "Hqq": Root(None, "حق#2", "حقق",
                "The root of ḥaqq is matching and fitting, as the pin of a door turns true in "
                "its socket.", "Mufradat"),
    "Sbr": Root("صبر", "صبر", "صبر",
                "Three roots: holding back; the top of a thing; and a kind of stone.",
                "Maqayis"),
    "SlH": Root("صلح", "صلح", "صلح",
                "One root, meaning the opposite of corruption.", "Maqayis"),
    "wSy": Root("وصى", "وصى", None,
                "A root meaning the joining of one thing to another.", "Maqayis"),
    "xsr": Root("خسر", "خسر", "خسر",
                "One root, meaning loss and falling short.", "Maqayis"),
    # al-Raghib's ab entry sets its opening sentence BEFORE its heading, so the cut would begin
    # mid-sentence ('the one who begot him...'); about_root() rejects it, rightly
    "Abw": Root("أبو", None, None,
                "Bringing up and feeding.", "Maqayis"),
    "HTb": Root("حطب", "حطب", "حطب",
                "One root: firewood; then what is likened to it.", "Maqayis"),
    "Hbl": Root("حبل", "حبل", "حبل",
                "One root, meaning a thing stretched out at length.", "Maqayis"),
    "Hml": Root("حمل", "حمل#2", "حمل",
                "One root, meaning lifting a thing up.", "Maqayis"),
    # Lisan files both senses, burning and prayer, under one heading, and opens with prayer
    "Sly": Root("صلى", "صلا", "صلا",
                "Two roots: one is fire and heat like it, the other a kind of worship.",
                "Maqayis"),
    "gny": Root("غني", "غنى", "غنا",
                "Two sound roots: one is sufficiency, the other a sound.", "Maqayis"),
    "jyd": Root("جيد", None, "جيد",
                "One root: the neck.", "Maqayis"),
    "ksb": Root("كسب", "كسب", "كسب",
                "A sound root: seeking, pursuing and gaining.", "Maqayis"),
    "lhb": Root("لهب", "لهب", "لهب",
                "A sound root: the tongue of a fire rising, and what is likened to it.",
                "Maqayis"),
    "mrA": Root("مرأ", "مرأ", "مرأ",
                "One says marʾ, marʾa, imruʾ and imraʾa: a man and a woman.", "Mufradat"),
    "msd": Root("مسد", "مسد", "مسد",
                "A sound root: twisting a thing and winding it.", "Maqayis"),
    "mwl": Root("مول", None, "مول",
                "One word: a man coming to own wealth.", "Maqayis"),
    "nwr": Root("نور", "نور", "نور",
                "A sound root: light, flickering, and want of steadiness.", "Maqayis"),
    "tbb": Root("تب", "تب", "تبب",
                "One word: tabāb, which is loss.", "Maqayis"),
    "ydy": Root("يد", "يد", "يدي",
                "The root of the word for the hand, of a person and others; borrowed for a "
                "favour done.", "Maqayis"),
}
BOOKS = ("Maqayis", "Mufradat", "Lisan")      # the order of Root's first three fields

# How each book opens an entry.
OPENERS = {
    "Maqayis":  lambda h: re.compile(r"^###\s*\|\s*\(" + re.escape(h) + r"\)\s*$"),
    # al-Raghib's digital text sometimes sets a heading a few lines BEFORE its entry, in the
    # tail of the previous one; the entry itself then opens on a bare line holding the root
    # ('# ضل'). Both shapes are openers, and an ambiguous root is pinned to one with '#n'.
    # A heading can carry a stray Shamela milestone ('### | نور ms629'), which is noise.
    "Mufradat": lambda h: re.compile(r"^(?:###\s*\||#)\s*" + re.escape(h) + r"\s*(?:ms\d+)?\s*$"),
    # Lisan mostly uses '### $', but some entries open as an ordinary paragraph ('# . غضب:')
    # because the digital text lost the heading mark, so the line's SHAPE is matched.
    "Lisan":    lambda h: re.compile(r"^(?:###\s*\$|#\s*\.)\s*" + re.escape(h) + r"\s*:"),
}

Entry = collections.namedtuple("Entry", "line vol page q")


def pins(root):
    """{book: pin} for one root, in BOOKS order."""
    return dict(zip(BOOKS, ROOTS[root][:3]))


def entry(work, pin):
    """The pinned entry as Entry(line, vol, page, opening quotation), or None if absent.

    `line` is 0-based, as tools/entries.py counts. Raises if the pin is ambiguous without an
    '#n', because guessing between two entries of one name is how a quotation ends up under
    the wrong word."""
    if pin is None:
        return None
    pin, _, many = pin.partition("+")
    head, _, nth = pin.partition("#")
    lines, _ = entries.headings(work)
    rx = OPENERS[work](head)
    hits = [i for i, l in enumerate(lines) if rx.match(l)]
    if not hits:
        raise LookupError(f"{work}: no entry headed {head}")
    if len(hits) > 1 and not nth:
        raise LookupError(f"{work}: {len(hits)} entries headed {head} - pin one with #n")
    i = hits[int(nth or 1) - 1]
    vol, page = entries.page_at(work, i)
    # the entry's text: for Lisan the heading line itself starts it, after 'root:'
    body = [lines[i].split(":", 1)[1]] if work == "Lisan" else []
    for l in lines[i + 1:i + 13]:
        if l.startswith("###"):
            break
        body.append(re.sub(r"^#\s*|^~~", "", l))
    text = re.sub(r"\s+", " ", entries.SCAFFOLD.sub(" ", " ".join(body))).strip()
    return Entry(i, vol, page, opening(text, int(many or 1)))


def opening(text, n=1, cap=240):
    """The first n sentences, or the first `cap` characters cut at a word if they run on.

    A sentence must be at least 25 characters, so an abbreviation's full stop does not end it."""
    end = 0
    for _ in range(n):
        m = re.search(r"[.؛]", text[end + 25:])
        end = end + 25 + m.start() + 1 if m else len(text)
    s = text[:end]
    if len(s) > cap:
        s = s[:cap].rsplit(" ", 1)[0]
    return s.strip(" ،,:.")


def entry_ok(work, e):
    """Is the quotation found where the pinned entry is? It must BEGIN on the entry's page or
    the next (a heading can close its page); a phrase first found anywhere else was not
    distinctive enough to stand for this entry. Returns the error, or None."""
    loc = nasab.locate(work, e.q)
    if loc is None:
        return f"quotation not in {work}"
    if loc[0] != e.vol or not e.page <= loc[1] <= e.page + 1:
        return f"quotation is found at {loc}, not at the pinned entry {e.vol}:{e.page}"
    return None


if __name__ == "__main__":
    for r in ROOTS:
        print(f"\n{r}")
        for work, pin in pins(r).items():
            e = entry(work, pin)
            if not e:
                print(f"  {work:8} (absent from this text)")
                continue
            bad = entry_ok(work, e)
            print(f"  {work:8} line {e.line:<7} {e.vol}:{e.page:<5} {'BAD ' + bad if bad else 'ok '} | {e.q}")
