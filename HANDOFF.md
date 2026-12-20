<!-- SPDX-License-Identifier: GPL-3.0-or-later
     Wasl - a verifiable nasab. Copyright (C) 2026 Hendra Saputra. -->

# HANDOFF

You are picking up **Wasl** (وصل, "the link") — a genealogy of the Prophet Muḥammad ﷺ, his
household, the Ṣaḥāba and the Arab tribes, in which **every single assertion is traceable to a
page of a pinned Arabic primary text, and a script re-reads that page to prove it.**

That last clause is the whole project. A genealogy site is easy; one where a stranger can
check any line against the book is not. If you change nothing else, keep that.

**Live:** <https://wasl.hensap.id> · **Repo:** <https://github.com/hendrasaputra/wasl>

---

## 1. Where things stand

| | |
|---|---|
| People | 2,502 |
| Claims | 4,074 — every one re-read from the corpus |
| Parent edges | 2,499 |
| Ṣaḥāba | 443 |
| Biographical entries pinned | 112, for 45 of the 48 Who's who people |
| Summaries | 44, 7,476 words, 398 anchored sentences |
| Languages | English, Indonesian, Malay — complete |
| Data checks | 79 independent + 22 parser regressions |
| Responsive checks | CI: tree phone/tablet/desktop + biography phone |
| Learning section | learn.html: a 50-topic curriculum in IQL's order (Fundamentals of Arabic Grammar and Morphology), every topic with its matn and checked Qurʾān examples; lessons 1-19 written (topics 1-18); 74 terms, 49 roots; sources al-Ājurrūmiyya, Qaṭr al-Nadā, al-Miftāḥ fī l-Ṣarf, Mughnī al-Labīb; English with reviewed Malay and Indonesian (Dec 2026) |
| Interface | index.html is person-first: search, then one person with their thread of descent (sources on every link), brief, family and the books. tree.html keeps the whole-tree explorer (Sept 2026) |
| Sources | 8 OpenITI texts, pinned by version URI |

Phases 1–8c are done. CI gates every push; `main` deploys after verification.

---

## 2. Running it, from nothing

```bash
git clone https://github.com/hendrasaputra/wasl && cd wasl
./fetch.sh              # ~38MB of Arabic into corpus/ (gitignored, checksummed)
python3 validate.py     # proves every quote. MUST pass before any commit
python3 test_wasl.py    # independent checks. Also must pass
python3 build.py        # regenerates index.html (front door) and tree.html (whole tree)
```

No dependencies beyond Python 3. `python3 -m http.server` and open `index.html` to look at it.

To regenerate the biography pages locally (CI does this on every deploy):

```bash
python3 tools/build_entries.py --write     # re-pin the entries
python3 tools/build_summaries.py --write   # re-check every summary anchor
python3 tools/build_bios.py                # writes bio/*.html
```

---

## 3. The four documents, and what each is for

Keep them apart or they drift.

- **README.md** — what the project is, for a visitor. Public-facing.
- **CLAUDE.md** — the **rules**. Non-negotiables, conventions, the replay pipeline, and every
  hard-won lesson about the parsers. Read this before touching `tools/`.
- **PLAN.md** — the record of what each phase did and why.
- **HANDOFF.md** — this file. Orientation, current state, traps, open threads.

---

## 4. The map

**Source of truth is two files.** Everything else is derived.

```
people.jsonl      identity only - name, sex, kunya, tribe. NO relationships, NO dates
claims.jsonl      every relationship, name, kunya and date, each with work/vol/page/ar/en
```

Everything downstream:

```
sources.tsv       the 8 pinned texts. A claim may only cite a key that appears here
fetch.sh          downloads into corpus/ and verifies the committed SHA256SUMS
nasab.py          corpus access: index / clean / locate / page_text. Shared by everything
validate.py       THE GATE. Re-reads every quote at its cited page
test_wasl.py      the second opinion. Shares no code with the indexer
build.py          people + claims -> index.html and tree.html (committed, so CI can prove them current)
template.html     the front door: one person, their line of descent with the sources on every
                  link, the brief, the family, what the books say. Routes on the hash.
tools/tree_template.html  the whole tree as an explorer, with columns and filters
template.html     the page shell: palette, layout, tree, columns, search, i18n
entries.jsonl     where each Who's who person's biography sits in which book
summaries.jsonl   the hand-written briefs, each sentence anchored to an Arabic phrase
```

`tools/` holds extraction and maintenance. The ones you are most likely to touch:

```
ingest.py         the Store: mint people, add claims, refuse what the corpus lacks
extract_walad.py  the 'fa-walada X: A, B, C' parser that built most of the tree
entries.py        pins each biographical entry, and derives its page span
summaries.py      the summaries themselves (data). summaries_i18n.py holds id/ms
directory.py      the Who's who list, shared by build.py and the kunya passes
i18n.py           interface strings and gloss templates
merge.py          collapse duplicates, cut copied spines, unweld broken chains
prune.py          repair mis-cut names, then drop what was never a name
```

---

## 5. Rules you cannot break

The full list is in CLAUDE.md. The four that matter most:

1. **No uncited assertion.** Every edge, name, kunya and date is a claim with a work, volume,
   page and verbatim Arabic.
2. **Quotes are verbatim from `corpus/`.** Never hand-type Arabic from memory. Copy it out of
   the file. `validate.py` will catch you, but the point is not to need it to.
3. **Never resolve a disagreement by deleting one side.** If the sources differ, record every
   reading. The interface shows all of them.
4. **Never invent a date.** Every date carries a `date_basis`. A blank is correct; a guess is
   not.

And the meta-rule: **model proposes, script verifies, human approves.** A draft that has not
passed `validate.py` is not data.

---

## 6. Traps — read this section twice

Every one of these has already happened here, most of them more than once.

**A plausible name attached to the wrong man is invisible in totals.** It is the recurring
failure of this project. `validate.py` cannot catch it, because the quote genuinely is on the
page. Only reading the output catches it. **Always sample fifteen lines before writing.**

**`nasab.locate()` returns the FIRST occurrence in a work.** Load-bearing in
`build_summaries.py` — an anchor not distinctive enough to sit only in its own entry resolves
elsewhere and fails the span check, which is the point. It also makes `locate()` unsound for
short strings: `عمر بن الخطاب` occurs on hundreds of pages, so `entries.py` derives entry spans
from milestone positions in the file instead, never from a text search.

**The checker can share the bug.** `validate.py` imports `nasab.py`. Twice it has reported a
clean run over wrong data — the repeated page marker in Ibn Saʿd, and `PAGE_RE` reading three
digits of a four-digit milestone, which put **286 claims on a page a tenth of the true one**
while every quote still "verified". Both were found by `test_wasl.py`, which slices the raw
file by hand. **A new check must not import the thing it checks.**

**A one-name chain identifies nobody.** Ask the corpus how ambiguous its own phrase is
(`continuations()`), never the tree. A bare `ولد إبراهيم:` gave the Prophet's infant son six
descendants; Ibn Ḥazm continues that name 55 different ways.

**A partial chain match is a wrong answer, so it must be no answer.** Matching a suffix hung
Qaḥṭānī clans under Quraysh off a stray `Zayd`.

**Order in the pipeline is load-bearing.** `prune` before `merge`: prune *repairs* names, and a
repair can create the duplicate merge exists to see. Run it the other way and ʿAlī ends up with
two sons called ʿUmar.

**A cleanup that deletes the real thing is worse than the mess.** The first `uncopy()` was off
by one and flagged Kināna, Mudrika and al-Naḍr themselves. It was reverted, not trusted.

**The build must be deterministic.** Iterating a `set` made `index.html` different on every
build, because Python randomises string hashing per process — and CI could no longer tell a
stale page from a fresh one. Sort anything unordered before it reaches the page.

**When a parser is wrong, fix the parser and REPLAY.** Patching the output leaves the same
class of error in the thousands of nodes you did not look at. The replay recipe is in
CLAUDE.md and takes about ten minutes.

**Learning-section traps are in CLAUDE.md** under "The learning section": escapes a tool
decodes, spans that break Arabic joining, al-Rāghib's displaced headings, and Ibn Fāris's gap
at page 188. Each one looked right on screen until it was checked.

---

## 7. How to know you have not broken anything

```bash
python3 validate.py && python3 test_wasl.py && python3 build.py
git diff --exit-code index.html tree.html   # must be clean, or you forgot to rebuild
```

For anything touching `build.py` or `template.html`, **prove the output is unchanged** when it
should be:

```bash
cp index.html /tmp/before.html && python3 build.py && diff /tmp/before.html index.html
```

That is not ceremony. A comment-only refactor of the search-index line silently changed 5.6KB
of output; the diff is what caught it.

For an ad-hoc responsive check, add `?responsive-check=1` to a tree or biography URL. The
page records the result on `<html>` as `data-responsive-failed`; CI checks phone, tablet and
desktop tree views plus a phone biography view in headless Chrome.

CI runs all of this on every push, verifies that fetching cannot rewrite the corpus pin, and
refuses to deploy if any data, parser, generated-page or responsive check fails.

---

## 8. Open threads

Nothing here is broken. These are the things worth doing next, with the method for each.

**Drafts** (not committed; regenerate with tools/assist.py, a few minutes each). The default
local model is now `qwen3.5:9b`. Malay, lesson 1: qwen verified 106/117 lines against Gemma's
97, and the meaning review then changed 72 of them - "speech" as *nasib* (fate), "the
accusative" as *maf'ul bihi*, "the jussive" as *isim fiil*, "grammarians" as *ahli tafsir*,
"guide" as *pemandu* (a driver), an oath as *dengan Allah* for *demi Allah*, the Arabic
words *ismi* and *-him* turned into Malay. Every one passed the checks. The reviewed file
marks each line `reviewed`, keeps the model's text under `model` and the reason under
`fixed`; `translate-learn` keeps reviewed lines while their English is unchanged. The
reviewed Malay is committed in `tools/learn_i18n.py` and shown when MS is chosen; the page
opens in English (its own `wasl-learn-lang` key, so the front door's choice does not carry
over). `build_learn.check()` re-checks each line and fails on one whose English is gone.
Indonesian went the same way: qwen verified 114/117, the review rewrote 77 ("the genitive"
as *marfūʿ*, which is the nominative; "the article" as *kata sandung* glossed *siang*,
midday; "speech" as *kata*, word). Both languages are in `tools/learn_i18n.py`.

**The biggest untapped seam: mothers.** `tools/assist.py extract-mothers WORK v:p v:p` finds
them with a PATTERN, not a model: on Ibn Saʿd 3:5-40 the model found 18 and missed two - ʿAlī's
mother and the mother of al-Ḥasan and al-Ḥusayn - which the pattern found. Over all of Ibn Saʿd
the pattern gives 3,538; the exclusions (full sibling *li-abīhi wa-ummihi*, narrative, isnad)
and inclusions (comma or colon after the word, a mother named Wahba) are each a shape sampled
from the corpus and kept in `test_assist.py`. About one in twenty cuts is doubtful - no
punctuation, so it runs on into the next clause - and only those go to the model, which may
only shorten the statement or say it is not one; qwen trimmed all three in 10:38-60 right.
`drafts/mothers_IbnSad.jsonl` holds 48 (3:5-40 and 10:38-60); the 20 from vol. 3 are
reviewed with an `of` field saying whose mother each names. **That is the hard part, and the
parser's job:** "wa-ummuhā" after a mother's own statement is HER mother - on 3:18 Umāma's
mother Zaynab, then Zaynab's mother Khadīja, in a row inside ʿAlī's list of children; and
one names the mother of a daughter "not named to us". Attaching by nearest name would hang
both on ʿAlī. `umm walad` names no one and must not be minted. All 48 are now reviewed. Vol. 10 is the
easy case and the rule to start with: *wa-ummuhā* straight after a numbered entry heading
(`4932- صفية بنت عبد المطلب`) is that entry's woman - 26 of 28. The other two are a repeat
inside a ḥadīth (corroboration, not a second claim) and a shorter lineage the text itself
gives. And the first disagreement: Ḥamza's mother is Hāla bt. **Uhayb** at 3:7 and Ṣafiyya's
Hāla bt. **Wuhayb** at 10:41 - one woman, since Ṣafiyya is 'Ḥamza's sister by his mother'.
Rule 3: both readings, `variant_of`. The corpus carries roughly **6,548 `wa-ummuhu X bint
Y…` formulas** against the 8 `mother_of` claims we hold — 3,645 in Ibn Saʿd alone. The shape is
the same one `extract_walad.py` already parses (a name followed by a chain), so the parser
mostly exists. This would put women into a tree that is male almost by construction.

**One companion still cannot anchor.** `عبادة بن الصامت بن قيس` is reported by
`phase6b_notables.py`, not guessed at. He needs a hand-quoted chain, like the other marquee
names. Zayd b. Thābit and the seven incorrectly male women were resolved by the parser replay.

**al-ʿAbbās b. ʿAbd al-Muṭṭalib has no entry heading** in Usd al-Ghāba or al-Istīʿāb — searched
by name, chain and kunya. The printed books certainly have one; OpenITI's markup never opens
it. He is pinned to Ibn Saʿd alone. If a better version of either text appears, revisit.

**English references were tried and withdrawn.** Guillaume's translation of Ibn Hishām was
pinned and removed; the reasoning is in CLAUDE.md and LICENSING.md §4. **Do not repeat the
attempt on the same archive.org scans.** The short version: 431 leaves for 813 pages means page
boundaries cannot be recovered, the index OCR loses ~40% of entries including nearly everything
under ʿayn, and pinning the headword `Husayn` returned *a poet* while every automated test
passed. If English references are added later they go in as **bibliography**, entered from a
copy in hand and marked unverifiable by script.

**196 transliterations are provisional** — the consonant-skeleton fallback, flagged in the data
and badged in the page. Adding readings to `tools/translit.py` and re-running
`tools/retranslit.py --write` reduces the count.

**The learning section is nineteen lessons deep, in a fifty-topic curriculum.** The order is the
IQL Foundation's course (`lessons.CURRICULUM`, table in PLAN-arabic.md); that page names topics
only, so each topic rests on a matn phrase (al-Ājurrūmiyya, Qaṭr al-Nadā, or al-Miftāḥ for
ṣarf) and Qurʾān examples whose claims the corpus bears out. Writing a lesson for a topic means
adding it to LESSONS and naming it in that topic's `lessons`; check() fails on a lesson in no
topic. Lesson 4 (Gender) added the `gender` practice: `build_learn.gender()` and
`gender_sign()` give each noun `g` and how its feminine shows (`gs`: tāʾ, -āt, dual, or no sign,
as nār). An example outside the practice sūras - Ibn Hishām's own 10:57 and 49:14 - is an extra
āya, so the reader and the roots library stay the practice sūras'. Practice explanations go
through `R("...")` in the template; `assist.learn_strings()` collects every R() string, so they
are drafted, checked and reviewed like lesson lines, and check_i18n fails a translation that
drops a `{slot}`. A new reason must be an R() string literal in double quotes, or it stays
English. Lesson 5 (Number) added the `number` practice and three
answers decided per āya by `build_learn.aya_data()`: `n` (singular, dual, plural), `pk` (the
kind of plural), and - for the lessons after it - `df` (definite, and why) and `cp` (iḍāfa, naʿt
or ʿaṭf with the word before). A practice may now add single āyāt from other sūras (`ayas`) and
ask only one kind of compound (`only`); `check_practice()` counts what each will ask. Lesson 6 (definite and indefinite) practises `df`; `build_learn.definite()` leaves out
what our books do not settle - a kunya (Abū Lahab), ghayr, and a participle annexed to what it
governs (Qaṭr p. 19: that annexation is "only for lightness"). Lesson 7 (compounds) practises
`cp`, which reuses shows()'s idafa, naat and atf tests on every word. Lesson 8 (ʿaṭf) asks the
state of only the joined words (`only: "atf"`); test_wasl checks that every joined word and
adjective on the page has the state of the word before it. Lesson 9 (naʿt) asks the same of the
adjectives; a plural of things with a feminine singular adjective (namāriqu maṣfūfatun) is a
marked note, since neither book states that rule on these pages. Lesson 10 (the nominal
sentence) practises on chosen āyāt only (`suras: []`), so al-Ikhlāṣ's verbal 3-4 stay out of a
nominal-sentence drill. Lesson 11 (the detached pronouns) adds the `person` mode: the
builder's `person()` puts `pp` (1S, 3MP...) on al-Ājurrūmiyya's twelve only - a pronoun after
a particle (la-kum) is attached, and iyyā- is the detached pronoun of naṣb, not of the twelve.
test_wasl re-reads each from its letters against the list. Lesson 12 (iḍāfa) marks the FIRST
term too (`c1`, set in aya_data from the next word's `cp`), so `only: "idafa"` drills both
terms. Lesson 13 adds `attached()`: `pa` ("3MP:i") on a joined pronoun in khafḍ, annexed to a
noun (i) or after a particle (p); a pronoun on a verb, on inna or on another pronoun is not one.
Lesson 14 adds `vocative()`: `vc` ("damm:alam", "nasb:mudaf") on the noun yā calls, decided
from al-Ajurrumiyya's five kinds and the written shape - never the corpus's case, which tags
yā qawmi both ways. Its claims are a branch in shows(), not the table: shows() builds every
claim eagerly, and voc_of() calls compound(), which calls shows() - in the table it recursed.
Lesson 15 adds `khafd_why()`: `kh` (harf, idafa, tabi) on a noun in khafḍ, al-Ajurrumiyya's
three makhfūḍ; a wa- joining across an āya boundary has no `cp`, so it is left out.
Lesson 16 adds `pointing()`: `dm` near or far by the kāf (Qaṭr p. 8); lemma ذا is left to
lesson 17, where after mā or man it is a relative.
Lesson 17 changes `quran.kind()`: man, mā, mādhā, kam and ayy are nouns (`NOUN_INTG`), not
the corpus's INTG particle, site-wide; and `state()` gives no word of asking a state, because
the corpus calls ayyi in min ayyi shayʾin (80:18) rafʿ. test_wasl's raw-tag re-derivation
knows the same lemmas. Kayfa, matā, ayna and ayyāna joined them from Mughnī al-Labīb (added
to sources.tsv for it, the JK copy: the Shamela copy of the same edition has 548 page markers
at P000); annā stays unclassed, since Mughnī names it only in Ibn ʿAṭiyya's view.
Lesson 18 adds `relative()`: `rl` specific (the alladhī family) or shared (man, mā), Qaṭr p. 9.
Lesson 19 is the first ṣarf lesson, from al-Miftāḥ pp. 26-36. It adds `bab()`: `bb` (a, i, u),
the vowel on the ʿayn of a bare sound past verb, faʿala, faʿila or faʿula. Weak, hamzated and
doubled roots, the passive and derived forms get none, since their ʿayn does not show the vowel.
test_wasl re-reads `bb` from the vowel WRITTEN on the second Arabic letter, not the corpus's
Buckwalter. It also adds the `root:` claim kind (root:Elm) and the faʿila and faʿula WAZN rows.
Lesson 20, the past verb, from al-Miftāḥ pp. 53-56 with Qaṭr p. 4 beside it. It adds `madi()`:
`md` (a, u, o), what an active past verb is built on, decided by its doer's person tag - ḍamma
before the -ū of 3MP, sukūn before a doer's pronoun with a vowel, fatḥa otherwise. A root whose
last letter is wāw or yāʾ (hadā, aʿṭā) and the passive get none. Ibn Ājurrūm's 'always open at
the end' is shown beside the two exceptions, each cited. test_wasl re-reads `md` from the mark
WRITTEN on the verb's last letter, setting aside a woman's -t; a doubled letter after it
(ʿabadtum, kunnā) means the verb's last letter was swallowed and is silent.
Lesson 21, the doer of the past verb and its negation, from al-Ājurrūmiyya p. 11 (the fāʿil
and its twelve joined pronouns), Qaṭr pp. 8 and 13 (mustatir; the verb stays single before a
named doer) and Mughnī pp. 365 and 399 (lam turns the present to the past; mā before a verb
does not govern it). It adds `madi_doer()`: `dp` (1, 2, 3), whose is an active past verb's
doer, from the person tag. test_wasl re-reads `dp` from the WRITTEN letters after the verb:
only a silent last letter takes a doer's -tu, -ta or -nā, and -nā is often written with a
dagger alif. `check_unique_keys()` now fails on a dict key given twice: lesson 20's `damm_c`
had silently replaced the vocative's label.
Lesson 22, the verbal sentence, from al-Ājurrūmiyya p. 11 with Mughnī p. 492 (a sentence is
named by its head; a particle in front does not count) and Qaṭr p. 13 (the doer's verb never
comes after it; the doer may come later). It adds `rafi()`: `rf` (fail, mubtada) on a noun in
rafʿ, by WORD ORDER - the corpus has no treebank. A doer must follow an active 3MS/3FS verb
directly (a verb with -ū already has its doer: 2:6's sawāʾun is not kafarū's); a mubtadaʾ
heads its āya, and a head pronoun must be one of the twelve of rafʿ (iyyāka, 1:5, is naṣb).
Read by hand: all 47 doers on the page right, 2 of 14 mubtada wrong (104:6, 55:48 open with
the khabar of an unwritten mubtadaʾ), so the practice uses hand-read āyāt.
Lessons 1 and 19 pilot the teaching frame (DECISIONS.md 8-9): `why`, `how`, `recap` per lesson,
held by `build_learn.frame_errors()`; the matn now renders under its step's English. All nineteen lessons now have it,
and `frame_errors()` now requires it: no lesson ships without why, how and recap.
Open questions for the owner are in DECISIONS.md, with the settled ones logged at its end. Drafts are
now written by the Codex CLI, not qwen, with `assist.LEXICON` in the prompt. Lesson 3 added the SIGN of iʿrāb, `build_learn.sign()`, put in the page as `sg`: the
lens and the practice say it rather than read the last vowel, because dīni ('my religion')
is rafʿ ending in -i and sa-yaṣlā is rafʿ ending in an alif. test_wasl.py holds it to a
hand-written answer key. Lesson 2 added a practice MODE (`state`: rafʿ, naṣb, khafḍ, jazm) and a second sūra;
each word's state is decided once, by `build_learn.state()`, put in the page as `st`, and
re-derived independently in test_wasl.py. Where the two books disagree - Ibn Ājurrūm calls
the command "always in jazm", Ibn Hishām mabnī on the sukūn - the lesson shows both, each
cited. Adding a lesson:
1. Pick the matn pages and set `book` and `pages`. Copy each phrase out of `corpus/`, never
   from memory; `check()` wants 25+ normalised characters, on those pages.
2. Write the English step under it. Examples are `sura:aya:word[:segment]` with a `shows`
   claim the corpus can bear out; a whole āya may only claim "sentence".
3. A new sūra needs a name in `build_learn.SURA_NAMES` (check() fails until it has one), and
   every root in it needs a `ROOTS` row (check() lists the missing ones); read every pinned
   quotation with `python3 tools/roots.py` - Ibn Fāris's كفا is k-f-y, not k-f-ʾ (كفء).
4. Run `tools/build_learn.py`, then `assist.py translate-learn --lang ms` and `--lang id`;
   review every new line for meaning, then copy into `tools/learn_i18n.py`.
When the roots library outgrows what fits inline, write per-root files from the builder.

**`build.py:main()` is 371 lines** and stays that way by decision. It is eight banner-marked
stages, listed in the module docstring. If you ever split it, prove `index.html` is
byte-identical.

---

## 9. What was proven, and what was not

Say this accurately, in commits and to users alike.

`validate.py` proves the **quote**: the Arabic really is on the page cited. It cannot prove the
**placement** — that the man a parser anchored a chain to is the man the text meant.
Parser-placed claims carry `source_pattern` and their nodes are badged `auto` in the page.
**Never describe an `auto` node as verified without that distinction.**

The summaries prove that every sentence points at text that exists where it says. They do not
prove the English renders the Arabic fairly. That is a human judgement, which is why the page
shows every anchor.
