<!-- SPDX-License-Identifier: GPL-3.0-or-later -->
# Decisions waiting for you

Things found while writing lessons that are yours to decide. Each item says what was found,
what the site does now (the default it will keep until you choose), and the options. Mark one
and I'll act on it; delete an item once it is settled.

Nothing is waiting.

---

## Settled

All seven of the first batch were settled on 2026-12-13, each as recommended.

1. **Practice explanations in Malay and Indonesian: translated.** Every reason is an `R("...")`
   string in the page's script; the builder collects them, so the 111 lines went through the
   same draft, check and review as the lessons. A lost `{slot}` fails check_i18n.
2. **Switching language mid-practice: redrawn in the new language,** keeping place and score.
3. **Topic 13 is "The Vocative",** not IQL's "Interjections"; PLAN-arabic.md records the change.
4. **The three kinds of iḍāfa stay unpractised.** Every answer the site checks stays
   machine-checked.
5. **Yā ayyuhā stays out of lesson 14** until a lesson reaches a matn that treats it.
6. **Called nouns are decided by shape, not by the corpus's case.** Reporting the corpus's
   inconsistent tags (yā qawmi rafʿ 40 times, naṣb 30; ayyi in 80:18 rafʿ) upstream is open to
   you if you wish; their contact details are in the corpus notice.
7. **Kayfa, matā, ayna and ayyāna are nouns, cited from Mughnī al-Labīb** (added to
   sources.tsv): kayfa p. 270, matā p. 440, ayna and ayyāna p. 607. Lesson 17 teaches them in a
   new step and practises them. **Annā stays out:** Mughnī names it only in Ibn ʿAṭiyya's view
   that it is a ẓarf, and inferring Ibn Hishām's own view from his answer would be ours, not his.

### 2026-12-15: the teaching frame

8. **Lessons get a teaching frame, piloted on lessons 1 and 19.** A copy review found the steps
   read as a tour of the books: a third opened with an author's name, none said why the lesson
   matters, and only lesson 7 gave the procedure its practice asks for. Each lesson now may carry
   `why`, `how` and `recap`, shown as our note; `check_lessons` holds them to the steps (all three
   or none, no untaught term, no digit). The English of a step now comes before its matn, which
   follows as the evidence. Lessons 2-6 followed on 2026-12-15, then 7-18 one lesson per commit; the frame is now required
   of every lesson by `check_lessons`.
9. **A `why` line may draw on what the reader already knows outside the corpus,** marked as ours:
   lesson 19 opens with ilmu, alim, ulama and maklumat for the root ʿ-l-m. Only `why`, never a
   step: a step still rests on its matn.
