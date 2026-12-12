<!-- SPDX-License-Identifier: GPL-3.0-or-later
     Wasl - a verifiable nasab. Copyright (C) 2026 Hendra Saputra. -->

# PLAN — learning Arabic in Wasl

Status: lessons 1-3 built 2026-12-12 (al-Kalām, al-Iʿrāb, the signs of iʿrāb), over al-Fātiḥa,
al-ʿAṣr, al-Kāfirūn, al-Masad and al-Ikhlāṣ: reader with the word lens, practice by kind and by
state, 43 terms, 49 roots, English with reviewed Malay and Indonesian. Next: the verb.

A fifth decision, taken while building: **a Terms part** for the vocabulary of a nahw and
ṣarf class (kalām, iʿrāb, marfūʿ, ism al-fāʿil...), each with its Arabic, English, a plain
definition, and the book's own words where the book names or defines it. Lessons link each
term where it first appears; the word lens labels word parts with the same terms.

## The learner and the goal

An English native speaker who already knows the letters, aiming to read the Qurʾān and
classical books such as al-Shāfiʿī's *Risāla*. So: no alphabet unit, English as the language
of explanation, and every lesson pointed at real text the learner will meet.

## Decisions (from the owner, 2026-12-12)

1. **Same site and repo**, as its own section (`learn.html`) linked from the front page.
2. **Order: al-Ājurrūmiyya, then ṣarf, then Qaṭr al-Nadā.**
3. **Qurʾān vowels and word analysis from the Quranic Arabic Corpus**, which the owner
   downloaded into `corpus/` (it needs an email to download, so it cannot be fetched by
   script).
4. **First slice:** the lesson "al-Kalima" plus al-Fātiḥa word by word and its roots.

The section has three parts: **lessons**, a **roots library**, and **sources** (the kitab and
the Qurʾān).

## The rule that makes it Wasl

Every grammar point and every example traces to a page of a pinned text or to a sūra:āya, and
a script re-reads it before publishing. No invented example sentences.

## What is available (checked 2026-12-12 against OpenITI's catalogue and files)

| Role | Text | OpenITI version |
|---|---|---|
| Nahw, first | al-Ājurrūmiyya (Ibn Ājurrūm, d. 723) | `0723IbnAjrum.Ajrumiyya.Shamela0011371-ara1`, 20 pp. |
| Nahw, second | Qaṭr al-Nadā, matn and the author's sharḥ (Ibn Hishām, d. 761) | `...MatnQatrNada.Shamela0011376-ara1`, `...SharhQatrNada.Shamela0006970-ara1` |
| Ṣarf | al-Miftāḥ fī l-Ṣarf (al-Jurjānī, d. 471); Lāmiyyat al-Afʿāl (Ibn Mālik) | `...MiftahFiSarf.Shamela0011562-ara1`, `...NazmLamiyyatAfcal.ShamAY0037033-ara1` |
| Later | Alfiyya, Sharḥ Ibn ʿAqīl, Mughnī al-Labīb, al-Shāfiya | all present |
| Qurʾān words | al-Mufradāt (al-Rāghib, d. 502) | `...Mufradat.Shamela0023636-ara1` |
| Root senses | Maqāyīs al-Lugha (Ibn Fāris, d. 395) | `...MucjamMaqayis.Shamela0021710-ara1` |
| Dictionary | Lisān al-ʿArab (Ibn Manẓūr, d. 711), 30 MB | `...LisanCarab.Shamela0001687-ara1.mARkdown` |
| Reading goal | al-Risāla (al-Shāfiʿī), Shākir's edition | `0204Shafici.Risala.Shamela0008180-ara1` |
| Qurʾān | Quranic Arabic Corpus 0.4 (Dukes), Tanzil Uthmani 1.0.2 inside | `corpus/quranic-corpus-morphology-0.4.txt` |

Every OpenITI text above carries `PageV##P###` milestones, so the existing citation code
applies unchanged.

## Three constraints that shape the design

1. **Lisān al-ʿArab is a dictionary, not a course.** It is arranged by root and assumes you
   can find one. It sits behind the lessons, in the roots library; the course follows the
   teaching texts.
2. **OpenITI has no vowel marks.** Every candidate measured zero ḥarakāt, including its
   three Qurʾān versions. OpenITI proves consonants; it cannot be what a learner reads.
   - Qurʾān: the vowelled Uthmani text comes from the Quranic Arabic Corpus file, per word.
   - Grammar-book examples (zaydun, ḍarabtu): vowelled by us. The check proves the
     consonants are the book's; it cannot prove our vowels. Same limit, stated the same way,
     as the summaries' English.
   - Where a grammar book quotes the Qurʾān, its vowels can be taken from the corpus.
3. **No English source can be machine-checked.** The English explanations are ours, each
   tied to the Arabic phrase it rests on (the `anchored` format of `tools/summaries.py`).
   Wright's *Grammar* and Lane's *Lexicon* are public domain and belong in a reading list,
   not in citations — the Guillaume lesson in CLAUDE.md applies. No machine-readable Lane
   could be confirmed.

## Licensing notes

- **Quranic Arabic Corpus 0.4:** GNU GPL; "copy and distribute verbatim copies of this file,
  but CHANGING IT IS NOT ALLOWED"; source must be named with a link to corpus.quran.com; the
  copyright block must be reproduced in works containing a substantial portion.
- **Tanzil Uthmani 1.0.2** (inside it): CC BY-ND 3.0, verbatim only, credit Tanzil with a link.
- Converting Buckwalter to Arabic script is a lossless re-encoding of the same text, done for
  display; the words, letters and marks are not altered. The page must carry both notices.
- The corpus file cannot be fetched in CI (email gate). How CI gets it is an open decision.

## Course outline

1. **Words and case (al-Ājurrūmiyya):** the three kinds of word; iʿrāb and its signs; the
   verb; the nominative, accusative and genitive. About 12 lessons.
2. **Roots and patterns (al-Miftāḥ, Lāmiyyat al-Afʿāl):** root and pattern; forms I–X;
   participles and verbal nouns; weak roots. About 10 lessons.
3. **Deeper (Qaṭr al-Nadā and its sharḥ):** the same ground with the author's evidence.
4. **Reading:** al-Fātiḥa and Juzʾ ʿAmma word by word, then the opening of the Risāla.
5. **Vocabulary throughout:** Qurʾān roots by frequency, each with Ibn Fāris's core sense,
   al-Rāghib's Qurʾānic sense and the Lisān entry, cited.

The genealogy texts already on the site are reading practice too: "ʿAlī b. Abī Ṭālib" is an
iḍāfa chain with the genitive visible in *Abī*.

## First slice

Lesson "al-Kalima" (opening of al-Ājurrūmiyya, with Qaṭr al-Nadā's opening beside it), al-Fātiḥa
word by word from the corpus, and its roots (about 15) with their dictionary entries. It
exercises every new piece: the matn anchor, the sūra:āya check, the vowel layer, the
dictionaries, and the page.

## Risks

- Writing time: ~30 lessons of anchored English is several times the 44 summaries.
- The English and our vowels need a qualified human reviewer; the checks prove citations, not
  teaching.
- Scope: Wasl becomes genealogy plus a course. Kept in one repo because the checking code and
  the corpus are shared.
