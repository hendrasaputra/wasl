<!-- SPDX-License-Identifier: GPL-3.0-or-later -->
# Decisions waiting for you

Things found while writing lessons that are yours to decide. Each item says what was found,
what the site does now (the default it will keep until you choose), and the options. Mark one
and I'll act on it; delete an item once it is settled.

---

## 1. The practice explanations are English in Malay and Indonesian

**Found:** after each practice answer the page explains it ("Its ending is kasra: khafḍ. The
second term of an iḍāfa is always in khafḍ."). Those reasons are built in the page's script
from English templates, so a Malay or Indonesian learner reads everything else in their
language and this one line in English.

**Now:** English in every language.

**Options:**
- **A. Translate the templates** (about 70 short strings) through the same draft, check and
  review path as the lessons. One session; every later mode adds a few strings. *(recommended)*
- B. Leave them in English.

## 2. Switching language mid-practice keeps the old language

**Found:** start a practice, switch EN to MS, and the question and choices stay English until
you leave the lesson and come back.

**Now:** the practice keeps the language it started in, so a half-done practice is never lost.

**Options:**
- **A. Redraw the practice in the new language, keeping the place and score.** *(recommended)*
- B. Restart the practice in the new language.
- C. Leave it.

## 3. Topic 13 is called "Interjections" but teaches the vocative

**Found:** the curriculum keeps IQL's English topic names. Topic 13's Arabic is حروف النداء,
the particles of calling (yā, ayyuhā) - the vocative, not interjections. The matn it rests on is
al-Ājurrūmiyya's chapter on the munādā.

**Now:** the topic list says "Interjections"; lesson 14 will be titled for what it teaches,
"Calling: the vocative".

**Options:**
- **A. Rename the topic "The Vocative" and say in PLAN-arabic.md that IQL's name was changed.**
  *(recommended)*
- B. Keep IQL's name for the topic, the lesson title stays accurate.

## 4. The three kinds of iḍāfa are taught but not practised

**Found:** lesson 12 teaches that an iḍāfa stands for li- ("belonging to"), min ("made of") or,
in Ibn Hishām, fī ("in"). Which one a given iḍāfa is depends on meaning; the Quranic corpus
does not tag it, so no script can check an answer.

**Now:** the practice asks the state of both terms, which the corpus does decide.

**Options:**
- **A. Leave it unpractised.** Every answer the site checks stays machine-checked. *(recommended)*
- B. Hand-tag a small answer key (say 15 iḍāfas), shown as "our reading", like the summaries'
  editorial lines.
