<!-- SPDX-License-Identifier: GPL-3.0-or-later
     Wasl - a verifiable nasab. Copyright (C) 2026 Hendra Saputra. -->

# PLAN — learning Arabic in Wasl

Status: lessons 1-19 built 2026-12-14 (topics 1-18 of 50; lesson 19 is roots and patterns, the first ṣarf lesson). The curriculum follows IQL's fifty
topics; every one of the 47 still to write has its matn and checked Qurʾān examples on the page.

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
2. ~~Order: al-Ājurrūmiyya, then ṣarf, then Qaṭr al-Nadā.~~ **Superseded the same day: the order
   follows IQL's course (below).** The three books stay as the sources of the rules.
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

## Course outline (revised 2026-12-12)

The owner asked for the curriculum to follow the IQL Foundation's *Fundamentals of Arabic
Grammar and Morphology* (https://iqlfoundation.com/fundamentals-of-arabic-grammar-and-morphology.html).
That page lists fifty topics, in English and Urdu, drawn from *ʿArabī kā Muʿallim* by Mawlawī
ʿAbd al-Sattār Khān; it gives no explanations or examples, and the textbook is not in the
corpus. So IQL gives the ORDER; the details come from the classical books, and the examples
from the Qurʾān - which is what the rule above requires, and what IQL's own course does in
class ("apply the principles of Arabic grammar to Quranic text").

The morphology half of the list needed a ṣarf text: al-Jurjānī's *al-Miftāḥ fī l-Ṣarf* (d. 471,
ed. ʿAlī Tawfīq al-Ḥamad, Muʾassasat al-Risāla 1987) is now pinned (`Miftah` in sources.tsv).
It covers every ṣarf topic on the list: the verb patterns, the derived forms, the participles,
nouns of time, place and instrument, colours and defects, assimilation, and the weak verbs.
The *ṣifa mushabbaha* and the elative come from Qaṭr al-Nadā.

The table is `lessons.CURRICULUM`, generated here from it. `build_learn.check()` holds every
row to the same standard as a lesson: the quotation is on that page of that book, and each
example's claim is borne out by the Quranic Arabic Corpus (new claim kinds: gender, number,
definiteness, the sentence types, annexation, adjective and conjunction agreement, the doer,
passive, moods, the ten forms, participles, a pattern matched against the root, the class of a
weak root). On the page every topic has its own view with the quotation and its words to tap.

The three written lessons sit in topics 1 and 2. "Noun Case", IQL's last topic, is the full
treatment of the cases (the seven nouns in rafʿ, the fifteen in naṣb), not the signs.

One topic name is changed from IQL's: topic 13, IQL's "Interjections", is called "The Vocative"
here. Its Arabic, حروف النداء, is the particles of calling, and the matn it rests on is
al-Ājurrūmiyya's chapter on the munādā; an interjection is something else.

| # | Topic (IQL) | Arabic term | Lesson | The book's words | Qurʾān examples |
|---|---|---|---|---|---|
| 1 | Word | الكلمة | lesson 1 | — | — |
| 2 | Declension | الإعراب | lesson 2, lesson 3 | — | — |
| 3 | Gender | المذكر والمؤنث | lesson 4 | QatrNada p. 21: من التذكير والتأنيث، وواحد من الإفراد وفرعيه | 111:4:1 is feminine; 111:5:3 is masculine |
| 4 | Number | المفرد والمثنى والجمع | lesson 5 | Ajrumiyya p. 9: والذي يعرب بالحروف أربعة أنواع: التثنية، وجمع المذكر السالم | 103:2:2 is singular; 111:1:2 is dual; 109:1:3 is plural |
| 5 | Kind | النكرة والمعرفة | lesson 6 | Ajrumiyya p. 14: والنكرة: كل اسم شائع في جنسه لا يختص به واحد دون آخر | 112:1:4 is indefinite; 112:2:2 is definite |
| 6 | Introduction to Compounds | المركبات | lesson 7 | QatrNada p. 5: والكلام: لفظ مفيد. وأقل ائتلافه من اسمين | 112:2 is a nominal sentence: it opens with a noun in rafʿ, and has no verb |
| 7 | Conjunctival Compound | المركب العطفي | lesson 8 | Ajrumiyya p. 15: فإن عطفت بها على مرفوع رفعت | 55:5:2 is joined by wa- to the word before, in the same state |
| 8 | Adjectival Compound | المركب التوصيفي | lesson 9 | Ajrumiyya p. 14: النعت: تابع للمنعوت في رفعه، ونصبه، وخفضه، وتعريفه، وتنكيره | 1:6:3 is an adjective, following its noun's state |
| 9 | Nominal Sentence | الجملة الاسمية | lesson 10 | Ajrumiyya p. 12: المبتدأ: هو الاسم المرفوع العاري عن العوامل اللفظية | 112:2 is a nominal sentence: it opens with a noun in rafʿ, and has no verb; 1:2:1 is in rafʿ (the nominative) |
| 10 | Detached Nominal Pronouns | الضمائر المنفصلة المرفوعة | lesson 11 | Ajrumiyya p. 13: أنا، ونحن، وأنت، وأنت، وأنتما، وأنتم، وأنتن، وهو، وهي، وهما، وهم، وهن | 109:4:2 is a pronoun standing on its own; 109:3:2 is a pronoun standing on its own |
| 11 | Additive Compound | المركب الإضافي | lesson 12 | Ajrumiyya p. 23: وأما ما يخفض بالإضافة , فنحو قولك: "غلام زيد" | 1:4:2 is the second term of an annexation, in khafḍ |
| 12 | Attached Genitive Pronouns | الضمائر المتصلة المجرورة | lesson 13 | QatrNada p. 8: أو بارز وهو إما متصل ك"تاء" "قمت" وكاف "أكرمك" وهاء "غلامه" | 109:6:2 carries a pronoun joined to it |
| 13 | The Vocative | حروف النداء | lesson 14 | Ajrumiyya p. 21: المنادى خمسة أنواع: المفرد العلم، والنكرة المقصودة | 109:1:2 is called with yā |
| 14 | Genitive Compound | شبه الجملة: الجار والمجرور | lesson 15 | Ajrumiyya p. 23: فأما المخفوض بالحرف فهو: ما يخفض بمن، وإلى، وعن، وعلى | 103:2:4 follows a particle of khafḍ |
| 15 | Demonstrative Compound | المركب الإشاري | lesson 16 | QatrNada p. 8: ثم الإشارة وهي ذا للمذكر، وذي وذه وتي وته وتا للمؤنث | 2:2:1 is a demonstrative |
| 16 | Interrogative Pronouns | أسماء الاستفهام | lesson 17 | QatrNada p. 9: وذا بعد ما أو من الاستفهاميتين | 105:1:3 is a word of asking |
| 17 | Relative Pronouns | الأسماء الموصولة | lesson 18 | QatrNada p. 9: ثم الموصول، وهو الذي والتي، واللذان واللتان | 1:7:2 is a relative noun |
| 18 | Root Words and Patterns | المادة والوزن | lesson 19 | Miftah p. 36: فالثلاثي ثلاثة أبنية: فعل، وفعل، وفعل | 1:4:1 is on the pattern fāʿil; 105:1:4 is on the pattern faʿala |
| 19 | Past Tense, Active Voice | الفعل الماضي المعروف | being written | Miftah p. 53: فالماضي:ما دل على زمان قبل زمان إخبارك | 105:1:4 is a past verb |
| 20 | The Subject with the Past Tense, and Negation | الفاعل مع الماضي والنفي | being written | Ajrumiyya p. 11: الفاعل هو: الاسم المرفوع المذكور قبله فعله | 111:2:1 is a particle of negation; 111:2:4 is in rafʿ (the nominative) |
| 21 | Verbal Sentence | الجملة الفعلية | being written | Ajrumiyya p. 11: وهو على قسمين: ظاهر , ومضمر. فالظاهر نحو قولك: قام زيد | 111:1 is a verbal sentence: it opens with its verb; 105:1:5 is the doer, in rafʿ after its verb |
| 22 | Intransitive and Transitive Verbs | الفعل اللازم والمتعدي | being written | Miftah p. 56: ما جاوز الفاعل، كنصرته، وضربته، ويسمى واقعا ومجاوزا | 1:6:2 is in naṣb (the accusative) |
| 23 | Phrases in the Verbal Sentence | المركبات في الجملة الفعلية | being written | Ajrumiyya p. 17: وهو الاسم المنصوب الذي يقع به الفعل, نحو: ضربت زيدا | 105:2:5 follows a particle of khafḍ |
| 24 | Past Tense, Passive Voice | الفعل الماضي المجهول | being written | Ajrumiyya p. 12: فإن كان الفعل ماضيا: ضم أوله وكسر ما قبل آخره | 2:183:4 is a passive verb |
| 25 | Ditransitive Verbs | الأفعال المتعدية إلى مفعولين | being written | Ajrumiyya p. 14: وأما ظننت وأخواتها فإنها تنصب المبتدأ والخبر على أنهما مفعولان لها | 2:31:2 is in naṣb (the accusative); 2:31:3 is in naṣb (the accusative) |
| 26 | Imperfect Tense, Active Voice | الفعل المضارع | being written | Miftah p. 53: والمضارع: ما دل على زماني الحال والاستقبال | 1:5:2 is a present verb |
| 27 | Future, Negative and Passive of the Imperfect | المستقبل والنفي والمجهول في المضارع | being written | Ajrumiyya p. 12: وان كان مضارعا: ضم أوله وفتح ما قبل آخره | 111:3:1 is made future by sa-; 112:3:4 is a passive verb |
| 28 | Groups of Triliteral Verbs | أبواب الثلاثي المجرد | being written | Miftah p. 36: متعديا ولازما، كضرب يضرب، وجلس يجلس | 105:1:4 is on the pattern faʿala |
| 29 | Types of Past Tense | أقسام الماضي | being written | Ajrumiyya p. 13: فأما كان وأخواتها , فإنها ترفع الاسم, وتنصب الخبر | 23:1:2 is a past verb |
| 30 | Moods of the Imperfect | إعراب المضارع | being written | Ajrumiyya p. 10: وهو مرفوع أبدا، حتى يدخل عليه ناصب أو جازم | 7:143:14 is a present verb in naṣb; 112:3:2 is a verb in jazm |
| 31 | Imperative and Negative Imperative | الأمر والنهي | being written | Miftah p. 54: والأمر: ما دل على الزمان الآني | 112:1:1 is a command; 31:13:9 is a prohibition: a verb put in jazm by lā |
| 32 | Triliteral Derived Verb Forms | أبواب الثلاثي المزيد فيه | being written | Miftah p. 44: والمنشعبة: هي ما زادت على ثلاثة أحرف أصول | 103:3:3 is a Form IV verb; 1:5:4 is a Form X verb |
| 33 | Derived Nouns | الأسماء المشتقة | being written | Miftah p. 62: الاشتقاق: نزع لفظ من آخر بشرط تناسبهما معنى وتركيبا | 105:2:5 is a verbal noun |
| 34 | Active Participle | اسم الفاعل | being written | QatrNada p. 20: واسم الفاعل كضارب ومكرم. فإن كان بأل عمل | 109:4:3 is an active participle; 1:4:1 is on the pattern fāʿil |
| 35 | Passive Participle | اسم المفعول | being written | Miftah p. 59: واسم المفعول: ما دل على من وقع عليه الفعل | 1:7:6 is a passive participle; 1:7:6 is on the pattern mafʿūl |
| 36 | Adjectival Nouns | الصفة المشبهة | being written | QatrNada p. 21: والصفة المشبهة: باسم الفاعل المتعدي لواحد | 1:1:4 is on the pattern faʿīl |
| 37 | Nouns of Colours and Defects | أسماء الألوان والعيوب | being written | Miftah p. 51: وافعل وافعال للألوان والعيوب | 2:187:40 is on the pattern afʿal |
| 38 | Hyperbolic Participle | صيغ المبالغة | being written | Miftah p. 58: والمبالغة منه: ضروب، وفرار، ومحرب، ومطعان | 71:10:6 is on the pattern faʿʿāl |
| 39 | Nouns of Time and Place | اسم الزمان والمكان | being written | Miftah p. 59: واسم زمان الحدث ومكانه: يبنى على | 17:1:7 is on the pattern mafʿil |
| 40 | Nouns of Instrument | اسم الآلة | being written | Miftah p. 61: اسم الآلة على "مفعل " بكسر الميم، كمحلب | 24:35:9 is on the pattern mifʿāl |
| 41 | Comparative and Superlative | اسم التفضيل | being written | QatrNada p. 21: واسم التفضيل: وهو الصفة الدالة على المشاركة والزيادة كأكرم | 96:3:3 is on the pattern afʿal |
| 42 | Unsound Verbs | الأفعال غير الصحيحة | being written | Miftah p. 36: والمضاعف، والمهموز، والمثال، والأجوف، والناقص، واللفيف | 1:5:4 has a root whose middle letter is weak; 1:6:1:1 has a root whose last letter is weak |
| 43 | Hamzated Verbs | المهموز | being written | Miftah p. 40: المهموز: ما حلت بفائه أو عينه أو لامه همزة | 96:1:1 has a hamza in its root |
| 44 | Doubled Verbs | المضاعف | being written | Miftah p. 39: المضاعف من الثلاثي: ما كان عينه ولامه من جنس واحد مدغم | 111:1:1 has a doubled root |
| 45 | Rules of Assimilation | الإدغام وفكه | being written | Miftah p. 70: الجحد: لم يسر، فيجوز فيه الفتح والضم والكسر، وفك الإدغام | 111:1:5 has a doubled root |
| 46 | Assimilated Verbs | المثال | being written | Miftah p. 40: المثال: هو ما حلت بفائه واو أو ياء | 112:3:2 has a root whose first letter is weak |
| 47 | Hollow Verbs | الأجوف | being written | Miftah p. 41: الأجوف: هو ما كان عينه حرف علة، كقال وباع | 112:1:1 has a root whose middle letter is weak |
| 48 | Defective Verbs | الناقص | being written | Miftah p. 42: الناقص: هو ما كان لامه حرف علة، واوا كان أو ياء | 1:6:1:1 has a root whose last letter is weak |
| 49 | Doubly Weak Verbs | اللفيف | being written | Miftah p. 42: المقرون منه: ما اعتل عينه ولامه، ك: قوي | 103:3:6 has a root with two weak letters |
| 50 | Noun Case | إعراب الأسماء | being written | Ajrumiyya p. 11: المرفوعات سبعة، وهي: الفاعل، والمفعول الذي لم يسم فاعله | 1:2:1 is in rafʿ (the nominative); 1:6:2 is in naṣb (the accusative); 1:2:3 is in khafḍ (the genitive) |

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
