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
