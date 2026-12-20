#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
# Wasl - a verifiable nasab. Copyright (C) 2026 Hendra Saputra.
"""Independent checks. validate.py trusts nasab.py's page mapping; these do not - they
re-derive page boundaries straight from the raw corpus file with plain string operations,
and confirm the checker actually rejects bad data rather than waving it through.

    python3 test_wasl.py

WHY A SECOND CHECKER. validate.py imports nasab.py, so it can agree with its own bug and
report a clean run over wrong data. Twice now it has: the repeated page marker in Ibn Sa'd,
where page_text returned only the first of several disjoint segments; and PAGE_RE reading
three digits of a four-digit milestone, which put 286 claims on a page a tenth of the true
one while every quote still "verified". Both were found here, because raw_page() slices the
file by hand and shares nothing with the indexer.

So a check in this file must not import the thing it is checking. Where that is unavoidable
- the summaries need entries.py to know where an entry is - the check re-reads the raw pages
itself and asserts that the check CAN fail, by feeding it a genuine phrase from a different
entry and requiring rejection.

The assertions on the Prophet's immediate family are named one by one on purpose. Every one
of them was written because the data broke it: an epithet became a son of the Prophet's
father, granddaughters were hung on their grandfathers and sexed male, and a man who died in
infancy acquired six descendants. Totals cannot show that; only naming the family can.

Exits non-zero on the first failure, so the failing line is the last thing printed.
"""
import json, os, re, sys, collections, functools
import nasab

ROOT = os.path.dirname(os.path.abspath(__file__))
ok = 0


def check(label, cond, detail=""):
    """Assert one thing, print it, and stop the run if it is false.

    `detail` is printed only on failure - it carries the measurement that explains it.
    """
    global ok
    print(("  ok   " if cond else "  FAIL ") + label + (f"  {detail}" if detail and not cond else ""))
    if not cond:
        sys.exit(1)
    ok += 1


@functools.cache
def raw_pages(work):
    """Map exact milestone numbers to every raw segment that milestone closes."""
    txt = open(f"{ROOT}/corpus/{work}.txt", encoding="utf-8").read()
    out, start = collections.defaultdict(list), 0
    for m in re.finditer(r"PageV(\d+)P(\d+)[AB]?", txt):
        out[(int(m.group(1)), int(m.group(2)))].append(txt[start:m.start()])
        start = m.end()
    return out


@functools.cache
def raw_page(work, vol, page):
    """Slice page N straight out of the file with plain string ops - deliberately sharing no
    code with nasab.py's index. Some editions (Ibn Sa'd) repeat the same page marker once per
    report, so a page is several disjoint segments; take all of them."""
    return " ".join(raw_pages(work).get((int(vol), int(page)), ()))


print("page mapping, re-derived from the raw file")
for work, vol, page, needle in [
    ("IbnHisham", 1, 1, "محمد بن عبد الله"),
    ("IbnHisham", 1, 2, "واسم مدركة: عامر"),
    ("IbnHisham", 1, 3, "بن شيث بن آدم"),
    ("IbnSad", 1, 37, "واسمه شيبة الحمد"),
    ("IbnAbdAlBarr", 1, 25, "لم يختلف أهل العلم بالأنساب"),
    ("IbnAlAthir", 1, 20, "هو محمد بن عبد الله بن عبد المطلب"),
    ("Baladhuri", 1, 3, "بن يارد بن مهلائيل"),
]:
    raw = nasab.normalise(raw_page(work, vol, page))
    check(f"{work} {vol}:{page} contains {needle[:26]}", nasab.normalise(needle) in raw)

print("\nevery committed claim, checked against the raw slice - not the index")
claims = [json.loads(l) for l in open(f"{ROOT}/claims.jsonl", encoding="utf-8") if l.strip()]
bad = []
for c in claims:
    # join with a space: pages abut at a word boundary, never mid-word
    span = " ".join(nasab.normalise(raw_page(c["work"], c["vol"], p))
                    for p in range(c["page"], c.get("page_end", c["page"]) + 1))
    if nasab.normalise(c["ar"]) not in re.sub(r"\s+", " ", span):
        bad.append(f"{c['cid']} {c['work']} {c['vol']}:{c['page']}")
check(f"all {len(claims)} quotes present in their raw page slice", not bad, "; ".join(bad[:5]))

print("\nthe checker rejects bad data")
w, v, p = "IbnHisham", 1, 1
check("a fabricated quote is not found", nasab.locate(w, "محمد بن عبد الرحمن بن أبي بكر الصديق") is None)
real = "محمد بن عبد الله ابن عبد المطلب"
check("a real quote is found", nasab.locate(w, real) == (1, 1, 1))
check("a real quote cited to the wrong page is caught", not (1 <= 99 <= nasab.locate(w, real)[2]))
check("a quote spanning a page break resolves to its true span",
      nasab.locate(w, "بن مالك بن النضر ابن كنانة") == (1, 1, 2))

print("\ndata integrity")
people = {json.loads(l)["id"] for l in open(f"{ROOT}/people.jsonl", encoding="utf-8") if l.strip()}
check("every claim references known persons",
      all(c["subject"] in people and (not c.get("object") or c["object"] in people) for c in claims))
check("no claim carries an empty translation", all(c["en"].strip() for c in claims))
check("every claim carries Indonesian and Malay",
      all(c.get("id", "").strip() and c.get("ms", "").strip() for c in claims))
check("no claim carries an empty quote", all(c["ar"].strip() for c in claims))
check("claim ids are unique", len({c["cid"] for c in claims}) == len(claims))
works = set(nasab.sources())
check("every cited work is declared in sources.tsv", all(c["work"] in works for c in claims))
check("both readings of Mudrika's name survive",
      {c.get("value_lat") for c in claims if c["type"] == "alias" and c["subject"] == "p.mudrika"}
      >= {"ʿĀmir", "ʿAmr"})
check("the chain is 50 generations",
      any(c["type"] == "chain" and c.get("n_generations") == 50 for c in claims))
check("no node claims an unsourced birth year",
      all(c.get("date_basis") in (None, *("attested attested_relative derived_from_age_at_death "
          "generation_estimate unknown").split()) for c in claims))

print("\nthe core family, checked name by name")
# A parser error anywhere is bad; a parser error here is the project failing at the one thing
# it exists to get right. Every one of these assertions was written because the data broke it:
# an epithet became a son of the Prophet's father, granddaughters were hung on their
# grandfather, and 'bint' was missing from the chain splitter so every woman was mis-attached.
kids, father_of = collections.defaultdict(list), {}
for c in claims:
    if c["type"] == "father_of":
        kids[c["subject"]].append(c["object"])
        father_of.setdefault(c["object"], c["subject"])
byid = {p["id"]: p for p in json.load(open(f"{ROOT}/people.jsonl", encoding="utf-8"))} \
       if False else {json.loads(l)["id"]: json.loads(l)
                      for l in open(f"{ROOT}/people.jsonl", encoding="utf-8") if l.strip()}


def person(chain):
    """Resolve a name chain (shallowest first) to one person id, or None if ambiguous.

    Deliberately a second implementation of what build.py's find() does. If the two ever
    disagree, one of them is wrong, and this file exists to be the one that notices.
    """
    hits = []
    for a in [p for p in byid if nasab.normalise(byid[p]["name_ar"]) == nasab.normalise(chain[-1])]:
        cur = a
        for nm in reversed(chain[:-1]):
            cur = next((k for k in kids.get(cur, ())
                        if nasab.normalise(byid[k]["name_ar"]) == nasab.normalise(nm)), None)
            if cur is None:
                break
        if cur:
            hits.append(cur)
    return hits[0] if len(set(hits)) == 1 else None


def names_of(chain):
    """The transliterated names of one person's children, sorted and de-duplicated."""
    pid = person(chain)
    return sorted({byid[k]["name_lat"] for k in dict.fromkeys(kids.get(pid, []))}) if pid else None


abdallah = names_of(["عبد الله", "عبد المطلب", "هاشم"])
check("the Prophet's father has exactly one child", abdallah == ["Muḥammad"], str(abdallah))
# Ibn Hazm says so outright one sentence after the list the parser misread:
# 'lam yakun li-Abd Allah walad ghayruhu'
check("and the sources say so: lam yakun li-Abd Allah walad ghayruhu",
      nasab.locate("IbnHazm", "لم يكن لعبد الله ولد غيره") is not None)

amuttalib = names_of(["عبد المطلب", "هاشم", "عبد مناف"])
check("Abd al-Muttalib has the ten sons and six daughters Ibn Hisham names",
      len(amuttalib) == 16, str(amuttalib))
sexes = collections.Counter(byid[k]["sex"] for k in
                            dict.fromkeys(kids.get(person(["عبد المطلب", "هاشم", "عبد مناف"]), [])))
check("ten male, six female", sexes["M"] == 10 and sexes["F"] == 6, str(dict(sexes)))

prophet = names_of(["محمد", "عبد الله", "عبد المطلب"])
check("the Prophet's seven children",
      set(prophet) == {"al-Qāsim", "Zaynab", "Ruqayya", "Fāṭima", "Umm Kulthūm",
                       "ʿAbd Allāh", "Ibrāhīm"}, str(prophet))
check("Abu Talib's four sons",
      set(names_of(["أبو طالب", "عبد المطلب", "هاشم"])) == {"Ṭālib", "ʿAqīl", "Jaʿfar", "ʿAlī"},
      str(names_of(["أبو طالب", "عبد المطلب", "هاشم"])))

# The Prophet's sons all died in infancy - Ibn Hazm: Ibrahim 'died young, not completing two
# years'. A chain parser once hung six descendants on him, because 'walada Ibrahim:' is a bare
# one-name chain and Ibn Hazm continues that name 55 different ways.
for son in ("إبراهيم", "القاسم", "عبد الله"):
    pid = person([son, "محمد", "عبد الله"])
    check(f"{son} b. Muhammad has no descendants",
          pid is not None and not kids.get(pid), str(kids.get(pid)))
check("and the sources say so: mata saghiran, lam yastakmil amayn",
      nasab.locate("IbnHazm", "مات صغيرا، لم يستكمل عامين") is not None)

# A missing 'bn' in a printed edition welds two generations into one name - al-Isti'ab 2:614
# prints 'b. Nufayl Abd al-Uzza b. Riyah' - which put Sa'id b. Zayd in the tree twice, once at
# generation 51 and once at 52. Recognisable without guessing: a node 'A B' whose parent has
# another child B, which in turn has a child A.
welded = []
for pid, p in byid.items():
    par = father_of.get(pid)
    if not par:
        continue
    w = p["name_ar"].split()
    for i in range(1, len(w)):
        A, B = " ".join(w[:i]), " ".join(w[i:])
        sib = next((s for s in kids.get(par, ())
                    if s != pid and nasab.normalise(byid[s]["name_ar"]) == nasab.normalise(B)), None)
        if sib and any(nasab.normalise(byid[g]["name_ar"]) == nasab.normalise(A)
                       for g in kids.get(sib, ())):
            welded.append(p["name_ar"])
            break
check("no chain welded by a missing bn", not welded, "; ".join(welded[:4]))

# and the man that bug produced twice is single
said = [pid for pid, p in byid.items()
        if nasab.normalise(p["name_ar"]) == nasab.normalise("سعيد")
        and father_of.get(pid)
        and nasab.normalise(byid[father_of[pid]]["name_ar"]) == nasab.normalise("زيد")]
check("Sa'id b. Zayd appears once", len(said) == 1, f"{len(said)} nodes")

# no two nodes may share a full lineage - that is the definition of the same man twice
sig = {}
dupsig = []
for pid in byid:
    chain, cur = [], pid
    while cur:
        chain.append(nasab.normalise(byid[cur]["name_ar"]))
        cur = father_of.get(cur)
    k = " < ".join(chain)
    if k in sig:
        dupsig.append(byid[pid]["name_lat"])
    sig[k] = pid
check("no two people share a full lineage", not dupsig, "; ".join(dupsig[:4]))

# and no father has two children of the same name, or of the same name in another case
def fold_case(x):
    """Fold the case endings a name picks up in running Arabic, so 'Umar and 'Umara are not
    counted as two sons of the same father when they are one man quoted twice."""
    x = nasab.normalise(x)
    x = re.sub(r"^اب[اوي]\b", "ابو", x)
    return x[:-1] if x.endswith("ا") and len(x) > 3 else x
sibs = collections.defaultdict(list)
for c in claims:
    if c["type"] == "father_of":
        sibs[c["subject"]].append(c["object"])
clash = []
for f, ch in sibs.items():
    seen = {}
    for k in dict.fromkeys(ch):
        key = fold_case(byid[k]["name_ar"])
        if key in seen:
            clash.append(f'{byid[f]["name_lat"]}: {byid[k]["name_ar"]}')
        seen[key] = k
check("no father has the same son twice", not clash, "; ".join(clash[:4]))

# A run of four CONSECUTIVE names repeating inside one line of descent is not a genealogy, it
# is a segment the parser copied. Ibn Hazm's real Nizar b. Mu'ays once collected the whole
# Adnani spine beneath him - 644 duplicate nodes, including a second Fihr and a second Quraysh.
copied = []
for pid in byid:
    seq, cur = [], pid
    while cur:
        seq.append(nasab.normalise(byid[cur]["name_ar"]))
        cur = father_of.get(cur)
    for i in range(len(seq) - 4):
        if any(seq[i:i + 4] == seq[j:j + 4] for j in range(i + 4, len(seq) - 3)):
            copied.append(byid[pid]["name_lat"])
            break
check("no lineage repeats a four-name run", not copied,
      f"{len(copied)} lineages, e.g. {'; '.join(copied[:3])}")

print("\nthe Ummahat al-Mu'minin")
# The marquee names again. A wife reaches the tree by her FATHER's chain and by nothing else,
# so every way of getting her there is a way of getting her there wrong: an early draft hung
# Safiyya bt. Huyayy of Banu al-Nadir on p.al-nadir, which is al-Nadir b. al-Harith of 'Abd
# al-Dar, a Qurashi. Assert them one by one, by the chain the books print.
WIVES = [
 ("Khadīja",   ["خديجة", "خويلد", "أسد"]),
 ("Sawda",     ["سودة", "زمعة", "قيس"]),
 ("ʿĀʾisha",   ["عائشة", "عبد الله", "عثمان"]),
 ("Ḥafṣa",     ["حفصة", "عمر", "الخطاب"]),
 ("Hind",      ["هند", "أبو أمية", "المغيرة"]),
 ("Ramla",     ["رملة", "أبو سفيان", "حرب"]),
 ("Zaynab",    ["زينب", "جحش", "رياب"]),
 ("Zaynab",    ["زينب", "خزيمة", "الحارث"]),
 ("Juwayriya", ["جويرية", "الحارث", "أبو ضرار"]),
 ("Ṣafiyya",   ["صفية", "حيي", "أخطب"]),
 ("Rayḥāna",   ["ريحانة", "زيد", "عمرو"]),
 ("Maymūna",   ["ميمونة", "الحارث", "حزن"]),
]
married = {c["object"] for c in claims if c["type"] == "married_to" and c["subject"] == "p.muhammad"}
wids = {}
for lat, chain in WIVES:
    pid = person(chain)
    wids[lat] = pid
    check(f"{lat} b. {chain[1]} stands where the books put her",
          pid is not None and byid[pid]["name_lat"] == lat and byid[pid]["sex"] == "F"
          and pid in married,
          "not found" if pid is None else
          f"{byid[pid]['name_lat']}/{byid[pid]['sex']}/married={pid in married}")
check("twelve wives, no more and no fewer", len(married) == 12, f"{len(married)}")

# A marriage is not descent. If one ever became a father_of, the tree would assert that the
# Prophet's wives descend from him.
line = set()
n = "p.muhammad"
while n:
    line.add(n)
    n = father_of.get(n)
def below(pid):
    """Every descendant of pid, used to assert that a wife never landed inside the tree."""
    out, stack = set(), [pid]
    while stack:
        for k in kids.get(stack.pop(), ()):
            if k not in out:
                out.add(k)
                stack.append(k)
    return out
desc = below("p.muhammad")
check("no wife is placed in the Prophet's own line",
      not (married & (line | desc)),
      ", ".join(byid[x]["name_lat"] for x in (married & (line | desc))))

# The al-Nadir trap, named: Safiyya is of Banu al-Nadir of the Children of Israel, and must not
# have been anchored inside Quraysh.
quraysh = below(person(["فهر", "مالك", "النضر"]) or "p.__none__")
check("Ṣafiyya bt. Ḥuyayy is not inside Quraysh", wids["Ṣafiyya"] not in quraysh)

# Rule 3: the books count the wives differently in the same chapter, so all the counts stand.
counts = [c for c in claims if c["type"] == "dissent" and c["subject"] == "p.muhammad"]
check("the disputed count is recorded, not resolved", len(counts) >= 4, f"{len(counts)} readings")

print("\npage milestones are read whole, and the entries sit where they claim")
# Re-derived with a plain scan that shares nothing with nasab.py. PAGE_RE captured \d{3}, so
# al-Isti'ab - paginated 1..1969 in one run across four volumes - reported page 1819 as 181
# on 286 published claims. The Arabic was right; the number a reader checks it by was not.
import collections as _c
for work in sorted({c["work"] for c in claims}):
    raw = open(f"{ROOT}/corpus/{work}.txt", encoding="utf-8").read()
    plain = _c.defaultdict(set)
    for v, pg in re.findall(r"PageV(\d+)P(\d+)", raw):
        plain[int(v)].add(int(pg))
    idx = _c.defaultdict(set)
    for _, v, pg in nasab.index(work)[1]:
        idx[v].add(pg)
    # only volumes the index actually carries: a stray PageV00P000 ahead of any text is
    # dropped by the indexer on purpose and is not a truncation
    diff = [(v, max(plain[v]), max(idx[v])) for v in sorted(idx) if max(plain[v]) != max(idx[v])]
    check(f"{work}: every milestone read to its last digit", not diff, str(diff))

entries_rows = [json.loads(l) for l in open(f"{ROOT}/entries.jsonl", encoding="utf-8") if l.strip()]
check("every entry names a work in sources.tsv",
      all(e["work"] in works for e in entries_rows))
check("no entry ends before it begins", all(e["page_end"] >= e["page"] for e in entries_rows))
# A printed page holds a few hundred words. A span that implies thousands means the page
# numbers are wrong even though every quote on them verifies - which is exactly what a
# truncated milestone looks like from the inside.
dense = [f'{e["who"]}/{e["work"]} {e["n_words"]}w over {e["page_end"]-e["page"]+1}pp'
         for e in entries_rows if e["n_words"] / (e["page_end"] - e["page"] + 1) > 700]
check("no entry implies an impossible number of words per page", not dense, "; ".join(dense[:4]))

sys.path.insert(0, f"{ROOT}/tools")
import entries as _e
import build_bios as _bio
from directory import DIRECTORY as _D
_labels = [l for _, items in _D for l, _ in items]
check("every Who's who person has an entry or a stated reason for having none",
      all(l in _e.PINS or l in __import__("build_entries").NO_ENTRY for l in _labels),
      ", ".join(l for l in _labels if l not in _e.PINS))
check("the heading recorded is the heading in the file",
      all(dict((line, heading) for line, _, heading in _e.headings(e["work"])[1])[
              _e.find(e["work"], e["pin"])[0][0]] == e["heading_ar"]
          for e in entries_rows))
outside = []
for e in entries_rows:
    hit, _ = _e.find(e["work"], e["pin"])
    pages = {pg for kind, _, pg in _bio.paragraphs(e["work"], hit[0], hit[1]) if kind == "p"}
    if any(not e["page"] <= pg <= e["page_end"] for pg in pages):
        outside.append(f'{e["who"]}/{e["work"]}: {sorted(pages)}')
check("biography page links stay inside their entry span", not outside, "; ".join(outside[:3]))

print("\nthe summaries rest on text that is really there")
# The one place in this repository where prose is composed rather than quoted, so the one
# place a plausible sentence could pass unchecked. Each anchored sentence is re-read here out
# of the raw page slice - plain string operations, no nasab.py index - and must be inside the
# entry the summary claims to be reading.
spath = f"{ROOT}/summaries.jsonl"
if os.path.exists(spath):
    srows = [json.loads(l) for l in open(spath, encoding="utf-8") if l.strip()]
    # a person can have several entries in one work - Ibn Sa'd files one man once per tabaqa -
    # so gather them all. Keying on (who, work) kept the last and failed every anchor in the
    # rest, which is exactly how Sa'id b. Zayd's summary came out empty.
    erows = {}
    for e in (json.loads(l) for l in open(f"{ROOT}/entries.jsonl", encoding="utf-8") if l.strip()):
        erows.setdefault((e["who"], e["work"]), []).append(e)
    missing, outside = [], []
    for sr in srows:
        blob = nasab.normalise(" ".join(
            raw_page(sr["work"], e["vol"], pg)
            for e in erows[(sr["who"], sr["work"])]
            for pg in range(e["page"], e["page_end"] + 1)))
        for ln in sr["lines"]:
            if ln["basis"] != "anchored":
                continue
            if nasab.normalise(ln["ar"]) not in blob:
                outside.append(f'{sr["who"]}: {ln["ar"][:40]}')
    check(f"every anchored sentence is inside its own entry's pages", not outside,
          "; ".join(outside[:3]))
    check("no editorial sentence smuggles in a number",
          not [l for sr in srows for l in sr["lines"]
               if l["basis"] == "editorial" and any(c.isdigit() for c in l["en"])])
    over = [f'{sr["who"]} {sr["n_editorial"]}/{len(sr["lines"])}' for sr in srows
            if sr["n_editorial"] / len(sr["lines"]) > 0.20]
    check("editorial sentences stay under a fifth of each summary", not over, "; ".join(over))
    long = [f'{sr["who"]} {sr["n_words"]}w' for sr in srows if sr["n_words"] > 400]
    check("no summary runs past its word cap", not long, "; ".join(long))
    # the summaries are the one place English is the original, so id/ms are translated from
    # it. A gap keeps the English and is counted; here we assert there is no gap.
    untr = [f'{sr["who"]}: {l["en"][:40]}' for sr in srows for l in sr["lines"]
            if not (l.get("id") and l.get("ms"))]
    check("every summary sentence carries Indonesian and Malay", not untr,
          f"{len(untr)} untranslated, e.g. " + "; ".join(untr[:2]))
    labels = {l for _, items in _D for l, _ in items}
    check("every summary belongs to somebody in the Who's who",
          all(sr["who"] in labels for sr in srows),
          ", ".join(sr["who"] for sr in srows if sr["who"] not in labels))
    # the check must be able to fail: a real phrase from another entry must be rejected
    other = nasab.normalise("فابتنى دار الندوة، وجعل بابها إلى البيت")
    saf = erows.get(("Ṣafiyya bt. Ḥuyayy", "IbnSad"))
    if saf:
        blob = nasab.normalise(" ".join(raw_page("IbnSad", saf[0]["vol"], pg)
                                        for pg in range(saf[0]["page"], saf[0]["page_end"] + 1)))
        check("and a genuine phrase from a DIFFERENT entry is rejected", other not in blob)

print("\nno honorific or unsplit chain ever became a person")
HON = ("رسول الله", "صلى الله", "سيد ولد", "عليه السلام", "رضي الله", "أمير المؤمنين")
bad = [p["name_ar"] for p in byid.values() if any(h in p["name_ar"] for h in HON)]
check("no name contains an honorific", not bad, "; ".join(bad[:4]))
unsplit = [p["name_ar"] for p in byid.values()
           if re.search(r"(?:^|\s)(?:ابنة|بنت|ابن|بن)(?:\s|$)", p["name_ar"])]
check("no name is an unsplit chain", not unsplit, "; ".join(unsplit[:4]))
artifacts = {"سيف الله", "أسلم يوم الفتح", "زوج زينب بنت", "ابن خالتها هالة",
             "الأبجر- والأبجر هو خدرة", "أبى عمرو- ذكوان", "الحارث علي",
             "العنبس يسير", "بنت صفوان", "كلدة درج", "محمد بنو جعفر",
             "مات في أول خلافة", "الحكم الجواد", "فأما زمعة", "لي اليمن لعبد الله",
             "داود لأم", "عميرة مبايعة", "السمين بإسناده عن يونس"}
bad = sorted(p["name_ar"] for p in byid.values() if p["name_ar"] in artifacts)
check("known commentary and title fragments are absent", not bad, "; ".join(bad))
known_women = {"p.hind-2", "p.aisha", "p.fatima-2", "p.maymuna",
               "p.arwa-2", "p.barra-2", "p.hind-3"}
wrong = [pid for pid in sorted(known_women & set(byid)) if byid[pid]["sex"] != "F"]
check("known surviving women are female", not wrong, "; ".join(wrong))

print("\nnormalisation folds printings, not readings")
check("hamza forms fold", nasab.normalise("إلياس") == nasab.normalise("الياس"))
check("ta marbuta folds", nasab.normalise("خزيمة") == nasab.normalise("خزيمه"))
check("distinct names stay distinct", nasab.normalise("عمرو") != nasab.normalise("عامر"))

print("\nthe learning section, re-read from the raw files")
# learn.html is what readers see, so it is what is checked: its data blob, against the raw
# corpus file split by hand. Nothing here imports tools/quran.py or tools/build_learn.py.
lpath = f"{ROOT}/learn.html"
check("learn.html is built and committed", os.path.exists(lpath))
L = json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>',
                         open(lpath, encoding="utf-8").read(), re.S).group(1))
raw_q = {}
for line in open(f"{ROOT}/corpus/QuranicCorpus.txt", encoding="utf-8"):
    if line.startswith("("):
        loc, form, tag, feat = line.rstrip("\r\n").split("\t")
        s_, a_, w_, g_ = map(int, loc.strip("()").split(":"))
        raw_q.setdefault(s_, {}).setdefault(a_, {}).setdefault(w_, {})[g_] = (form, tag, feat)
check("the corpus holds all 6,236 āyāt", sum(len(v) for v in raw_q.values()) == 6236)
check("al-Fātiḥa is 29 written words in the raw file",
      sum(len(ws) for ws in raw_q[1].values()) == 29 == L["counts"]["1"]["written"])
check("and 48 kalimāt", sum(len(g) for ws in raw_q[1].values() for g in ws.values()) == 48
      == L["counts"]["1"]["kalimat"])
# An inverse table written out by code point here, not imported: if the builder's table had
# a wrong mark, the two would disagree.
BW_BACK = {0x621: "'", 0x623: ">", 0x624: "&", 0x625: "<", 0x626: "}", 0x627: "A",
           0x628: "b", 0x629: "p", 0x62A: "t", 0x62B: "v", 0x62C: "j", 0x62D: "H",
           0x62E: "x", 0x62F: "d", 0x630: "*", 0x631: "r", 0x632: "z", 0x633: "s",
           0x634: "$", 0x635: "S", 0x636: "D", 0x637: "T", 0x638: "Z", 0x639: "E",
           0x63A: "g", 0x640: "_", 0x641: "f", 0x642: "q", 0x643: "k", 0x644: "l",
           0x645: "m", 0x646: "n", 0x647: "h", 0x648: "w", 0x649: "Y", 0x64A: "y",
           0x64B: "F", 0x64C: "N", 0x64D: "K", 0x64E: "a", 0x64F: "u", 0x650: "i",
           0x651: "~", 0x652: "o", 0x653: "^", 0x654: "#", 0x670: "`", 0x671: "{",
           0x6DC: ":", 0x6DF: "@", 0x6E0: '"', 0x6E2: "[", 0x6E3: ";", 0x6E5: ",",
           0x6E6: ".", 0x6E8: "!", 0x6EA: "-", 0x6EB: "+", 0x6EC: "%", 0x6ED: "]", 0x20: " "}
NOUNS = {"N", "PN", "ADJ", "IMPN", "PRON", "DEM", "REL", "T", "LOC"}
bad_form, bad_kind, bad_state, bad_gender, bad_number = [], [], [], [], []
# lesson 2's answer, re-derived from the raw features by its own rule: a noun's case, a
# present verb's mood (unmarked = rafʿ), nothing for mabnī nouns, particles, past and command
def raw_state(tag, feat):
    f = feat.split("|")
    if tag in NOUNS - {"PRON", "DEM", "REL"}:
        return {"NOM": "raf", "ACC": "nasb", "GEN": "khafd"}.get(next((x for x in f if x in ("NOM", "ACC", "GEN")), None))
    if tag == "V" and "IMPF" in f:
        return "jazm" if "MOOD:JUS" in f else "nasb" if "MOOD:SUBJ" in f else "raf"
    return None
for sura, ayas in list(L["suras"].items()) + list(L["extra"].items()):
    for a_, ws in ayas:
        for w_, segs in enumerate(ws, 1):
            for g_, seg in enumerate(segs, 1):
                form, tag, feat = raw_q[int(sura)][a_][w_][g_]
                # after yā of calling there is no state to ask (the vocative is not yet taught)
                voc = any(t == "VOC" for _, t, _ in raw_q[int(sura)][a_][w_].values())
                # lesson 4: a noun's gender straight from the feature list (no pronouns, no names)
                fs = set(feat.split("|"))
                g = (None if tag not in NOUNS - {"PRON", "DEM", "REL", "PN"} else
                     "f" if fs & {"F", "FS", "FD", "FP"} else "m" if fs & {"M", "MS", "MD", "MP"} else None)
                if g != seg.get("g"):
                    bad_gender.append(f"{sura}:{a_}:{w_}:{g_}")
                # lesson 5: number from the same list; a gender with no number is one
                n = None if g is None else "p" if fs & {"MP", "FP"} else "d" if fs & {"MD", "FD"} else "s"
                if n != seg.get("n"):
                    bad_number.append(f"{sura}:{a_}:{w_}:{g_}")
                if (None if voc else raw_state(tag, feat)) != seg.get("st"):
                    bad_state.append(f"{sura}:{a_}:{w_}:{g_}")
                back = "".join(BW_BACK.get(ord(c), "?") for c in seg["ar"])
                if back != form:
                    bad_form.append(f"{sura}:{a_}:{w_}:{g_} {back}!={form}")
                # lesson 17: the words of asking the books count as nouns, read from the raw lemma
                noun_intg = tag == "INTG" and any(x in ("LEM:man", "LEM:maA", "LEM:kam", "LEM:>aY~", "LEM:maA*aA",
                                                            "LEM:kayof", "LEM:mataY`", "LEM:>ayon", "LEM:>ay~aAn")
                                                  for x in feat.split("|"))
                if ("ism" if tag in NOUNS or noun_intg else "fil" if tag == "V" else "harf") != seg["k"]:
                    bad_kind.append(f"{sura}:{a_}:{w_}:{g_}")
check("every published Qurʾān word converts back to the corpus's own spelling",
      not bad_form, "; ".join(bad_form[:4]))
check("every practice answer agrees with the corpus's tag", not bad_kind, "; ".join(bad_kind[:4]))
check("every lesson 2 answer agrees with the corpus's case and mood", not bad_state, "; ".join(bad_state[:4]))
check("every lesson 4 answer agrees with the corpus's gender", not bad_gender, "; ".join(bad_gender[:4]))
check("every lesson 5 answer agrees with the corpus's number", not bad_number, "; ".join(bad_number[:4]))
_st = lambda ref: L["suras"][ref[0]][int(ref[1]) - 1][1][int(ref[2]) - 1][-1].get("st")
# lesson 3's signs against an answer key written from the grammar, not from the builder: each
# is a word the lesson or its practice turns on, chosen because a last-vowel guess gets it wrong
_seg = lambda ref: [g for g in L["suras"][ref.split(":")[0]][int(ref.split(":")[1]) - 1][1][int(ref.split(":")[2]) - 1] if g.get("st")][0]
KEY = {"109:1:3": "waw", "109:3:3": "waw", "109:2:4": "nun", "111:1:2": "alif", "111:1:3": "ya",
       "1:2:4": "ya", "103:3:5": "kasra", "109:6:4": "assumed", "111:3:1": "assumed",
       "112:3:2": "sukun", "1:2:1": "damma", "103:2:2": "fatha", "111:3:2": "fatha"}
bad_sign = [f"{r} {_seg(r).get('sg')}!={k}" for r, k in KEY.items() if _seg(r).get("sg") != k]
check(f"the sign of iʿrāb is right on all {len(KEY)} words of the answer key", not bad_sign, "; ".join(bad_sign))
GKEY = {"111:3:2": "none", "111:4:1": "taa", "111:4:2": "taa", "111:3:3": "taa", "111:1:2": "fd",
        "103:3:5": "fp", "111:5:3": "m"}
_gs = lambda ref: [g for g in L["suras"][ref.split(":")[0]][int(ref.split(":")[1]) - 1][1][int(ref.split(":")[2]) - 1] if g.get("g")][0].get("gs")
bad_gs = [f"{r} {_gs(r)}!={k}" for r, k in GKEY.items() if _gs(r) != k]
check(f"how the feminine shows is right on all {len(GKEY)} words of the key (nār has no sign)", not bad_gs, "; ".join(bad_gs))
# lesson 5's kinds of plural, by a key written from the grammar: sound by its ending, broken
# by its inside (ṭayr, aqṭār, namāriq), and ʿālamūna treated as the sound plural
_any = lambda ref: [g for g in (L["suras"].get(ref.split(":")[0]) or dict((str(k), v) for k, v in L["extra"].items()).get(ref.split(":")[0]))
                    if g[0] == int(ref.split(":")[1])][0][1][int(ref.split(":")[2]) - 1]
PKEY = {"109:3:3": "m", "1:2:4": "m", "103:3:5": "f", "55:33:10": "f", "105:3:3": "b",
        "55:33:9": "b", "88:15:1": "b", "105:3:4": "b"}
bad_pk = [f"{r} {[g.get('pk') for g in _any(r) if g.get('n')]}!={k}" for r, k in PKEY.items()
          if [g.get("pk") for g in _any(r) if g.get("n")] != [k]]
check(f"the kind of plural is right on all {len(PKEY)} words of the key", not bad_pk, "; ".join(bad_pk))
# lesson 6: definiteness, and why, by a key written from the books - including the words the
# practice must NOT ask: Abū Lahab's yadā (a kunya), ḥammālata (a participle's annexation is
# "only for lightness", Qaṭr p. 19) and ghayri
DKEY = {"1:2:3": "d:annexed", "109:6:2": "d:annexed", "111:3:3": "n:annexed", "109:3:3": "n:nun",
        "112:1:3": "d:name", "109:4:2": "d:pron", "111:5:3": "n:tanwin", "1:7:2": "d:rel",
        "112:2:2": "d:al", "111:1:2": None, "111:4:2": None, "1:7:5": None}
_df = lambda ref: [g.get("df") for g in _any(ref) if g.get("df")] or [None]
bad_df = [f"{r} {_df(r)}!={k}" for r, k in DKEY.items() if _df(r) != [k]]
check(f"definite or indefinite is right on all {len(DKEY)} words of the key", not bad_df, "; ".join(bad_df))
# lesson 7: the compound a word closes with the word before, by a key from the grammar - and
# rabbi after Allāhi (1:2), which looks annexed but is not: a proper name is never annexed
CKEY = {"1:4:3": "idafa", "1:2:4": "idafa", "105:1:7": "idafa", "1:6:3": "naat", "88:4:3": "naat",
        "55:5:2": "atf", "55:68:4": "atf", "1:2:3": None, "1:4:1": None}
_cp = lambda ref: [g.get("cp") for g in _any(ref) if g.get("cp")] or [None]
bad_cp = [f"{r} {_cp(r)}!={k}" for r, k in CKEY.items() if _cp(r) != [k]]
check(f"the compound is right on all {len(CKEY)} words of the key", not bad_cp, "; ".join(bad_cp))
# lesson 12: the first term of an iḍāfa - and li-llāhi before rabbi (1:2), which is not one,
# because a proper name is never annexed
C1KEY = {"1:4:1": "idafa", "1:4:2": "idafa", "1:2:3": "idafa", "1:4:3": None, "1:2:2": None}
_c1 = lambda ref: [g.get("c1") for g in _any(ref) if g.get("c1")] or [None]
bad_c1 = [f"{r} {_c1(r)}!={k}" for r, k in C1KEY.items() if _c1(r) != [k]]
check(f"the first term of an iḍāfa is right on all {len(C1KEY)} words of the key", not bad_c1, "; ".join(bad_c1))
c1_bad = [f"{sura}:{a_}:{w_ + 1}" for sura, ayas in list(L["suras"].items()) + list(L["extra"].items())
          for a_, ws in ayas for w_, segs in enumerate(ws)
          if any(g.get("c1") for g in segs) != (w_ + 1 < len(ws) and any(g.get("cp") == "idafa" for g in ws[w_ + 1]))]
check("a word is a first term exactly when the next word is annexed to it", not c1_bad, "; ".join(c1_bad[:4]))
# lessons 8 and 9: a joined word and an adjective take the state of the word before - checked
# on every one the page carries, from the page's own data
follow_bad = []
for sura, ayas in list(L["suras"].items()) + list(L["extra"].items()):
    for a_, ws in ayas:
        for w_, segs in enumerate(ws):
            for g in segs:
                if g.get("cp") in ("atf", "naat"):
                    prev = [x.get("st") for x in ws[w_ - 1] if x.get("st")]
                    if prev[-1:] != [g.get("st")]:
                        follow_bad.append(f"{sura}:{a_}:{w_ + 1}")
check("every joined word and adjective is in the state of the word before it", not follow_bad,
      "; ".join(follow_bad[:4]))
check("every kalima with a state has a sign",
      all(g.get("sg") for ayas in L["suras"].values() for _, ws in ayas for w in ws for g in w if g.get("st")))
# lesson 11: whose pronoun, re-read from the letters against al-Ājurrūmiyya's list of twelve
# (p. 13), not from the corpus's person tag the builder uses. Hiyah (101:10) carries the hāʾ of
# pause. A pronoun after a particle (la-kum) and iyyā- are not among the twelve.
TWELVE = {"انا": "1S", "نحن": "1P", "انت": "2MS 2FS", "انتما": "2D", "انتم": "2MP", "انتن": "2FP",
          "هو": "3MS", "هي": "3FS", "هيه": "3FS", "هما": "3D 3MD 3FD", "هم": "3MP", "هن": "3FP"}
_letters = lambda ar: "".join(c for c in ar.replace("أ", "ا").replace("ى", "ي") if "\u0621" <= c <= "\u064a")
pp_bad, pp_n = [], 0
for sura, ayas in list(L["suras"].items()) + list(L["extra"].items()):
    for a_, ws in ayas:
        for w_, segs in enumerate(ws):
            for g in segs:
                if g.get("pp"):
                    pp_n += 1
                    if g["pp"] not in TWELVE.get(_letters(g["ar"]), "").split():
                        pp_bad.append(f"{sura}:{a_}:{w_ + 1} {g['ar']} {g['pp']}")
check(f"every detached pronoun ({pp_n}) is one of the twelve, and the person its letters say",
      pp_n > 20 and not pp_bad, "; ".join(pp_bad[:4]))
_pp = lambda ref: [g.get("pp") for g in _any(ref) if g.get("pp")] or [None]
PPKEY = {"109:4:2": "1S", "112:1:2": "3MS", "109:3:2": "2MP", "109:6:1": None, "1:5:1": None}
bad_pp = [f"{r} {_pp(r)}" for r, k in PPKEY.items() if _pp(r) != [k]]
check(f"the person is right on all {len(PPKEY)} words of the key", not bad_pp, "; ".join(bad_pp))
# lesson 13: a joined pronoun in khafḍ, re-read from its letters (whose) and from the kalima
# before it in the same word (why: a noun annexed to it, or a particle) - not from the tags the
# builder reads
JOINED = {"ي": "1S", "نا": "1P", "ك": "2MS 2FS", "كما": "2D", "كم": "2MP", "كن": "2FP",
          "ه": "3MS", "ها": "3FS", "هما": "3D 3MD 3FD", "هم": "3MP", "هن": "3FP"}
pa_bad, pa_n = [], 0
for sura, ayas in list(L["suras"].items()) + list(L["extra"].items()):
    for a_, ws in ayas:
        for w_, segs in enumerate(ws):
            for gi, g in enumerate(segs):
                if g.get("pa"):
                    pa_n += 1
                    pers, why = g["pa"].split(":")
                    host = segs[gi - 1] if gi else None
                    ok_why = (why == "p" and any(x["t"] == "P" for x in segs[:gi])) or \
                             (why == "i" and host is not None and host["k"] == "ism" and host["t"] != "PRON")
                    lt = _letters(g["ar"])
                    if lt == "ا" and gi and _letters(segs[gi - 1]["ar"]).endswith("ن"):
                        lt = "نا"     # minnā, ʿannā: the pronoun's nūn merged into the particle's
                    if pers not in JOINED.get(lt, "").split() or not ok_why:
                        pa_bad.append(f"{sura}:{a_}:{w_ + 1}:{gi + 1} {g['ar']} {g['pa']}")
check(f"every joined pronoun in khafḍ ({pa_n}) has the person its letters say, after a noun or a particle",
      pa_n > 20 and not pa_bad, "; ".join(pa_bad[:4]))
_pa = lambda ref: [g.get("pa") for g in _any(ref) if g.get("pa")] or [None]
PAKEY = {"109:6:2": "2MP:i", "109:6:1": "2MP:p", "1:7:4": "3MP:p", "1:6:1": None, "1:7:3": None}
bad_pa = [f"{r} {_pa(r)}" for r, k in PAKEY.items() if _pa(r) != [k]]
check(f"the joined pronoun is right on all {len(PAKEY)} words of the key", not bad_pa, "; ".join(bad_pa))
# lesson 14: the called noun, re-read from the written word - a ḍamma or the tanwīn of fatḥa
# on its last letter, a pronoun joined to it, the next word annexed to it - not from the
# corpus's case, which disagrees with itself on yā qawmi and yā Mūsā
DAMMA, FATHATAN = "\u064f", "\u064b"
_last_vowel = lambda ar: next((c for c in reversed(ar) if c in DAMMA + FATHATAN + "\u0650\u064e"), "")
vc_bad, vc_n = [], 0
for sura, ayas in list(L["suras"].items()) + list(L["extra"].items()):
    for a_, ws in ayas:
        for w_, segs in enumerate(ws):
            for gi, g in enumerate(segs):
                if g.get("vc"):
                    vc_n += 1
                    annexed = any(x["t"] == "PRON" and x["p"] == "suffix" for x in segs) or \
                        (w_ + 1 < len(ws) and any(x.get("cp") == "idafa" for x in ws[w_ + 1]))
                    shape_ok = {"damm:alam": g["t"] == "PN" and not annexed,
                          "damm:maqsuda": g["t"] == "N" and not annexed and _last_vowel(g["ar"]) == DAMMA,
                          "nasb:mudaf": annexed,
                          "nasb:tanwin": not annexed and _last_vowel(g["ar"]) == FATHATAN}[g["vc"]]
                    if not shape_ok:
                        vc_bad.append(f"{sura}:{a_}:{w_ + 1} {g['ar']} {g['vc']}")
check(f"every called noun ({vc_n}) is built on ḍamma or in naṣb as its written shape says",
      vc_n >= 16 and not vc_bad, "; ".join(vc_bad[:4]))
_vc = lambda ref: [g.get("vc") for g in _any(ref) if g.get("vc")] or [None]
VCKEY = {"2:35:2": "damm:alam", "11:44:2": "damm:maqsuda", "36:30:1": "nasb:tanwin", "12:4:5": "nasb:mudaf",
         "71:2:2": "nasb:mudaf", "12:4:3": None}
bad_vc = [f"{r} {_vc(r)}" for r, k in VCKEY.items() if _vc(r) != [k]]
check(f"the called noun is right on all {len(VCKEY)} words of the key", not bad_vc, "; ".join(bad_vc))
# lesson 15: why a noun is in khafḍ, re-derived from the page's own segments - a particle in the
# word or as the whole word before (with only al- between), else the compound the word closes
kh_bad, kh_n = [], 0
for sura, ayas in list(L["suras"].items()) + list(L["extra"].items()):
    for a_, ws in ayas:
        for w_, segs in enumerate(ws):
            for gi, g in enumerate(segs):
                if g.get("kh"):
                    kh_n += 1
                    by_p = any(x["t"] == "P" for x in segs[:gi]) or \
                        (w_ and ws[w_ - 1][-1]["t"] == "P" and all(x["t"] == "DET" for x in segs[:gi]))
                    want = "harf" if by_p else {"idafa": "idafa", "naat": "tabi", "atf": "tabi"}.get(g.get("cp"))
                    if g.get("st") != "khafd" or g["kh"] != want:
                        kh_bad.append(f"{sura}:{a_}:{w_ + 1} {g['ar']} {g['kh']}")
check(f"every noun's reason for khafḍ ({kh_n}) is the particle, iḍāfa or following the page shows",
      kh_n > 20 and not kh_bad, "; ".join(kh_bad[:4]))
_kh = lambda ref: [g.get("kh") for g in _any(ref) if g.get("kh")] or [None]
KHKEY = {"1:1:1": "harf", "1:1:2": "idafa", "1:1:3": "tabi", "103:1:1": "harf", "1:2:3": None}
bad_kh = [f"{r} {_kh(r)}" for r, k in KHKEY.items() if _kh(r) != [k]]
check(f"the reason for khafḍ is right on all {len(KHKEY)} words of the key", not bad_kh, "; ".join(bad_kh))
# lesson 16: near or far, re-read from the letters - Qaṭr's "the far one is with the kāf"
dm_bad = [f"{sura}:{a_}:{w_ + 1} {g['ar']} {g['dm']}"
          for sura, ayas in list(L["suras"].items()) + list(L["extra"].items())
          for a_, ws in ayas for w_, segs in enumerate(ws) for g in segs
          if g.get("dm") and g["dm"] != ("far" if "ك" in _letters(g["ar"]) else "near")]
dm_n = sum(1 for ayas in list(L["suras"].values()) + list(L["extra"].values())
           for _, ws in ayas for segs in ws for g in segs if g.get("dm"))
check(f"every demonstrative ({dm_n}) is far exactly when it has a kāf", dm_n >= 14 and not dm_bad,
      "; ".join(dm_bad[:4]))
_dm = lambda ref: [g.get("dm") for g in _any(ref) if g.get("dm")] or [None]
DMKEY = {"2:2:1": "far", "2:5:1": "far", "106:3:3": "near", "2:35:14": "near", "2:2:2": None}
bad_dm = [f"{r} {_dm(r)}" for r, k in DMKEY.items() if _dm(r) != [k]]
check(f"near or far is right on all {len(DMKEY)} words of the key", not bad_dm, "; ".join(bad_dm))
# lesson 17: a word of asking, noun or particle, re-read from its letters: hal and the a- of
# asking are particles (Qaṭr's example of a particle is hal); man, kam, mā, mādhā, ayy nouns,
# and from Mughnī al-Labīb kayfa, matā, ayna and ayyāna; annā is left unasked
ASKS = {"هل": "harf", "ا": "harf", "من": "ism", "كم": "ism", "ما": "ism", "ماذا": "ism", "اي": "ism",
        "كيف": "ism", "متي": "ism", "اين": "ism", "ايان": "ism"}
qa_bad, qa_n = [], 0
for sura, ayas in list(L["suras"].items()) + list(L["extra"].items()):
    for a_, ws in ayas:
        for w_, segs in enumerate(ws):
            for g in segs:
                if g.get("qa"):
                    qa_n += 1
                    if ASKS.get(_letters(g["ar"])) != g["qa"].split(":")[0] or g["k"] != g["qa"].split(":")[0]:
                        qa_bad.append(f"{sura}:{a_}:{w_ + 1} {g['ar']} {g['qa']}")
check(f"every word of asking ({qa_n}) is the noun or particle its letters say", qa_n >= 15 and not qa_bad,
      "; ".join(qa_bad[:4]))
_qa = lambda ref: [g.get("qa", "").split(":")[0] for g in _any(ref) if g.get("qa")] or [None]
QAKEY = {"88:1:1": "harf", "23:112:2": "ism", "101:2:1": "ism", "105:1:3": "ism", "88:17:5": "ism",
         "51:12:2": "ism"}
bad_qa = [f"{r} {_qa(r)}" for r, k in QAKEY.items() if _qa(r) != [k]]
check(f"noun or particle is right on all {len(QAKEY)} words of asking in the key", not bad_qa, "; ".join(bad_qa))
# lesson 18: a relative noun's own form or a shared one, re-read from its letters - Qaṭr's list
# (alladhī, allatī, alladhīna, allātī, allāʾī: the l-dh / l-t forms) against man and mā
def _rel_kind(ar):
    lt = _letters(ar)
    return "shared" if lt in ("من", "ما") else "specific" if any(x in lt for x in ("لذ", "لت", "لا")) else None
rl_bad, rl_n = [], 0
for sura, ayas in list(L["suras"].items()) + list(L["extra"].items()):
    for a_, ws in ayas:
        for w_, segs in enumerate(ws):
            for g in segs:
                if g.get("rl"):
                    rl_n += 1
                    if _rel_kind(g["ar"]) != g["rl"]:
                        rl_bad.append(f"{sura}:{a_}:{w_ + 1} {g['ar']} {g['rl']}")
check(f"every relative noun ({rl_n}) is specific or shared as its letters say", rl_n >= 16 and not rl_bad,
      "; ".join(rl_bad[:4]))
_rl = lambda ref: [g.get("rl") for g in _any(ref) if g.get("rl")] or [None]
RLKEY = {"1:7:2": "specific", "89:8:1": "specific", "2:8:3": "shared", "109:2:3": "shared", "1:7:1": None}
bad_rl = [f"{r} {_rl(r)}" for r, k in RLKEY.items() if _rl(r) != [k]]
check(f"specific or shared is right on all {len(RLKEY)} words of the key", not bad_rl, "; ".join(bad_rl))
# lesson 19: faʿala, faʿila or faʿula, re-read from the ARABIC script - the vowel written on the
# second letter (al-Miftāḥ p. 36) - not from the corpus's Buckwalter that the builder reads
VOWEL19 = {"\u064e": "a", "\u0650": "i", "\u064f": "u"}
def _middle_vowel(ar):
    n = 0
    for c in ar:
        if "\u0621" <= c <= "\u064a":
            n += 1
        elif n == 2 and c in VOWEL19:
            return VOWEL19[c]
    return None
bb_bad, bb_n, bb_missing = [], 0, []
for sura, ayas in list(L["suras"].items()) + list(L["extra"].items()):
    for a_, ws in ayas:
        for w_, segs in enumerate(ws):
            for g in segs:
                fs, r = set(g.get("f") or []), g.get("root") or ""
                bare = (g.get("t") == "V" and "PERF" in fs and "PASS" not in fs
                        and not any(x.startswith("(") and x != "(I)" for x in fs)
                        and len(r) == 3 and not set(r) & set("wyA") and r[1] != r[2])
                if g.get("bb"):
                    bb_n += 1
                    if not bare or _middle_vowel(g["ar"]) != g["bb"]:
                        bb_bad.append(f"{sura}:{a_}:{w_ + 1} {g['ar']} {g['bb']}")
                elif bare and _middle_vowel(g["ar"]) and g["ar"][1:2] != "\u0651":
                    bb_missing.append(f"{sura}:{a_}:{w_ + 1} {g['ar']}")
check(f"every bare past verb's pattern ({bb_n}) is the vowel written on its second letter",
      bb_n >= 16 and not bb_bad, "; ".join(bb_bad[:4]))
check("no bare sound past verb on the page is left without its pattern", not bb_missing,
      "; ".join(bb_missing[:4]))
_bb = lambda ref: [g.get("bb") for g in _any(ref) if g.get("bb")] or [None]
BBKEY = {"105:1:4": "a", "75:7:2": "i", "61:3:1": "u", "101:6:3": "u", "26:80:2": "i", "96:4:2": None}
bad_bb = [f"{r} {_bb(r)}" for r, k in BBKEY.items() if _bb(r) != [k]]
check(f"faʿala, faʿila or faʿula is right on all {len(BBKEY)} verbs of the key", not bad_bb, "; ".join(bad_bb))
# lesson 20: what an active past verb is built on, re-read from the ARABIC script - the mark
# written on its last letter (al-Miftāḥ p. 53) - not from the person tag the builder reads.
# A woman's silent -t is a sign, not the verb's letter, so it is set aside; a doubled first
# letter in what follows (kunnā, ʿabadtum) has swallowed the verb's last letter, which is silent.
def _end_mark(stem_ar, after_ar, fem):
    if "\u0651" in after_ar[:3]:
        return "o"
    lt = [i for i, c in enumerate(stem_ar) if "\u0621" <= c <= "\u064a"]
    end = lt[-2] if fem and stem_ar[lt[-1]] == "\u062a" else lt[-1]
    marks = stem_ar[end + 1:next((i for i in lt if i > end), len(stem_ar))]
    return "a" if "\u064e" in marks else "u" if "\u064f" in marks else "o"
md_bad, md_n, md_missing = [], 0, []
for sura, ayas in list(L["suras"].items()) + list(L["extra"].items()):
    for a_, ws in ayas:
        for w_, segs in enumerate(ws):
            for i, g in enumerate(segs):
                fs, r = set(g.get("f") or []), g.get("root") or ""
                active = g.get("t") == "V" and "PERF" in fs and "PASS" not in fs and r and r[-1] not in "wy"
                after = "".join(x["ar"] for x in segs[i + 1:])
                if g.get("md"):
                    md_n += 1
                    if not active or _end_mark(g["ar"], after, bool(fs & {"3FS", "3FD"})) != g["md"]:
                        md_bad.append(f"{sura}:{a_}:{w_ + 1} {g['ar']} {g['md']}")
                elif active:
                    md_missing.append(f"{sura}:{a_}:{w_ + 1} {g['ar']}")
check(f"every active past verb's ending ({md_n}) is the mark written on its last letter",
      md_n >= 16 and not md_bad, "; ".join(md_bad[:4]))
check("no active past verb on the page is left without its ending", not md_missing,
      "; ".join(md_missing[:4]))
_md = lambda ref: [g.get("md") for g in _any(ref) if g.get("md")] or [None]
MDKEY = {"96:2:1": "a", "111:1:1": "a", "106:4:2": "a", "103:3:3": "u", "1:7:3": "o", "109:4:5": "o",
         "97:1:2": "o", "2:183:4": None, "111:2:2": None}
bad_md = [f"{r} {_md(r)}" for r, k in MDKEY.items() if _md(r) != [k]]
check(f"fatḥa, ḍamma or sukūn is right on all {len(MDKEY)} verbs of the key", not bad_md, "; ".join(bad_md))
# lesson 21: whose is a past verb's doer, re-read from the WRITTEN letters after the verb, not
# the person tag the builder reads. Only a silent last letter takes a doer's -tu, -ta or -nā
# (lesson 20); after a long ā (ātānā, "He gave us") or a vowel, what follows is not the doer.
def _whose(stem_ar, after_ar, fem):
    lt = _letters(stem_ar)
    if not lt or lt[-1] in "اي" and stem_ar.rstrip("\u0670\u0653\u0654")[-1:] in "اى" \
            or _end_mark(stem_ar, after_ar, fem) != "o":
        return "3"
    a = _letters(after_ar.replace("\u0670", "ا"))      # -nā is often written with a dagger alif
    if a[:1] == "ن":
        return "1" if a[1:2] == "ا" else "3"
    if a[:1] == "ت":
        vowel = after_ar[after_ar.index("ت") + 1:][:2]
        return "1" if "\u064f" in vowel and a[1:2] != "م" else "2"
    return "3"
dp_bad, dp_n, dp_missing = [], 0, []
for sura, ayas in list(L["suras"].items()) + list(L["extra"].items()):
    for a_, ws in ayas:
        for w_, segs in enumerate(ws):
            for i, g in enumerate(segs):
                fs = set(g.get("f") or [])
                active = g.get("t") == "V" and "PERF" in fs and "PASS" not in fs
                after = "".join(x["ar"] for x in segs[i + 1:])
                if g.get("dp"):
                    dp_n += 1
                    if not active or _whose(g["ar"], after, bool(fs & {"3FS", "3FD"})) != g["dp"]:
                        dp_bad.append(f"{sura}:{a_}:{w_ + 1} {g['ar']}+{after} {g['dp']}")
                elif active:
                    dp_missing.append(f"{sura}:{a_}:{w_ + 1} {g['ar']}")
check(f"every active past verb's doer ({dp_n}) is whose its written ending says",
      dp_n >= 17 and not dp_bad, "; ".join(dp_bad[:4]))
check("no active past verb on the page is left without its doer", not dp_missing, "; ".join(dp_missing[:4]))
_dp = lambda ref: [g.get("dp") for g in _any(ref) if g.get("dp")] or [None]
DPKEY = {"89:24:3": "1", "108:1:2": "1", "1:7:3": "2", "109:4:5": "2", "111:2:2": "3", "103:3:3": "3",
         "111:1:1": "3", "2:183:4": None}
bad_dp = [f"{r} {_dp(r)}" for r, k in DPKEY.items() if _dp(r) != [k]]
check(f"speaker, spoken to or absent is right on all {len(DPKEY)} verbs of the key", not bad_dp, "; ".join(bad_dp))
# lesson 22: a noun in rafʿ, the doer or the mubtadaʾ. Re-read from the WRITTEN ending - ḍamma
# or ḍammatān on the last letter, or a plural's -ūna or a dual's -āni - not the case tag; a
# pronoun or demonstrative at the head has no ending to show. Then the position: a mubtadaʾ
# heads its āya; a doer stands straight after a word that holds a verb.
def _rafʿ_written(ar, after=""):
    lt = [i for i, c in enumerate(ar) if "\u0621" <= c <= "\u064a"]
    marks = ar[lt[-1] + 1:] if lt else ""
    tail = _letters(ar)
    return ("\u064f" in marks or "\u064c" in marks or tail[-2:] in ("ون", "ان")
            or tail[-1:] == "ا" and "\u064b" not in ar   # a dual that lost its nūn: yadā
            or ar.rstrip("\u0670")[-1:] == "ى"            # a sign that cannot show: mūsā
            or _letters(after)[:1] == "ي")                 # nor before "my": ʿahdī
rf_bad, rf_n = [], 0
for sura, ayas in list(L["suras"].items()) + list(L["extra"].items()):
    for a_, ws in ayas:
        for w_, segs in enumerate(ws):
            for g in segs:
                if not g.get("rf"):
                    continue
                rf_n += 1
                gi = segs.index(g)
                shown = _rafʿ_written(g["ar"], "".join(x["ar"] for x in segs[gi + 1:])) \
                    or g.get("t") == "DEM" or g.get("t") == "PRON" and _letters(g["ar"]) in TWELVE
                place = w_ == 0 if g["rf"] == "mubtada" else \
                    w_ > 0 and any(x.get("t") == "V" for x in ws[w_ - 1])
                if not (shown and place):
                    rf_bad.append(f"{sura}:{a_}:{w_ + 1} {g['ar']} {g['rf']}")
check(f"every doer or mubtadaʾ ({rf_n}) shows rafʿ in its letters and stands where it should",
      rf_n >= 18 and not rf_bad, "; ".join(rf_bad[:4]))
_rf = lambda ref: [g.get("rf") for g in _any(ref) if g.get("rf")] or [None]
RFKEY = {"110:1:3": "fail", "2:255:10": "fail", "23:1:3": "fail", "55:1:1": "mubtada", "2:2:1": "mubtada",
         "2:255:1": "mubtada", "111:2:4": None, "89:22:3": None, "2:124:4": None, "2:2:2": None, "1:5:1": None}
bad_rf = [f"{r} {_rf(r)}" for r, k in RFKEY.items() if _rf(r) != [k]]
check(f"doer or mubtadaʾ is right on all {len(RFKEY)} nouns of the key", not bad_rf, "; ".join(bad_rf))
# the curriculum follows IQL's fifty topics in order, and every written lesson sits in one
check("the curriculum has 50 topics, each with its book's words or a written lesson",
      len(L["curriculum"]) == 50 and all(t["matn"] or t["lessons"] for t in L["curriculum"]))
check("every written lesson is placed in a topic",
      sorted(n for t in L["curriculum"] for n in t["lessons"]) == [x["n"] for x in L["lessons"]])
check("lam yalid is in jazm, naʿbudu in rafʿ, and huwa has no state",
      (_st("112:3:2".split(":")), _st("1:5:2".split(":")), _st("112:1:2".split(":"))) == ("jazm", "raf", None))
# every quotation the page shows - lesson matn, example anchors, terms - in the raw page it cites
quoted = []
for les in L["lessons"]:
    for i, st in enumerate(les["steps"], 1):
        if st["matn"]:
            quoted.append((f"lesson {les['n']} step {i}", st["matn"]))
        quoted += [(f"lesson {les['n']} example {ex[0]}", ex[3]) for ex in st["examples"] if len(ex) > 3]
quoted += [(f"term {k}", t["book"]) for k, t in L["terms"].items() if "book" in t]
quoted += [(f"topic {t['n']}", t["matn"]) for t in L["curriculum"] if t["matn"]]
miss = [w for w, q in quoted
        if nasab.normalise(q["q"]) not in nasab.normalise(raw_page(q["work"], q["vol"], q["page"])
                                                          + " " + raw_page(q["work"], q["vol"], q["page"] + 1))]
check(f"all {len(quoted)} lesson, example and term quotations are in the raw page they cite",
      not miss, "; ".join(miss))
# and the check can fail: Ibn Ajurrum's definition of i'rab is on page 6, not page 5
check("a genuine matn phrase from the next page is rejected",
      nasab.normalise("الإعراب هو تغيير أواخر الكلم") not in
      nasab.normalise(raw_page("Ajrumiyya", 1, 5)))
miss = [f"{r} {w}" for r, rt in L["roots"].items() for w, e in rt["entries"].items()
        if e and nasab.normalise(e["q"]) not in nasab.normalise(
            raw_page(w, e["vol"], e["page"]) + " " + raw_page(w, e["vol"], e["page"] + 1))]
check(f"all {sum(1 for rt in L['roots'].values() for e in rt['entries'].values() if e)} "
      "dictionary quotations are in the raw pages they cite", not miss, "; ".join(miss[:4]))
# the corpus's licence asks that its notice be reproduced; check every line of it is there
head = []
for line in open(f"{ROOT}/corpus/QuranicCorpus.txt", encoding="utf-8"):
    if line.startswith("LOCATION"):
        break
    t = line.strip("#= \r\n")
    if t:
        head.append(t)
check("the corpus's copyright notice is reproduced whole",
      all(t in L["notice"] for t in head), next((t for t in head if t not in L["notice"]), ""))

print(f"\n{ok} checks passed.")
