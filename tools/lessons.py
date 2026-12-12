# SPDX-License-Identifier: GPL-3.0-or-later
# Wasl - a verifiable nasab. Copyright (C) 2026 Hendra Saputra.
"""The learning section's content: lessons and the terms of nahw and sarf.

This is composed prose, like tools/summaries.py, and held to the same discipline:

  * Every step of a lesson rests on a phrase of the matn (`matn`), which validate.py re-reads
    on the page the lesson names. A step with matn None is EDITORIAL and is shown as such.
  * Every example is a real word of the Qurʾān, given as sura:aya:word or
    sura:aya:word:segment, and its `shows` claim - what the example is evidence of - is
    checked against the Quranic Arabic Corpus's own analysis of that word. The note beside
    it is ours; the fact it points at is the corpus's. A whole āya (sura:aya) may only claim
    "sentence". An example may carry a fourth element, (work, phrase): a matn passage its
    note relies on, re-read like any step's matn.
  * A term's `book` is where the book NAMES or DEFINES the term. Our definition beside it is
    ours either way; the page shows the book's words so the learner can see which.
  * No Arabic here is typed from memory except the vowelled TERMS, which are ours and
    labelled as ours: the matn in this edition is unvowelled (OpenITI strips every vowel), so
    vowels on a term are a reading aid, not a quotation.

English is the language of explanation for now (decision of 2026-12-12); the interface
around the lessons switches language as the rest of the site does.

Markup inside English text:
  [[key]]         link to a term, shown as its transliteration
  [[key|words]]   link to a term, shown as `words`
  {written} {kalimat} {tanwin}   counts the builder fills in from the corpus, so a number in a
                                 sentence can never drift from the data it describes
"""
import collections


# ------------------------------------------------------------------------------------ shows
# What an example can be evidence of. Each is a test on the corpus's segments for that word,
# run by build_learn.check(); a lesson cannot claim a word shows al- unless the corpus says so.
SHOWS = {
    "al":     "takes the article al-",
    "gen":    "is in khafḍ (the genitive)",
    "after_p": "follows a particle of khafḍ",
    "pron":   "is a pronoun",
    "verb":   "is a verb",
    "harf":   "is a particle",
    "imperative": "is a command",
    "two":    "is two kalimāt in one written word",
    "sentence": "is complete speech",
    "nom":    "is in rafʿ (the nominative)",
    "acc":    "is in naṣb (the accusative)",
    "ind":    "is a present verb in rafʿ",
    "jus":    "is a verb in jazm",
    "mabni":  "is mabnī: a pronoun, relative or demonstrative, whose ending never changes",
    # the sign that shows the state (lesson 3), as build_learn.sign() reads it from the corpus
    "sign_damma": "shows its state by ḍamma",
    "sign_fatha": "shows its state by fatḥa",
    "sign_kasra": "shows its state by kasra",
    "sign_sukun": "shows its state by sukūn",
    "sign_waw":   "shows its state by a wāw",
    "sign_alif":  "shows its state by an alif",
    "sign_ya":    "shows its state by a yāʾ",
    "sign_nun":   "shows its state by a nūn",
    "sign_hadhf": "shows its state by a dropped letter",
    "sign_assumed": "has a state whose sign cannot be heard",
}

# -------------------------------------------------------------------------------- lessons
LESSONS = [
    {
        "n": 1,
        "slug": "kalam",
        "title_ar": "أَنْوَاعُ الكَلَامِ",
        "title_en": "Speech and its three kinds",
        "book": "Ajrumiyya",
        "pages": (1, 5, 5),
        "goal": "Tell a noun, a verb and a particle apart in a verse of the Qurʾān.",
        "steps": [
            {
                "title": "What speech is",
                "matn": ("Ajrumiyya", "الكلام: هو اللفظ المركب المفيد بالوضع"),
                "en": "Ibn Ājurrūm opens with [[kalam]], speech, and gives it four conditions. "
                      "It is an [[lafz|utterance]], made of sounds with letters. It is "
                      "[[murakkab|composed]] of more than one word. It is [[mufid]]: it leaves "
                      "the listener with a complete sense. And it is so [[wad|by convention]], "
                      "the way the language was set.",
                "examples": [("1:2", "sentence",
                              "Four written words and a complete sense: praise belongs to God, "
                              "Lord of the worlds.")],
            },
            {
                "title": "A word is not yet speech",
                "matn": ("QatrNada", "الكلمة: قول مفرد. وهي اسم وفعل وحرف"),
                "en": "Ibn Hishām defines the single [[kalima]] as “a single utterance”. Speech "
                      "is built from words, and one word on its own is usually not yet speech: "
                      "it does not leave you with a complete sense, unless the rest is "
                      "understood.",
                "examples": [("1:2:1", "al", "Al-ḥamdu, “the praise”, on its own: a word, "
                                              "not yet a sentence.")],
            },
            {
                "title": "Three kinds, and no fourth",
                "matn": ("Ajrumiyya", "وأقسامه ثلاثة: اسم، وفعل، وحرف جاء لمعنى"),
                "en": "Every word is one of three kinds: an [[ism]], a [[fil]], or a [[harf]] "
                      "“that comes for a meaning”. There is no fourth kind, so every word you "
                      "meet in the Qurʾān or in al-Shāfiʿī's Risāla is one of these three.",
                "examples": [],
            },
            {
                "title": "How to recognise a noun",
                "matn": ("Ajrumiyya", "فالاسم يعرف: بالخفض، والتنوين، ودخول الألف واللام، وحروف الخفض"),
                "en": "A noun is known by its signs, and one sign is enough: the [[khafd]] "
                      "ending; [[tanwin]]; the article [[al|al-]]; and coming after one of the "
                      "[[huruf_khafd]] or the [[huruf_qasam]].",
                "examples": [
                    ("1:2:1", "al", "Al-ḥamdu takes the article al-, so it is a noun."),
                    ("1:1:1:2", "after_p", "Ism comes after the particle bi-, so it is a noun."),
                    ("1:2:3", "gen", "Rabbi ends in khafḍ, the -i of the genitive, so it is a "
                                     "noun."),
                ],
                "note": "Al-Fātiḥa has {tanwin} words with tanwīn, so that sign waits for a "
                        "later sūra. The count is taken from the corpus, not assumed.",
            },
            {
                "title": "The particles of khafḍ",
                "matn": ("Ajrumiyya", "وهي: من، وإلى، وعن، وعلى، وفي, ورب، والباء، والكاف، واللام"),
                "en": "Ibn Ājurrūm names them: min, ilā, ʿan, ʿalā, fī, rubba, bi-, ka- and li-. "
                      "Three of them, bi-, ka- and li-, are a single letter written onto the "
                      "front of the next word.",
                "examples": [
                    ("1:2:2:1", "harf", "Li-, “for”, written onto Allāh: li-llāhi."),
                    ("1:7:4:1", "harf", "ʿAlā, “upon”, here with the pronoun -him attached."),
                ],
            },
            {
                "title": "The particles of oath",
                "matn": ("Ajrumiyya", "وحروف القسم وهي: الواو، والباء، والتاء"),
                "en": "The particles of oath are wa-, bi- and ta-, as in wa-llāhi, “by God”; "
                      "ta- comes only before Allāh, as in ta-llāhi. A noun after any of them is "
                      "a noun for that reason alone.",
                "examples": [],
            },
            {
                "title": "How to recognise a verb",
                "matn": ("Ajrumiyya", "والفعل يعرف بقد، والسين، وسوف، وتاء التأنيث الساكنة"),
                "en": "The verb has four signs of its own: [[qad]]; the [[sin|sa-]] and "
                      "[[sawfa]] of the future; and the [[ta_tanith]]. A sign shows that a word "
                      "is a verb, but its absence shows nothing: none of al-Fātiḥa's verbs "
                      "carries one. The test is whether the word would take one: you can say "
                      "sa-naʿbudu, “we will worship”, or qad anʿama, “He has blessed”. The "
                      "command is the exception to this test, as the third example shows.",
                "examples": [
                    ("1:5:2", "verb", "Naʿbudu, “we worship”: it would take sa- or qad."),
                    ("1:7:3:2", "pron",
                     "A trap: the tāʾ of anʿamta is not the verb's sign. It carries a vowel and "
                     "is the subject, “you”: a pronoun, and a word of its own. The sign is a tāʾ "
                     "with no vowel, as in qālat, “she said”. Ibn Hishām counts a tāʾ like this "
                     "one among the signs of the NOUN: a noun is known by something being said "
                     "about it, like the tāʾ of ḍarabtu, “I struck”.",
                     ("QatrNada", "فأما الاسم فيعرف بأل ك\"الرجل\" وبالتنوين ك\"رجل\" وبالحديث عنه كتاء")),
                    ("1:6:1:1", "imperative",
                     "Ihdi, “guide”, is a command, and a command takes none of the four. Ibn "
                     "Ājurrūm's list does not cover the imperative; you will meet its sign "
                     "later."),
                ],
            },
            {
                "title": "The particle",
                "matn": ("Ajrumiyya", "والحرف ما لا يصلح معه دليل الاسم ولا دليل الفعل"),
                "en": "A [[harf]] is whatever takes neither the noun's signs nor the verb's. "
                      "Many are short and hang on the front of other words.",
                "examples": [
                    ("1:5:3:1", "harf", "Wa-, “and”, written onto iyyāka."),
                    ("1:1:1:1", "harf", "Bi-, “with”, written onto ismi."),
                ],
            },
            {
                "title": "Count with the grammarians, not the spaces",
                "matn": None,
                "en": "One written word can hold several words in the grammarians' sense. "
                      "Bismi is two: the particle bi- and the noun ism. Ihdinā is the verb ihdi "
                      "and the pronoun -nā, “us”. Pronouns count as nouns. Al-Fātiḥa is "
                      "{written} words as written and {kalimat} words as the grammarians count "
                      "them. Sort them all in the practice below.",
                "examples": [
                    ("1:1:1", "two", "Bi- + ism."),
                    ("1:6:1", "two", "Ihdi + -nā."),
                    ("1:5:1", "pron", "Iyyāka, “You”: a pronoun, and so a noun. Placed before its "
                                     "verb, it gives the sense “You alone”."),
                ],
            },
        ],
        "practice": {"suras": [1], "mode": "kind",
                     "ask": "Is each highlighted word a noun, a verb or a particle?"},
    },
    {
        "n": 2,
        "slug": "irab",
        "title_ar": "بَابُ الإِعْرَابِ",
        "title_en": "Iʿrāb: why endings change",
        "book": "Ajrumiyya",
        "pages": (1, 6, 6),
        "goal": "Say which of the four states a word of the Qurʾān is in, and whether its ending "
                "can change at all.",
        "steps": [
            {
                "title": "What iʿrāb is",
                "matn": ("Ajrumiyya", "الإعراب هو تغيير أواخر الكلم، لاختلاف العوامل الداخلة عليها لفظا أو تقديرا"),
                "en": "Ibn Ājurrūm defines [[irab]] as the change at the ends of words, caused by "
                      "the different [[amil|governors]] that come onto them, “audibly or by "
                      "assumption”. So a word's last vowel is not part of its spelling, learned "
                      "once: it answers to what governs the word. By assumption means the change "
                      "is there even where it cannot be heard, as on a word ending in a long -ā.",
                "examples": [
                    ("1:2:2:2", "gen", "After li-, “for”: Allāhi, ending in -i."),
                    ("112:1:3", "nom", "In al-Ikhlāṣ the same word is Allāhu, ending in -u. "
                                       "Nothing in it has changed but the last vowel."),
                ],
            },
            {
                "title": "Four states",
                "matn": ("Ajrumiyya", "وأقسامه أربعة: رفع، ونصب، وخفض، وجزم"),
                "en": "An ending is in one of four states: [[raf]], [[nasb]], [[khafd]] or "
                      "[[jazm]]. Their usual signs are -u, -a, -i, and no vowel at all. The next "
                      "lesson gives the other signs, which are letters rather than vowels.",
                "examples": [
                    ("1:2:1", "nom", "Al-ḥamdu: -u, so rafʿ."),
                    ("1:6:2", "acc", "Al-ṣirāṭa: -a, so naṣb."),
                    ("1:2:3", "gen", "Rabbi: -i, so khafḍ."),
                    ("112:3:2", "jus", "Yalid: no vowel on its last letter, so jazm."),
                    ("112:4:4", "acc", "Kufuwan: tanwīn doubles the vowel and the state reads "
                                       "the same, -an for naṣb. Al-Fātiḥa has no tanwīn; "
                                       "al-Ikhlāṣ has it twice."),
                ],
            },
            {
                "title": "Nouns and verbs share three",
                "matn": ("Ajrumiyya", "فللأسماء من ذلك الرفع، والنصب، والخفض، ولا جزم فيها"),
                "en": "Nouns take rafʿ, naṣb and khafḍ, and never jazm. Verbs take rafʿ, naṣb "
                      "and jazm, and never khafḍ. That is why khafḍ was a sign of the noun in "
                      "lesson 1: a verb cannot have it.",
                "examples": [
                    ("1:5:2", "ind",
                     "Naʿbudu, “we worship”: a present verb in rafʿ, ending in -u. Ibn Ājurrūm "
                     "says the present verb stays in rafʿ until a particle of naṣb or of jazm "
                     "comes before it.",
                     ("Ajrumiyya", "وهو مرفوع أبدا، حتى يدخل عليه ناصب أو جازم")),
                    ("112:3:4", "jus",
                     "Wa-lam yūlad, “nor was He born”: lam is first in Ibn Ājurrūm's list of "
                     "the particles of jazm, and the verb after it ends with no vowel.",
                     ("Ajrumiyya", "والجوازم ثمانية عشر، وهي: لم، لما، ألم، ألما")),
                ],
            },
            {
                "title": "Words whose ending never changes",
                "matn": ("QatrNada", "معرب وهو ما يتغير أواخره بسبب العوامل الداخلة عليه"),
                "en": "Ibn Hishām divides words in two. A [[murab]] word's ending changes with "
                      "what governs it. A [[mabni]] word keeps one ending wherever it stands, "
                      "like hāʾulāʾi, “these”, always with -i. Pronouns and relative nouns are "
                      "mabnī, and among verbs only the present verb has iʿrāb.",
                "examples": [
                    ("112:1:2", "mabni", "Huwa, “He”: a pronoun. Its -a is not naṣb; it is "
                                         "the word's fixed ending."),
                    ("1:7:2", "mabni", "Alladhīna, “those who”: a relative noun, mabnī."),
                    ("1:6:1:1", "imperative",
                     "Ihdi, “guide”: a command. Here the two books differ, and you should know "
                     "both. Ibn Ājurrūm says the past verb always ends in -a and the command is "
                     "always in jazm.",
                     ("Ajrumiyya", "فالماضي: مفتوح الآخر أبدا. والأمر: مجزوم أبدا")),
                    ("112:1:1", "imperative",
                     "Qul, “say”: Ibn Hishām calls the command mabnī, built on its final "
                     "silence, rather than in jazm. They agree on what you see, an ending that "
                     "does not move, and differ on what to call it.",
                     ("QatrNada", "وأمر: ويعرف بدلالته على الطلب مع قبوله ياء المخاطبة. وبناؤه على السكون")),
                ],
            },
        ],
        "practice": {"suras": [1, 112], "mode": "state",
                     "ask": "Which state is each highlighted word in? Words whose ending cannot "
                            "change are left out."},
    },
    {
        "n": 3,
        "slug": "alamat",
        "title_ar": "عَلَامَاتُ الإِعْرَابِ",
        "title_en": "The signs of iʿrāb",
        "book": "Ajrumiyya",
        "pages": (1, 6, 8),
        "goal": "Read a word's state from its sign, including the signs that are letters, and "
                "the signs that cannot be heard.",
        "steps": [
            {
                "title": "Rafʿ: ḍamma, and three letters",
                "matn": ("Ajrumiyya", "للرفع أربع علامات: الضمة، والواو، والألف، والنون"),
                "en": "Rafʿ has four signs: ḍamma, wāw, alif and nūn. Ḍamma is the usual one: on "
                      "a single noun, a [[jam_taksir|broken plural]], a [[jam_muannath|sound "
                      "feminine plural]], and a present verb with nothing joined to its end. The "
                      "three letters take its place in words built another way.",
                "examples": [
                    ("109:2:2", "sign_damma",
                     "Aʿbudu, “I worship”: a present verb with nothing joined to its end, so "
                     "ḍamma.",
                     ("Ajrumiyya", "فأما الضمة فتكون علامة للرفع في أربعة مواضع في الاسم المفرد، وجمع التكسير")),
                    ("111:5:3", "sign_damma", "Ḥablun, “a rope”: a single noun, with tanwīn on "
                                              "its ḍamma."),
                ],
            },
            {
                "title": "The wāw",
                "matn": ("Ajrumiyya", "وأما الواو فتكون علامة للرفع في موضعين: في جمع المذكر السالم"),
                "en": "The wāw shows rafʿ in two places: the [[jam_mudhakkar|sound masculine "
                      "plural]], which ends in -ūna, and the [[asma_khamsa|five nouns]], which Ibn "
                      "Ājurrūm lists as abūka, akhūka, ḥamūka, fūka and dhū māl.",
                "examples": [
                    ("109:1:3", "sign_waw", "Al-kāfirūna, “the disbelievers”: the wāw of -ūna is "
                                            "the sign. The -na after it is not."),
                    ("109:4:3", "sign_damma", "ʿĀbidun, “a worshipper”: one, so ḍamma."),
                    ("109:3:3", "sign_waw", "ʿĀbidūna, “worshippers”: many, so the wāw. The same "
                                            "word, the same state, a different sign."),
                ],
            },
            {
                "title": "The alif",
                "matn": ("Ajrumiyya", "وأما الألف فتكون علامة للرفع في تثنية الأسماء خاصة"),
                "en": "The alif shows rafʿ in the [[muthanna|dual]], and only there.",
                "examples": [
                    ("111:1:2", "sign_alif", "Yadā, “the two hands”: a dual, its rafʿ shown by "
                                             "the alif."),
                ],
            },
            {
                "title": "The nūn",
                "matn": ("Ajrumiyya", "وأما النون فتكون علامة للرفع في الفعل المضارع, إذا اتصل به ضمير تثنية، أو ضمير جمع، أو ضمير المؤنثة المخاطبة"),
                "en": "The nūn shows rafʿ on a present verb with a subject pronoun joined to it: "
                      "of two, of many, or of a woman spoken to. These are the [[afal_khamsa|five "
                      "verbs]].",
                "examples": [
                    ("109:2:4", "sign_nun", "Taʿbudūna, “you worship”, said to many: the -ū- is "
                                            "the subject, and the nūn after it is the sign of "
                                            "rafʿ. Aʿbudu, “I worship”, in the same āya, shows "
                                            "the same state by ḍamma."),
                ],
            },
            {
                "title": "Naṣb, and a kasra in the place of fatḥa",
                "matn": ("Ajrumiyya", "وللنصب خمس علامات: الفتحة, والألف، والكسرة، والياء، وحذف النون"),
                "en": "Naṣb has five signs: fatḥa; alif, for the five nouns, as in Ibn Ājurrūm's "
                      "raʾaytu abāka, “I saw your father”; kasra; yāʾ, for the dual and the "
                      "plural; and dropping the nūn of the five verbs. The kasra is the trap: it "
                      "shows naṣb on a sound feminine plural, which never takes fatḥa.",
                "examples": [
                    ("103:2:2", "sign_fatha", "Al-insāna, “man”: fatḥa, the usual sign."),
                    ("103:3:5", "sign_kasra",
                     "Al-ṣāliḥāti, “righteous deeds”: in naṣb, yet ending in -i. A sound "
                     "feminine plural shows naṣb by kasra.",
                     ("Ajrumiyya", "وأما الكسرة: فتكون علامة للنصب في جمع المؤنث السالم")),
                ],
            },
            {
                "title": "Khafḍ: kasra, yāʾ and fatḥa",
                "matn": ("Ajrumiyya", "وأما الياء: فتكون علامة للخفض في ثلاثة مواضع: في الأسماء الخمسة، وفي التثنية, والجمع"),
                "en": "Khafḍ has three signs: kasra; yāʾ, for the five nouns, the dual and the "
                      "plural; and fatḥa, on a [[mamnu|noun that takes no tanwīn]].",
                "examples": [
                    ("1:2:4", "sign_ya", "Al-ʿālamīna, “the worlds”: khafḍ by the yāʾ of -īna. "
                                         "In rafʿ the same plural would end in -ūna, as "
                                         "al-kāfirūna does."),
                    ("111:1:3", "sign_ya", "Abī, “father of”: one of the five nouns, in khafḍ by "
                                           "its yāʾ."),
                ],
            },
            {
                "title": "Jazm: sukūn, or a letter dropped",
                "matn": ("Ajrumiyya", "وللجزم علامتان: السكون, والحذف"),
                "en": "Jazm has two signs: sukūn, on a present verb whose last letter is sound; "
                      "and dropping a letter, on one whose last letter is weak, and on the five "
                      "verbs, which lose their nūn.",
                "examples": [
                    ("112:3:2", "sign_sukun", "Yalid: sukūn, as in lesson 2."),
                ],
            },
            {
                "title": "When the sign cannot be heard",
                "matn": ("Ajrumiyya", "الإعراب هو تغيير أواخر الكلم، لاختلاف العوامل الداخلة عليها لفظا أو تقديرا"),
                "en": "Lesson 2 said the change comes “audibly or by assumption”. These sūras "
                      "have both kinds side by side.",
                "examples": [
                    ("109:6:2", "sign_damma", "Dīnukum, “your religion”: rafʿ, heard as ḍamma."),
                    ("109:6:4", "sign_assumed",
                     "Dīni, “my religion”, in the same āya: the same state, yet it ends in -i. "
                     "The “my”, not written here, takes the ending's place, and the ḍamma is "
                     "there by assumption."),
                    ("111:3:1", "sign_assumed",
                     "Sa-yaṣlā, “he will burn”: a present verb in rafʿ, but it ends in an alif, "
                     "which cannot carry a ḍamma. Its sa- is a sign of the verb from lesson 1."),
                ],
            },
        ],
        "practice": {"suras": [109, 103, 111], "mode": "state",
                     "ask": "Which state is each highlighted word in? Read the sign, not only the "
                            "last vowel."},
    },
]

COMING = [
    ("The verb", "Past, present and command, and which endings each can take."),
    ("Roots and patterns", "The root, the pattern, and how to find a word in the dictionary."),
]

# ---------------------------------------------------------------------------------- terms
# group: the heading it is listed under; ar: vowelled, ours; book: (work, phrase) where the
# book names or defines it, or None
Term = collections.namedtuple("Term", "group ar lat en definition book")

TERMS = {
    # the two sciences
    "nahw":    Term("The two sciences", "النَّحْو", "naḥw", "syntax",
                "The study of how words combine into sentences and why their endings change.",
                None),
    "sarf":    Term("The two sciences", "الصَّرْف", "ṣarf", "morphology",
                "The study of the forms of a single word: its root, its pattern, and the changes "
                "made to them.", None),
    # speech and the word
    "kalam":   Term("Speech and the word", "الكَلَام", "kalām", "speech, a sentence",
                "An utterance, composed of more than one word, that gives a complete sense, by "
                "the conventions of the language.",
                ("Ajrumiyya", "الكلام: هو اللفظ المركب المفيد بالوضع")),
    "kalima":  Term("Speech and the word", "الكَلِمَة", "kalima", "word",
                "A single utterance: one noun, verb or particle.",
                ("QatrNada", "الكلمة: قول مفرد. وهي اسم وفعل وحرف")),
    "lafz":    Term("Speech and the word", "اللَّفْظ", "lafẓ", "utterance",
                "Sound made up of letters.", None),
    "murakkab": Term("Speech and the word", "المُرَكَّب", "murakkab", "composed",
                 "Made of two or more words.", None),
    "mufid":   Term("Speech and the word", "المُفِيد", "mufīd", "giving complete sense",
                "Leaving the listener with a full meaning, not waiting for more.", None),
    "wad":     Term("Speech and the word", "الوَضْع", "waḍʿ", "convention",
                "The way the language was set: Arabic words used as the Arabs use them.", None),
    # the three kinds
    "ism":     Term("The three kinds of word", "الاِسْم", "ism", "noun",
                "A word with a meaning of its own and no time attached: a person, thing, "
                "quality or pronoun.",
                ("Ajrumiyya", "وأقسامه ثلاثة: اسم، وفعل، وحرف جاء لمعنى")),
    "fil":     Term("The three kinds of word", "الفِعْل", "fiʿl", "verb",
                "A word with a meaning of its own and a time attached: past, present or "
                "command.",
                ("Ajrumiyya", "وأقسامه ثلاثة: اسم، وفعل، وحرف جاء لمعنى")),
    "harf":    Term("The three kinds of word", "الحَرْف", "ḥarf", "particle",
                "A word that takes neither the noun's signs nor the verb's, and whose meaning "
                "shows only with other words.",
                ("Ajrumiyya", "والحرف ما لا يصلح معه دليل الاسم ولا دليل الفعل")),
    # signs of the noun
    "khafd":   Term("Signs of the noun", "الخَفْض", "khafḍ", "the genitive",
                "The state of a noun after a particle of khafḍ or after another noun it "
                "belongs to, usually marked by -i. Al-Ājurrūmiyya calls it khafḍ; most later "
                "books call it jarr.", None),
    "tanwin":  Term("Signs of the noun", "التَّنْوِين", "tanwīn", "nunation",
                "An n-sound at the end of a noun, written by doubling the final vowel mark: "
                "-un, -an, -in.", None),
    "al":      Term("Signs of the noun", "الأَلِف وَاللَّام", "al-alif wa-l-lām", "the article al-",
                "The definite article al-, “the”. It is itself a particle, and only a noun "
                "takes it.", None),
    "huruf_khafd": Term("Signs of the noun", "حُرُوف الخَفْض", "ḥurūf al-khafḍ",
                    "particles of the genitive",
                    "min, ilā, ʿan, ʿalā, fī, rubba, bi-, ka- and li-. A noun after one of them "
                    "is in khafḍ.",
                    ("Ajrumiyya", "وهي: من، وإلى، وعن، وعلى، وفي, ورب، والباء، والكاف، واللام")),
    "huruf_qasam": Term("Signs of the noun", "حُرُوف القَسَم", "ḥurūf al-qasam",
                    "particles of oath", "wa-, bi- and ta-, as in wa-llāhi, “by God”.",
                    ("Ajrumiyya", "وحروف القسم وهي: الواو، والباء، والتاء")),
    # signs of the verb
    "qad":     Term("Signs of the verb", "قَدْ", "qad", "already, indeed",
                "A particle. Before a past verb it means “has already” or “indeed”; before a "
                "present verb, “sometimes” or “certainly”. Only a verb takes it.", None),
    "sin":     Term("Signs of the verb", "السِّين", "al-sīn", "the future sa-",
                "The prefix sa- on a present verb, making it future: sa-naʿbudu, “we will "
                "worship”.", None),
    "sawfa":   Term("Signs of the verb", "سَوْفَ", "sawfa", "will",
                "A particle of the future before a present verb; it is often said to point "
                "farther ahead than sa-.", None),
    "ta_tanith": Term("Signs of the verb", "تَاء التَّأْنِيث السَّاكِنَة", "tāʾ al-taʾnīth al-sākina",
                  "the unvowelled feminine t",
                  "A -t with no vowel on a past verb when the doer is feminine: qālat, “she "
                  "said”.", ("Ajrumiyya", "والفعل يعرف بقد، والسين، وسوف، وتاء التأنيث الساكنة")),
    # endings
    "irab":    Term("Endings and case", "الإِعْرَاب", "iʿrāb", "inflection, case",
                "The change at the end of a word caused by the words that govern it, heard or "
                "understood.",
                ("Ajrumiyya", "الإعراب هو تغيير أواخر الكلم، لاختلاف العوامل الداخلة عليها لفظا أو تقديرا")),
    "amil":    Term("Endings and case", "العَامِل", "ʿāmil", "governor",
                "The word that causes another word's ending to change.", None),
    "murab":   Term("Endings and case", "المُعْرَب", "muʿrab", "declinable",
                "A word whose ending changes with the words that govern it.",
                ("QatrNada", "معرب وهو ما يتغير أواخره بسبب العوامل الداخلة عليه")),
    "mabni":   Term("Endings and case", "المَبْنِيّ", "mabnī", "indeclinable",
                "A word whose ending never changes, such as hāʾulāʾi, “these”.",
                ("QatrNada", "ومبني وهو بخلافه، ك\"هؤلاء\" في لزوم الكسر")),
    "raf":     Term("Endings and case", "الرَّفْع", "rafʿ", "the nominative",
                "One of the four states of an ending, usually marked by -u. A word in it is "
                "marfūʿ.",
                ("Ajrumiyya", "وأقسامه أربعة: رفع، ونصب، وخفض، وجزم")),
    "nasb":    Term("Endings and case", "النَّصْب", "naṣb", "the accusative",
                "One of the four states, usually marked by -a. A word in it is manṣūb.",
                ("Ajrumiyya", "وأقسامه أربعة: رفع، ونصب، وخفض، وجزم")),
    "jazm":    Term("Endings and case", "الجَزْم", "jazm", "the jussive",
                "A state of the present verb only, usually marked by no vowel. A verb in it is "
                "majzūm.",
                ("Ajrumiyya", "وأقسامه أربعة: رفع، ونصب، وخفض، وجزم")),
    # kinds of word, by how they show their state (lesson 3)
    "jam_taksir": Term("How words show their state", "جَمْع التَّكْسِير", "jamʿ al-taksīr",
                   "the broken plural",
                   "A plural made by changing the inside of the word, as kitāb, kutub. It shows "
                   "its state as a single noun does.",
                   ("Ajrumiyya", "فأما الضمة فتكون علامة للرفع في أربعة مواضع في الاسم المفرد، وجمع التكسير")),
    "jam_mudhakkar": Term("How words show their state", "جَمْع المُذَكَّر السَّالِم",
                      "jamʿ al-mudhakkar al-sālim", "the sound masculine plural",
                      "A plural that keeps the singular whole and adds -ūna in rafʿ and -īna in "
                      "naṣb and khafḍ: kāfir, kāfirūna.",
                      ("Ajrumiyya", "وأما الواو فتكون علامة للرفع في موضعين: في جمع المذكر السالم")),
    "jam_muannath": Term("How words show their state", "جَمْع المُؤَنَّث السَّالِم",
                     "jamʿ al-muʾannath al-sālim", "the sound feminine plural",
                     "A plural in -āt: ṣāliḥa, ṣāliḥāt. It shows naṣb by kasra, never by "
                     "fatḥa.",
                     ("Ajrumiyya", "وأما الكسرة: فتكون علامة للنصب في جمع المؤنث السالم")),
    "muthanna": Term("How words show their state", "المُثَنَّى", "al-muthannā", "the dual",
                 "Two of a thing: -āni in rafʿ, -ayni in naṣb and khafḍ. Its nūn drops when "
                 "the word is joined to the next.",
                 ("Ajrumiyya", "وأما الألف فتكون علامة للرفع في تثنية الأسماء خاصة")),
    "asma_khamsa": Term("How words show their state", "الأَسْمَاء الخَمْسَة", "al-asmāʾ al-khamsa",
                    "the five nouns",
                    "abū, akhū, ḥamū, fū and dhū: they show their state by a long vowel, wāw in "
                    "rafʿ, alif in naṣb, yāʾ in khafḍ.",
                    ("Ajrumiyya", "وفي الأسماء الخمسة، وهي: أبوك وأخوك وحموك وفوك وذو مال")),
    "afal_khamsa": Term("How words show their state", "الأَفْعَال الخَمْسَة", "al-afʿāl al-khamsa",
                    "the five verbs",
                    "A present verb with a subject pronoun of two, of many, or of a woman spoken "
                    "to joined to it. Rafʿ shows by its nūn; naṣb and jazm by dropping the nūn.",
                    ("Ajrumiyya", "وأما حذف النون فيكون علامة للنصب في الأفعال الخمسة التي رفعها بثبات النون")),
    "mamnu":   Term("How words show their state", "الاسْم الَّذِي لَا يَنْصَرِف",
                "al-ism alladhī lā yanṣarif", "the diptote",
                "A noun that takes no tanwīn and shows khafḍ by fatḥa. Many proper names are "
                "of this kind.",
                ("Ajrumiyya", "وأما الفتحة: فتكون علامة للخفض في الاسم الذي لا ينصرف")),
    # parts of a word
    "asl":     Term("Roots and patterns", "الأَصْل", "aṣl", "root",
                "A word's root: the letters that carry its core meaning, usually three. Ibn "
                "Fāris calls a root with its core sense an aṣl; modern books often say jidhr.",
                ("Maqayis", "الحاء والميم والدال كلمة واحدة وأصل واحد يدل على خلاف الذم")),
    "wazn":    Term("Roots and patterns", "الوَزْن", "wazn", "pattern",
                "The shape a root is poured into, written with the letters f-ʿ-l: mālik is on the "
                "pattern fāʿil.", None),
    "damir":   Term("Roots and patterns", "الضَّمِير", "ḍamīr", "pronoun",
                "A word standing for a person or thing: anā, -nā, -ka, -him. Grammatically a "
                "noun.", None),
    "madi":    Term("Roots and patterns", "الفِعْل المَاضِي", "al-fiʿl al-māḍī", "the past verb",
                "A verb for a finished action: anʿama, “He blessed”.", None),
    "mudari":  Term("Roots and patterns", "الفِعْل المُضَارِع", "al-fiʿl al-muḍāriʿ",
                "the present verb", "A verb for an action now or to come: naʿbudu, “we "
                "worship”.", None),
    "amr":     Term("Roots and patterns", "فِعْل الأَمْر", "fiʿl al-amr", "the command",
                "A verb that orders: ihdi, “guide”.", None),
    "fail":    Term("Roots and patterns", "اسْم الفَاعِل", "ism al-fāʿil", "active participle",
                "A noun for the one who does the action, on the pattern fāʿil: mālik, “owner”.",
                None),
    "sifa":    Term("Roots and patterns", "الصِّفَة", "ṣifa", "adjective",
                "A noun describing another: al-raḥmān, al-raḥīm.", None),
    "mazid":   Term("Roots and patterns", "المَزِيد", "mazīd", "augmented form",
                "A verb with letters added to its root to change the meaning: nastaʿīnu, Form X.",
                None),
}
