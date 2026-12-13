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

## 5. Yā ayyuhā is left out of the vocative

**Found:** yā ayyuhā l-nāsu / yā ayyuhā lladhīna āmanū is the commonest call in the Qurʾān (173
times), but neither al-Ājurrūmiyya nor Qaṭr al-Nadā treats ayyuhā on the pages lesson 14
rests on. The corpus also calls ayyu rafʿ where the grammarians call it built on ḍamma.

**Now:** lesson 14 says so in a note and its practice leaves ayyuhā out.

**Options:**
- **A. Keep it out until a lesson reaches a matn that treats it** (Qaṭr's fuller chapters, or a
  commentary added to sources.tsv). *(recommended)*
- B. Teach it now as our note, unanchored, and practise it.

## 6. The corpus's case for called nouns is not used

**Found:** the Quranic Arabic Corpus tags yā qawmi as rafʿ 40 times and naṣb 30 times, and yā
Mūsā both ways. (Lesson 17 found another: it tags ayyi in min ayyi shayʾin, 80:18, as rafʿ, though
the kasra after min is plain; the site gives words of asking no state at all.) Lesson 14 therefore decides built-on-ḍamma or naṣb from al-Ājurrūmiyya's five
kinds and the written shape of the word, and test_wasl re-checks every answer from the shape.

**Now:** the shape decides; the corpus's case is ignored for these words only.

**Options:**
- **A. Keep it so.** *(recommended)*
- B. Report the inconsistency upstream to the corpus's maintainers (their contact details are
  in the corpus notice). You'd send that yourself.

## 7. Kayfa, ayna, matā, annā, ayyāna: noun or particle?

**Found:** the corpus tags every word of asking INTG, a particle. Qaṭr al-Nadā says otherwise for
some: man and kam are mabnī nouns (p. 4), mā is man's partner in asking (p. 9), and his example of
a particle is hal (p. 5). So lesson 17 now counts man, mā, mādhā, kam and ayy as nouns, site-wide
(the word lens says "noun" for them too). For kayfa ("how"), ayna ("where"), matā and ayyāna
("when") and annā ("how, whence"), neither book in the corpus says which they are.

**Now:** those five keep the corpus's "particle" in the lens, and lesson 17's practice leaves them
out with a note.

**Options:**
- **A. Add a source that classes them** (Ibn Hishām's own Sharḥ Qaṭr al-Nadā, or Sharḥ Shudhūr
  al-Dhahab, from OpenITI) to sources.tsv, then reclassify with a citation. *(recommended)*
- B. Reclassify them now as nouns, as the grammar books generally do, with the reason as our note.
- C. Leave them.
