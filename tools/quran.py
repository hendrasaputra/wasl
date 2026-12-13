# SPDX-License-Identifier: GPL-3.0-or-later
# Wasl - a verifiable nasab. Copyright (C) 2026 Hendra Saputra.
"""Read the Quranic Arabic Corpus (morphology 0.4) for the learning section.

The file is committed unchanged as corpus/QuranicCorpus.txt (see .gitignore and
LICENSING.md): its download asks for an email, so CI cannot fetch it, and its licence allows
verbatim copies only. Nothing here writes to it.

One line per SEGMENT, not per word:

    (1:1:1:1)  bi     P   PREFIX|bi+
    (1:1:1:2)  somi   N   STEM|POS:N|LEM:{som|ROOT:smw|M|GEN

The location is sura:aya:word:segment. A written word such as bismi is two segments - the
particle bi- and the noun ism - which is exactly the grammarians' point that one written word
can hold more than one kalima. The form is in the corpus's extended Buckwalter encoding and
carries every vowel of the Tanzil Uthmani text.

`arabic()` turns that encoding into Arabic script. It is a re-encoding, not an edit: one
character for one character, and test_wasl.py proves the round trip is exact for every
segment the site publishes.
"""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, "corpus", "QuranicCorpus.txt")

# The corpus's extended Buckwalter scheme (corpus.quran.com/java/buckwalter.jsp): the
# classical Buckwalter letters, plus the marks of the Uthmani script that Buckwalter lacks.
BW = {
    "'": "ء", ">": "أ", "&": "ؤ", "<": "إ", "}": "ئ", "A": "ا", "b": "ب", "p": "ة",
    "t": "ت", "v": "ث", "j": "ج", "H": "ح", "x": "خ", "d": "د", "*": "ذ", "r": "ر",
    "z": "ز", "s": "س", "$": "ش", "S": "ص", "D": "ض", "T": "ط", "Z": "ظ", "E": "ع",
    "g": "غ", "_": "\u0640", "f": "ف", "q": "ق", "k": "ك", "l": "ل", "m": "م", "n": "ن",
    "h": "ه", "w": "و", "Y": "ى", "y": "ي",
    "F": "\u064B", "N": "\u064C", "K": "\u064D", "a": "\u064E", "u": "\u064F",
    "i": "\u0650", "~": "\u0651", "o": "\u0652",
    "^": "\u0653",   # maddah above
    "#": "\u0654",   # hamza above
    "`": "\u0670",   # dagger alif
    "{": "ٱ",   # alif wasla
    ":": "\u06DC",   # small high seen
    "@": "\u06DF",   # small high rounded zero
    '"': "\u06E0",   # small high upright rectangular zero
    "[": "\u06E2",   # small high meem
    ";": "\u06E3",   # small low seen
    ",": "\u06E5",   # small waw
    ".": "\u06E6",   # small yaa
    "!": "\u06E8",   # small high noon
    "-": "\u06EA",   # empty centre low stop
    "+": "\u06EB",   # empty centre high stop
    "%": "\u06EC",   # rounded high stop with filled centre
    "]": "\u06ED",   # small low meem
    " ": " ",        # one word is written in two pieces (37:130); the space is the text's
}
# Arabic consonants of a root, for display: the corpus writes roots in the same encoding
ROOT_LETTERS = {k: v for k, v in BW.items() if "ء" <= v <= "ي"}

# Ibn Ajurrum's three kinds of word, from the corpus's part-of-speech tags. Pronouns,
# demonstratives, relatives and the adverbs of time and place are nouns in the grammarians'
# sense; the article al-, conjunctions, negations and the rest are particles.
NOUN_TAGS = {"N", "PN", "ADJ", "IMPN", "PRON", "DEM", "REL", "T", "LOC"}
VERB_TAGS = {"V"}

CASES = {"NOM": "rafʿ", "ACC": "naṣb", "GEN": "khafḍ"}
MOODS = {"MOOD:IND": "rafʿ", "MOOD:SUBJ": "naṣb", "MOOD:JUS": "jazm"}

# The form may be EMPTY: 209 segments are a pronoun the grammar counts but the text does not
# write - the "my" of ya-qawmi, where the ya has dropped and only its kasra remains. Requiring
# a form dropped them without a word.
# And it may hold a space: al-Saffat 37:130 writes il yasin as one word in two pieces.
LINE = re.compile(r"^\((\d+):(\d+):(\d+):(\d+)\)\t([^\t]*)\t(\S+)\t(\S+)$")


def arabic(bw):
    """Buckwalter to Arabic script. Raises on a character the scheme does not define, so an
    unknown mark is a loud failure rather than a silently dropped vowel."""
    return "".join(BW[c] for c in bw)


BW_BACK = {v: k for k, v in BW.items()}
assert len(BW_BACK) == len(BW), "the scheme must be one-to-one, or the round trip is not exact"


def buckwalter(ar):
    """Arabic script back to the corpus's encoding: the inverse of arabic(). Used to prove the
    conversion lost nothing - for every published word, buckwalter(arabic(x)) == x."""
    return "".join(BW_BACK[c] for c in ar)


# Words of asking the corpus tags INTG, a particle, that the books count as nouns (lesson 17).
# Qaṭr p. 4 names man and kam among the mabnī nouns, "keeping sukūn"; mā goes with man as "the
# two of asking" (p. 9), and mādhā is that mā with the relative dhā after it; ayy takes the
# noun's endings, khafḍ among them (fī ayyi ṣūratin, 82:8). Hal and the a- of asking stay
# particles: Qaṭr's own example of a particle is hal. Mughnī al-Labīb classes four more: kayfa
# is a noun "because a particle of khafḍ comes before it" (p. 270), matā is "a noun of asking"
# (p. 440), and ayna and ayyāna stand under "the iʿrāb of the nouns of condition and asking"
# (p. 607). Annā keeps the corpus's tag: Mughnī names it only in another scholar's view.
NOUN_INTG = {"man", "maA", "kam", ">aY~", "maA*aA", "kayof", "mataY`", ">ayon", ">ay~aAn"}


def kind(tag, lemma=None):
    """'ism', 'fil' or 'harf' for a part-of-speech tag (and, for a word of asking, its lemma)."""
    if tag == "INTG" and lemma in NOUN_INTG:
        return "ism"
    return "ism" if tag in NOUN_TAGS else "fil" if tag in VERB_TAGS else "harf"


_cache = None


def segments():
    """Every segment in file order, as dicts. Read once per process."""
    global _cache
    if _cache is not None:
        return _cache
    out, bad = [], []
    for n, line in enumerate(open(PATH, encoding="utf-8"), 1):
        if line.startswith(("#", "LOCATION")) or not line.strip():
            continue                      # the licence block and the column header
        m = LINE.match(line.rstrip("\r\n"))      # the file has Windows line endings
        if not m:
            bad.append(n)                 # a line we cannot read must not vanish silently
            continue
        s, a, w, g, form, tag, feat = m.groups()
        f = feat.split("|")
        seg = {"loc": (int(s), int(a), int(w), int(g)), "bw": form, "ar": arabic(form),
               "tag": tag, "kind": kind(tag),
               "part": f[0].lower(),                 # prefix / stem / suffix
               "feat": f}
        if not form:
            seg["unwritten"] = True               # counted by the grammar, not in the text
        lem = next((x[4:] for x in f if x.startswith("LEM:")), None)
        if tag == "INTG" and lem:
            seg["kind"] = kind(tag, lem)
        for x in f:
            if x.startswith("ROOT:"):
                seg["root"] = x[5:]
            elif x.startswith("LEM:"):
                # a trailing digit tells apart two lemmas spelt alike (EaAd and EaAd2); it is
                # an identifier, not text, so it stays in the id and out of the Arabic
                seg["lemma_id"] = x[4:]
                seg["lemma"] = arabic(x[4:].rstrip("0123456789"))
            elif x in CASES:
                seg["case"] = x
            elif x in MOODS:
                seg["mood"] = x
        out.append(seg)
    if bad:
        raise ValueError(f"{PATH}: {len(bad)} lines not in the expected shape, first at line {bad[0]}")
    _cache = out
    return out


def sura(n):
    """[(aya, [word, ...])] for one sura, each word a list of its segments in order."""
    ayas = {}
    for seg in segments():
        s, a, w, _ = seg["loc"]
        if s == n:
            ayas.setdefault(a, {}).setdefault(w, []).append(seg)
    return [(a, [ws[w] for w in sorted(ws)]) for a, ws in sorted(ayas.items())]


def root_ar(bw_root):
    """A root in Arabic letters, spaced the way a learner reads it: ح م د."""
    return " ".join(ROOT_LETTERS[c] for c in bw_root)


def occurrences(bw_root):
    """Every word in the Qurʾān built on this root: [(sura, aya, word, lemma)]."""
    return [(*seg["loc"][:3], seg.get("lemma", "")) for seg in segments()
            if seg.get("root") == bw_root]


if __name__ == "__main__":
    for a, words in sura(1):
        print(a, " ".join("".join(s["ar"] for s in w) for w in words))
