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

The teaching frame around the steps is ours, shown as ours, and held by check_lessons():
  why     one line under the goal: what the lesson unlocks in reading
  how     {"title", "steps"}: the procedure the practice asks for, before the practice
  recap   the lesson in two to four lines, after it
Every lesson has all three; they name only terms already taught and carry no digit.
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
    # the curriculum's claims (build_learn.shows)
    "nominal": "is a nominal sentence: it opens with a noun in rafʿ, and has no verb",
    "verbal": "is a verbal sentence: it opens with its verb",
    "fem": "is feminine", "masc": "is masculine", "single": "is singular", "dual": "is dual",
    "plural": "is plural", "def": "is definite", "indef": "is indefinite",
    "pron_free": "is a pronoun standing on its own", "pron_suffix": "carries a pronoun joined to it",
    "dem": "is a demonstrative", "rel": "is a relative noun", "intg": "is a word of asking",
    "voc": "is called with yā", "neg": "is a particle of negation",
    "fut": "is made future by sa-", "perf": "is a past verb", "impf": "is a present verb",
    "passive": "is a passive verb", "subj": "is a present verb in naṣb",
    "prohib": "is a prohibition: a verb put in jazm by lā",
    "act_pcpl": "is an active participle", "pass_pcpl": "is a passive participle",
    "vn": "is a verbal noun",
    "naat": "is an adjective, following its noun's state",
    "atf": "is joined by wa- to the word before, in the same state",
    "idafa": "is the second term of an annexation, in khafḍ",
    "doer": "is the doer, in rafʿ after its verb",
    "form_IV": "is a Form IV verb", "form_X": "is a Form X verb",
    "wazn:faʿala": "is on the pattern faʿala", "wazn:fāʿil": "is on the pattern fāʿil",
    "wazn:mafʿūl": "is on the pattern mafʿūl", "wazn:faʿīl": "is on the pattern faʿīl",
    "wazn:afʿal": "is on the pattern afʿal", "wazn:faʿʿāl": "is on the pattern faʿʿāl",
    "wazn:mafʿil": "is on the pattern mafʿil", "wazn:mifʿāl": "is on the pattern mifʿāl",
    "wazn:faʿila": "is on the pattern faʿila", "wazn:faʿula": "is on the pattern faʿula",
    "root:Elm": "has the root ʿ-l-m",
    # what a past verb is built on (lesson 20), by build_learn.madi()
    "active": "is a past verb built for its doer, not passive",
    # whose is a past verb's doer (lesson 21), by build_learn.madi_doer()
    "by_speaker": "is a past verb whose doer is the speaker",
    "by_addressee": "is a past verb whose doer is the one spoken to",
    "by_absent": "is a past verb whose doer is someone absent",
    # why a noun is in rafʿ (lesson 22), by build_learn.rafi()
    "mubtada": "is the mubtadaʾ: a noun in rafʿ at the head of its sentence",
    "madi_fatha": "is a past verb built on fatḥa",
    "madi_damma": "is a past verb built on ḍamma, before the -ū of a group of men",
    "madi_sukun": "is a past verb built on sukūn, before a doer's pronoun with a vowel",
    "root_mahmuz": "has a hamza in its root", "root_mudaaf": "has a doubled root",
    "root_mithal": "has a root whose first letter is weak",
    "root_ajwaf": "has a root whose middle letter is weak",
    "root_naqis": "has a root whose last letter is weak",
    "root_lafif": "has a root with two weak letters",
    # gender (lesson 4)
    "fem_verb": "is a verb whose doer is feminine: it carries the feminine -t",
    "fem_taa": "is feminine, with the tāʾ",
    "broken": "is a broken plural: its inside changed, no ending added",
    "def_annexed": "is definite through the definite word it is annexed to",
    "indef_annexed": "is annexed to an indefinite word, and stays indefinite",
    "indef_nun": "is indefinite: no al-, and its nūn shows it is not annexed",
    "fem_nosign": "is feminine, with no sign at all",
    # whose pronoun (lesson 11): al-Ājurrūmiyya's twelve, by build_learn.person()
    "speaker": "is a pronoun of the speaker, standing on its own",
    "addressee": "is a pronoun of the one spoken to, standing on its own",
    "absent": "is a pronoun of someone absent, standing on its own",
    # joined pronouns in khafḍ (lesson 13), by build_learn.attached()
    # relative nouns (lesson 18), by build_learn.relative()
    "rel_specific": "is a relative noun with a form of its own for one gender and number",
    "rel_shared": "is a relative noun shared by every gender and number",
    # words of asking (lesson 17), by build_learn.asking()
    "ask_noun": "is a word of asking that is a noun",
    "ask_harf": "is a word of asking that is a particle",
    # near and far (lesson 16), by build_learn.pointing()
    "dem_near": "is a demonstrative for something near",
    "dem_far": "is a demonstrative for something far, with the kāf",
    # why a noun is in khafḍ (lesson 15), by build_learn.khafd_why()
    "kh_harf": "is in khafḍ by a particle",
    "kh_idafa": "is in khafḍ by iḍāfa",
    "kh_tabi": "is in khafḍ following a word in khafḍ",
    # the vocative (lesson 14), by build_learn.vocative()
    "voc_damm": "is called with yā and built on ḍamma",
    "voc_nasb": "is called with yā and in naṣb",
    "pron_annexed": "is a joined pronoun in khafḍ: the noun before it is annexed to it",
    "pron_after_p": "is a joined pronoun in khafḍ after a particle",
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
        "why": "Al-ḥamdu, naʿbudu, ihdinā: which of these is a noun, and which a verb? Every "
               "later question of grammar, why an ending changes, how a sentence is built, "
               "starts from sorting each word into one of three kinds, and al-Fātiḥa, which "
               "you already know by heart, is enough to learn it on.",
        "steps": [
            {
                "title": "What speech is",
                "matn": ("Ajrumiyya", "الكلام: هو اللفظ المركب المفيد بالوضع"),
                "en": "In grammar, [[kalam]], speech, means words that leave the listener with "
                      "a complete sense. Ibn Ājurrūm sets four conditions on it. It is an "
                      "[[lafz|utterance]], made of sounds with letters. It is "
                      "[[murakkab|composed]] of more than one word. It is [[mufid]]: it leaves "
                      "a complete sense. And it is so [[wad|by convention]], the way the "
                      "language was set.",
                "examples": [("1:2", "sentence",
                              "Four written words and a complete sense: praise belongs to God, "
                              "Lord of the worlds.")],
            },
            {
                "title": "A word is not yet speech",
                "matn": ("QatrNada", "الكلمة: قول مفرد. وهي اسم وفعل وحرف"),
                "en": "Speech is built from words, and a single word, a [[kalima]], is usually "
                      "not yet speech: on its own it leaves no complete sense, unless the rest is "
                      "understood. Ibn Hishām defines it simply as “a single utterance”.",
                "examples": [("1:2:1", "al", "Al-ḥamdu, “the praise”, on its own: a word, "
                                              "not yet a sentence.")],
            },
            {
                "title": "Three kinds, and no fourth",
                "matn": ("Ajrumiyya", "وأقسامه ثلاثة: اسم، وفعل، وحرف جاء لمعنى"),
                "en": "Every word is one of three kinds: an [[ism]], a noun; a [[fil]], a verb; "
                      "or a [[harf]], a particle “that comes for a meaning”. There is no fourth "
                      "kind, so whatever word you meet in the Qurʾān or in al-Shāfiʿī's Risāla, "
                      "you only ever have three answers to choose from. The next steps show how "
                      "to tell them apart.",
                "examples": [
                    ("1:6:2", "al", "Al-ṣirāṭa, “the path”: a noun."),
                    ("1:5:4", "verb", "Nastaʿīnu, “we ask for help”: a verb."),
                    ("1:7:8:2", "harf", "Lā, “not”: a particle."),
                ],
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
                "en": "A particle of khafḍ marks the word after it as a noun. Ibn Ājurrūm "
                      "names nine: min, ilā, ʿan, ʿalā, fī, rubba, bi-, ka- and li-. Three of them, "
                      "bi-, ka- and li-, are a single letter written onto the front of the next "
                      "word, so look for them inside a written word, not only before it.",
                "examples": [
                    ("1:2:2:1", "harf", "Li-, “for”, written onto Allāh: li-llāhi."),
                    ("1:7:4:1", "harf", "ʿAlā, “upon”, here with the pronoun -him attached."),
                ],
            },
            {
                "title": "The particles of oath",
                "matn": ("Ajrumiyya", "وحروف القسم وهي: الواو، والباء، والتاء"),
                "en": "The particles of oath are wa-, bi- and ta-, as in wa-llāhi, “by God”; "
                      "ta- comes only before Allāh, as in ta-llāhi. A word after any of them is "
                      "a noun for that reason alone.",
                "examples": [
                    ("103:1:1", "kh_harf", "Wa-l-ʿaṣri, “by the time”: after the wa- of oath, so "
                                           "ʿaṣr is a noun."),
                ],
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
                     "with no vowel, as in qālat, “she said”. Ibn Hishām even counts a tāʾ like "
                     "anʿamta's, as in ḍarabtu, “I struck”, among the signs of the noun.",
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
        "how": {"title": "How to sort a word",
                "steps": [
                    "Split the written word first: a bi-, wa- or li- on the front, a pronoun "
                    "like -nā or -him on the end. Each piece is a word of its own.",
                    "Is it a noun? Look for al-, tanwīn, a khafḍ ending, or a particle of khafḍ "
                    "or of oath just before it. A pronoun is a noun too.",
                    "Is it a verb? Ask whether it could take qad, sa- or sawfa, or end in a -t "
                    "with no vowel. A command is a verb, though it takes none of them.",
                    "Neither? Then it is a particle.",
                ]},
        "recap": [
            "Speech leaves a complete sense; a single word on its own usually does not.",
            "Every word is a noun, a verb or a particle, and there is no fourth kind.",
            "The noun and the verb each have signs; a particle is what has neither.",
            "Count as the grammarians do: one written word can hold two or three words.",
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
        "why": "Allāh is Allāhi in al-Fātiḥa and Allāhu in al-Ikhlāṣ. The word did not change; what came before it did. Reading Arabic means reading that last vowel as news about the word's place in the sentence, and this lesson names the four things it can say.",
        "steps": [
            {
                "title": "What iʿrāb is",
                "matn": ("Ajrumiyya", "الإعراب هو تغيير أواخر الكلم، لاختلاف العوامل الداخلة عليها لفظا أو تقديرا"),
                "en": "[[irab]] is the change at the ends of words, caused by the different "
                      "[[amil|governors]] that come onto them; Ibn Ājurrūm adds “audibly or by "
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
                "en": "Not every word's ending can change. Ibn Hishām divides words in two: a "
                      "[[murab]] word's ending changes with "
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
        "how": {"title": "How to name a word's state",
                "steps": [
                    "Find the end of the word itself, before any pronoun joined to it.",
                    "Is that ending fixed, as on a pronoun, a relative noun or a command? Then there is no state to name.",
                    "Read the last vowel: -u is rafʿ, -a is naṣb, -i is khafḍ, and no vowel on a present verb is jazm.",
                    "Tanwīn doubles the vowel and reads the same: -un rafʿ, -an naṣb, -in khafḍ.",
                ]},
        "recap": [
            "Iʿrāb is the change at the end of a word, caused by what governs it.",
            "There are four states: rafʿ, naṣb, khafḍ and jazm. A noun never takes jazm, and a verb never takes khafḍ.",
            "A mabnī word keeps one ending wherever it stands, so it shows no state.",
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
        "why": "Al-ʿālamīna ends in -a, yet it is in khafḍ; al-ṣāliḥāti ends in -i, yet it is in naṣb. Read only the last vowel and you will be wrong about words like these. This lesson gives each state its full set of signs, letters as well as vowels.",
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
                    ("112:3:2", "sign_sukun", "Lam yalid: lam puts the verb in jazm, and its last "
                                              "letter, the d, is sound, so the sign is sukūn."),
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
        "how": {"title": "How to read the sign",
                "steps": [
                    "Name how the word is built: singular or broken plural, dual, sound masculine plural, sound feminine plural, one of the five nouns, or one of the five verbs.",
                    "Singular and broken plural: ḍamma, fatḥa, kasra. A sound feminine plural is the same, except that its naṣb is kasra too.",
                    "Dual: alif in rafʿ, yāʾ in naṣb and khafḍ. Sound masculine plural: wāw in rafʿ, yāʾ in naṣb and khafḍ. The five nouns: wāw in rafʿ, alif in naṣb, yāʾ in khafḍ.",
                    "The five verbs: the nūn shows rafʿ, and losing it shows naṣb or jazm.",
                    "If the ending cannot carry its vowel, as with a final alif or an unwritten “my”, the state is there by assumption.",
                ]},
        "recap": [
            "A state is shown by a vowel or by a letter, depending on how the word is built.",
            "Wāw, alif and nūn can show rafʿ; yāʾ can show naṣb and khafḍ; kasra shows naṣb on a sound feminine plural.",
            "Where the ending cannot carry its vowel, the state is still there, by assumption.",
        ],
        "practice": {"suras": [109, 103, 111], "mode": "state",
                     "ask": "Which state is each highlighted word in? Read the sign, not only the "
                            "last vowel."},
    },
    {
        "n": 4,
        "slug": "jins",
        "title_ar": "المُذَكَّرُ وَالمُؤَنَّثُ",
        "title_en": "Gender: masculine and feminine",
        "book": "QatrNada",
        "pages": (1, 13, 24),
        "goal": "Tell a masculine noun from a feminine one, with or without a sign, and see the "
                "verb and the adjective follow it.",
        "why": "Tabbat yadā: why does the verb end in -t when no woman is in the sentence? Because yad, “hand”, is feminine, and a verb and an adjective follow the gender of their noun. Seeing gender is how you see which words in an āya belong together.",
        "steps": [
            {
                "title": "Two genders, and the signs of the feminine",
                "matn": ("Miftah", "التاء: تزاد في جمع التأنيث، في نحو: ضاربات وجوزات"),
                "en": "Every noun is [[mudhakkar|masculine]] or [[muannath|feminine]]. The "
                      "masculine has no sign of its own. The feminine usually has one, most often "
                      "a tāʾ added at the end: al-Jurjānī counts it among the added letters, in "
                      "the plural, as in ḍāribāt, and in the singular.",
                "examples": [
                    ("111:4:1", "fem_taa", "Imraʾatu-hu, “his wife”: feminine, with the tāʾ, "
                                           "written open here because a pronoun follows."),
                    ("111:4:2", "fem_taa", "Ḥammālata, “the carrier”: the tāʾ added to a "
                                           "masculine pattern, ḥammāl."),
                    ("103:3:5", "fem", "Al-ṣāliḥāti: a feminine plural in -āt."),
                ],
            },
            {
                "title": "The sign is not the gender",
                "matn": ("QatrNada", "وفاطمة وطلحة وزينب وسلمى وصحراء فألف التأنيث"),
                "en": "A sign belongs to the word, not to what it names. Among the names Ibn "
                      "Hishām lists, Fāṭima and Ṭalḥa end in tāʾ; "
                      "Zaynab has no sign; Salmā and Ṣaḥrāʾ end in the [[alif_tanith|alif of the "
                      "feminine]], short or long. Ṭalḥa is a man's name, and Zaynab a woman's: so "
                      "the sign marks the word, and some feminines carry none. Those are learned "
                      "with the word.",
                "examples": [
                    ("111:3:2", "fem_nosign", "Nāran, “a fire”: feminine, with no sign at all."),
                    ("111:5:3", "masc", "Ḥablun, “a rope”: masculine, and no sign either."),
                    ("111:4:2", "fem_taa",
                     "Ḥammālata has the tāʾ and is feminine. But al-Jurjānī gives Ḥamza and "
                     "Ṭalḥa, men's names, among the words that take it: the tāʾ alone does not "
                     "make a woman.",
                     ("Miftah", "وفي المفرد في نحو: حمزة وطلحة")),
                ],
            },
            {
                "title": "A feminine doer makes the verb feminine",
                "matn": ("QatrNada", "وتلحقه علامة تأنيث إن كان مؤثا ك \"قامت هند\" و \"طلعت الشمس\""),
                "en": "When the doer is feminine, the verb before it takes a sign of the "
                      "feminine: qāmat Hind, “Hind stood”, and ṭalaʿat al-shams, “the sun rose”. "
                      "The sign is the -t with no vowel that lesson 1 called a sign of the verb.",
                "examples": [
                    ("111:1:1", "fem_verb", "Tabbat yadā, “perish the two hands”: yad, “hand”, "
                                            "is feminine, so its verb takes the -t."),
                    ("111:1:2", "dual", "Yadā, “the two hands”: yad is feminine with no sign, "
                                        "and its dual keeps that gender."),
                ],
            },
            {
                "title": "Real and figurative feminine",
                "matn": ("QatrNada", "ويجوز الوجهان في مجازي التأنيث الظاهر نحو"),
                "en": "A [[muannath_haqiqi|real feminine]] is a female being; a "
                      "[[muannath_majazi|figurative feminine]] is feminine only in the language, "
                      "as al-shams, “the sun”, is. With a figurative feminine the verb may take "
                      "the -t or leave it; Ibn Hishām's example is the first āya below. A broken plural "
                      "may take it too, even a plural of men.",
                "examples": [
                    ("10:57:4", "fem_verb", "Qad jāʾat-kum mawʿiẓatun, “an admonition has come "
                                            "to you”: the -t, for a figurative feminine. Jāʾa, "
                                            "without it, would be right as well."),
                    ("49:14:1", "fem_verb", "Qālati l-aʿrābu, “the Bedouins said”: a broken "
                                            "plural of men, and the verb takes the -t.",
                     ("QatrNada", "وفي الجمع نحو {قالت الأعراب} إلا جمعي")),
                ],
            },
            {
                "title": "The adjective follows its noun",
                "matn": ("QatrNada", "من التذكير والتأنيث، وواحد من الإفراد وفرعيه"),
                "en": "An adjective follows its noun in gender, as it follows it in state. A "
                      "feminine noun takes a feminine adjective, even when the noun itself shows "
                      "no sign.",
                "examples": [
                    ("111:3:3", "fem_taa", "Nāran dhāta lahabin, “a fire of flame”: dhāta is "
                                           "the feminine of dhū, because nār is feminine."),
                    ("1:6:3", "masc", "Al-ṣirāṭa l-mustaqīma, “the straight path”: masculine "
                                      "after a masculine noun."),
                ],
            },
        ],
        "how": {"title": "How to decide gender",
                "steps": [
                    "Look at the end of the noun: a tāʾ, an added -āt, or the alif of the feminine usually marks a feminine.",
                    "No sign? Look around it: a verb with the -t before it, or a feminine adjective after it, shows a feminine.",
                    "Some feminines, like nār, carry no sign at all; they are learned with the word.",
                    "A name with a tāʾ may still be a man's, like Ṭalḥa: the sign marks the word, not the person.",
                ]},
        "recap": [
            "Every noun is masculine or feminine, and only the feminine usually carries a sign.",
            "Some feminines carry no sign, and some words with a sign name men.",
            "A verb usually takes the -t for a feminine doer, and may leave it with a figurative one.",
            "An adjective follows its noun's gender.",
        ],
        "practice": {"suras": [111, 103], "mode": "gender",
                     "ask": "Is each highlighted noun masculine or feminine? Some feminines have "
                            "no sign."},
    },
    {
        "n": 5,
        "slug": "adad",
        "title_ar": "المُفْرَدُ وَالمُثَنَّى وَالجَمْعُ",
        "title_en": "Number: one, two, many",
        "book": "Ajrumiyya",
        "pages": (1, 8, 9),
        "goal": "Tell a singular noun from a dual and a plural, and the three kinds of plural "
                "from each other.",
        "why": "Arabic has a form for exactly two, yadā, “two hands”, and three ways of making a plural. Each changes how the word shows its state, so knowing a noun's number is half of reading its ending.",
        "steps": [
            {
                "title": "One, two, many",
                "matn": ("Ajrumiyya", "المعربات قسمان: قسم يعرب بالحركات، وقسم يعرب بالحروف"),
                "en": "A noun is [[mufrad|singular]], [[muthanna|dual]] or plural. Arabic "
                      "counts two apart from many, so “two hands” is its own form. Number matters "
                      "for reading because it decides how a noun shows its state: Ibn Ājurrūm "
                      "sorts words into those that show it by vowels and those that show it by "
                      "letters, and the dual and the sound masculine plural are among the "
                      "second.",
                "examples": [
                    ("103:2:2", "single", "Al-insāna, “man”: one."),
                    ("111:1:2", "dual", "Yadā, “the two hands”: two."),
                    ("109:1:3", "plural", "Al-kāfirūna, “the disbelievers”: many."),
                ],
            },
            {
                "title": "The dual",
                "matn": ("Ajrumiyya", "فأما التثنية: فترفع بالألف، وتنصب وتخفض بالياء"),
                "en": "The dual adds an ending to the singular: -āni in rafʿ, -ayni in naṣb "
                      "and khafḍ. Its sign is a letter, the alif or the yāʾ, as lesson 3 showed.",
                "examples": [
                    ("55:46:5", "dual", "Jannatāni, “two gardens”: janna, “garden”, with "
                                        "-āni."),
                    ("55:50:2", "sign_alif", "ʿAynāni, “two springs”: rafʿ, shown by the "
                                             "alif."),
                ],
            },
            {
                "title": "The dual before an annexed noun",
                "matn": ("QatrNada", "ولا تجامع الإضافة تنوينا ولا نونا تالية للإعراب مطلقا"),
                "en": "When a dual is annexed to the noun after it, its nūn goes: yadāni, “two "
                      "hands”, becomes yadā abī lahab, “the two hands of Abū Lahab”. Ibn Hishām "
                      "gives the rule: annexation never comes together with tanwīn, or with a nūn "
                      "that follows the sign of iʿrāb.",
                "examples": [
                    ("111:1:2", "sign_alif", "Yadā: still a dual in rafʿ by the alif, with "
                                             "its nūn gone."),
                ],
            },
            {
                "title": "The sound masculine plural",
                "matn": ("Ajrumiyya", "وأما جمع المذكر السالم: فيرفع بالواو، وينصب ويخفض بالياء"),
                "en": "The [[jam_mudhakkar|sound masculine plural]] keeps the singular whole "
                      "and adds -ūna in rafʿ, -īna in naṣb and khafḍ. It is “sound” because "
                      "the singular inside it is not broken.",
                "examples": [
                    ("109:4:3", "single", "ʿĀbidun, “a worshipper”: one."),
                    ("109:3:3", "sign_waw", "ʿĀbidūna, “worshippers”: ʿābid kept whole, "
                                            "with -ūna."),
                    ("1:7:9", "sign_ya", "Al-ḍāllīna, “those who go astray”: -īna, in khafḍ."),
                ],
            },
            {
                "title": "Words treated as that plural",
                "matn": ("QatrNada", "وأولو وعشرون وأخواته وعالمون وأهلون ووابلون"),
                "en": "Some words take the endings of the sound masculine plural without being "
                      "a regular one. Ibn Hishām lists them, and al-ʿālamūna, “the worlds”, is "
                      "among them: it is declined “like the plural”.",
                "examples": [
                    ("1:2:4", "sign_ya", "Al-ʿālamīna: khafḍ by the yāʾ, as a plural would "
                                         "show it."),
                ],
            },
            {
                "title": "The sound feminine plural",
                "matn": ("QatrNada", "وأولات وما جمع بألف وتاء مزيدتين وما سمي به منهما فينصب بالكسرة، نحو خلق السموات"),
                "en": "The [[jam_muannath|sound feminine plural]] adds -āt. Ibn Hishām defines "
                      "it as what is pluralised “with an added alif and tāʾ”, and repeats that "
                      "it shows naṣb by kasra. His example is a phrase of the Qurʾān, khalaqa "
                      "l-samāwāti, “He created the heavens”.",
                "examples": [
                    ("103:3:5", "plural", "Al-ṣāliḥāti, “righteous deeds”: ṣāliḥa with -āt."),
                    ("55:33:10", "plural", "Al-samāwāti, “the heavens”, in another āya."),
                ],
            },
            {
                "title": "The broken plural",
                "matn": ("Ajrumiyya", "وكلها ترفع بالضمة، وتنصب بالفتحة، وتخفض بالكسرة، وتجزم بالسكون"),
                "en": "The [[jam_taksir|broken plural]] changes the inside of the word instead "
                      "of adding an ending: ṭāʾir, “a bird”, ṭayr, “birds”. Ibn Ājurrūm puts it "
                      "with the singular: both show rafʿ by ḍamma, naṣb by fatḥa and khafḍ by "
                      "kasra. There is no single pattern to learn, so each broken plural is "
                      "learned with its word.",
                "examples": [
                    ("105:3:3", "broken", "Ṭayran, “birds”, with tanwīn like any singular."),
                    ("55:33:9", "broken", "Aqṭāri, “the regions”: its singular is quṭr, and "
                                          "the plural rebuilds it with an a- in front and an ā "
                                          "inside. In khafḍ by kasra."),
                    ("88:15:1", "broken", "Namāriqu, “cushions”: its singular is numruqa. "
                                          "Nothing is added at the end; the inside is remade."),
                ],
            },
        ],
        "how": {"title": "How to tell the number",
                "steps": [
                    "Ends in -āni or -ayni, or in -ā or -ay when annexed? A dual.",
                    "Ends in -ūna or -īna, with the singular whole inside? A sound masculine plural.",
                    "Has -āt added to its singular, as ṣāliḥa becomes ṣāliḥāt? A sound feminine plural.",
                    "Means many but has no plural ending, its inside changed? A broken plural: set it beside its singular.",
                    "None of these? Singular.",
                ]},
        "recap": [
            "A noun is singular, dual or plural, and the dual is its own form.",
            "The dual and the sound masculine plural add endings whose letters show the state.",
            "The sound feminine plural adds -āt; the broken plural changes the inside and is learned with each word.",
        ],
        "practice": {"suras": [109, 111],
                     "ayas": ["105:3", "55:33", "55:46", "55:48", "55:50", "88:14", "88:15", "88:16"],
                     "mode": "number",
                     "ask": "Is each highlighted noun singular, dual or plural?"},
    },    {
        "n": 6,
        "slug": "marifa",
        "title_ar": "النَّكِرَةُ وَالمَعْرِفَةُ",
        "title_en": "Indefinite and definite",
        "book": "Ajrumiyya",
        "pages": (1, 14, 14),
        "goal": "Say whether a noun is definite or indefinite, and which of the kinds of definite "
                "it is.",
        "why": "Ḥablun is “a rope”, any rope; al-ḥaṭabi is “the firewood”, one in particular. English shows this with “a” and “the”; Arabic shows it on the noun itself, and an adjective must match it, so you need it wherever a noun is described.",
        "steps": [
            {
                "title": "The indefinite",
                "matn": ("Ajrumiyya", "والنكرة: كل اسم شائع في جنسه لا يختص به واحد دون آخر"),
                "en": "An [[nakira|indefinite]] noun is “common in its kind”: it fits any one of "
                      "its kind and singles out none, as rajul, “a man”, does. Ibn Ājurrūm gives "
                      "a test: an indefinite noun is one that could take al-, as rajul becomes "
                      "al-rajul.",
                "examples": [
                    ("111:5:3", "indef", "Ḥablun, “a rope”: some rope, no rope in particular."),
                    ("112:1:4", "indef", "Aḥadun, “one”: it could take al-, as al-aḥad, so by "
                                         "the test it is indefinite.",
                     ("Ajrumiyya", "وتقريبه كل ما صلح دخول الألف واللام عليه، نحو: الرجل والفرس")),
                ],
            },
            {
                "title": "Tanwīn and al-",
                "matn": None,
                "en": "Most indefinite nouns you meet carry [[tanwin]], and a noun with al- never "
                      "does. Ḥablun has tanwīn; al-ḥaṭabi, in the āya before it, has al- and "
                      "none. So tanwīn is usually the first thing to look for. It is not the only "
                      "sign: a plural in -ūna takes no tanwīn, and is indefinite all the same.",
                "examples": [
                    ("111:4:3", "def", "Al-ḥaṭabi, “the firewood”: al-, and no tanwīn."),
                    ("109:3:3", "indef_nun", "ʿĀbidūna, “worshippers”: no tanwīn, no al-."),
                ],
            },
            {
                "title": "The definite: five kinds",
                "matn": ("Ajrumiyya", "والمعرفة خمسة أشياء: الاسم المضمر، نحو: أنا، وأنت، والاسم العلم"),
                "en": "A [[marifa|definite]] noun points to one thing in particular. Ibn Ājurrūm "
                      "counts five kinds: the pronoun, as anā, “I”; the [[alam|proper name]], as "
                      "Zayd and Makka; the [[mubham|demonstrative]], as hādhā, “this”; the noun "
                      "with al-; and a noun annexed to any of these four.",
                "examples": [
                    ("109:4:2", "pron_free", "Anā, “I”: a pronoun."),
                    ("112:1:3", "def", "Allāhu: a proper name."),
                    ("2:2:1", "dem", "Dhālika, “that”: a demonstrative.",
                     ("Ajrumiyya", "والاسم المبهم، نحو: هذا وهذه وهؤلاء، والاسم الذي فيه الألف واللام")),
                    ("112:2:2", "def", "Al-ṣamadu: definite by al-."),
                ],
            },
            {
                "title": "Definite through the word it is annexed to",
                "matn": ("QatrNada", "والمضاف إلى واحد مما ذكر وهو بحسب ما يضاف إليه"),
                "en": "The fifth kind has no sign of its own. Ibn Hishām says the annexed noun "
                      "is “according to what it is annexed to”: definite if that word is "
                      "definite, indefinite if it is not. Lesson 7 shows what annexation is.",
                "examples": [
                    ("1:2:3", "def_annexed", "Rabbi l-ʿālamīna, “Lord of the worlds”: rabbi has no "
                                             "al-, and is definite through al-ʿālamīna."),
                    ("109:6:2", "def_annexed", "Dīnu-kum, “your religion”: definite through the "
                                               "pronoun -kum."),
                    ("111:3:3", "indef_annexed", "Dhāta lahabin, “of flame”: annexed to an "
                                                 "indefinite noun, so it stays indefinite."),
                ],
            },
            {
                "title": "A sixth kind: the relative",
                "matn": ("QatrNada", "ثم الموصول، وهو الذي والتي، واللذان واللتان"),
                "en": "The [[mawsul|relative noun]] is definite too: alladhī, allatī, “who, "
                      "which”, and their duals and plurals. Ibn Ājurrūm lists five kinds of "
                      "definite; Ibn Hishām counts this as a sixth.",
                "examples": [
                    ("1:7:2", "rel", "Alladhīna, “those who”: definite."),
                    ("109:2:3", "rel", "Mā, “what”, in mā taʿbudūna, “what you worship”."),
                ],
            },
            {
                "title": "An annexation that does not make definite",
                "matn": ("QatrNada", "وتسمى معنوية لأنها للتعريف أو التخصيص"),
                "en": "Not every annexation makes definite. The ordinary kind, Ibn Hishām says, "
                      "gives definiteness or narrows the meaning. But when a describing word, "
                      "such as a participle, is annexed to the word it governs, the annexation is "
                      "only verbal: it lightens the phrase and makes nothing definite. The "
                      "practice leaves such words out.",
                "examples": [
                    ("111:4:2", "act_pcpl", "Ḥammālata l-ḥaṭabi, “carrier of firewood”: "
                                            "ḥammāla describes, and governs al-ḥaṭab.",
                     ("QatrNada", "وتسمى لفظية لأنها لمجرد التخفيف")),
                ],
            },
        ],
        "how": {"title": "How to decide",
                "steps": [
                    "Al- on the front? Definite.",
                    "A pronoun, a proper name, a pointing word like hādhā, or a relative like alladhī? Definite.",
                    "Annexed to the word after it? It takes that word's definiteness.",
                    "Otherwise, could it take al-? Then it is indefinite, and tanwīn is usually the clue.",
                ]},
        "recap": [
            "An indefinite noun fits any one of its kind; a definite noun points to one in particular.",
            "The definite are the pronoun, the proper name, the pointing word, the noun with al-, the relative noun, and a noun annexed to any of them.",
            "Tanwīn usually marks an indefinite noun, and al- never goes with it.",
        ],
        "practice": {"suras": [112, 109, 111], "mode": "definite",
                     "ask": "Is each highlighted noun definite or indefinite?"},
    },    {
        "n": 7,
        "slug": "murakkab",
        "title_ar": "المُرَكَّبَاتُ",
        "title_en": "Compounds: words that belong together",
        "book": "QatrNada",
        "pages": (1, 5, 19),
        "goal": "Tell a complete sentence from a phrase, and name the three phrases two nouns "
                "can make.",
        "why": "Yawmi l-dīni and al-raḥmāni l-raḥīmi look alike: two nouns side by side, the "
               "second in khafḍ. Yet one is “the Day of Judgement” and the other “the Merciful,"
               " the Compassionate”. How two words are joined tells you which one owns, which "
               "one describes, and which is simply added.",
        "steps": [
            {
                "title": "Complete and incomplete",
                "matn": ("QatrNada", "والكلام: لفظ مفيد. وأقل ائتلافه من اسمين ك\"زيد قائم\"، أو فعل واسم"),
                "en": "Words joined together make a [[murakkab|compound]]. When the compound "
                      "gives a complete sense it is [[kalam|speech]], a sentence. Ibn Hishām "
                      "says the least it can be made of is two nouns, zaydun qāʾimun, “Zayd is "
                      "standing”, or a verb and a noun, qāma zaydun, “Zayd stood”. A compound "
                      "that leaves the sense open, such as “the house of Zayd”, is incomplete: "
                      "a phrase. This lesson is about the phrases.",
                "examples": [
                    ("112:2", "nominal", "Allāhu l-ṣamadu: two nouns, and a complete sense."),
                    ("111:1", "verbal", "Tabbat yadā abī lahabin: a verb and its doer."),
                ],
            },
            {
                "title": "Annexation: “the … of …”",
                "matn": ("QatrNada", "أو بإضافة إلى اسم على معنى اللام ك \"غلام زيد\" أو من ك\"خاتم حديد\""),
                "en": "In [[idafa|annexation]] a noun is followed by a noun in khafḍ that "
                      "completes it: ghulāmu zaydin, “Zayd's boy”. Ibn Hishām gives the meanings "
                      "it carries: li-, “belonging to”, as in Zayd's boy; min, “made of”, as in "
                      "khātamu ḥadīdin, “a ring of iron”; and fī, “in”, as in makru l-layli, "
                      "“scheming by night”.",
                "examples": [
                    ("1:4:3", "idafa", "Yawmi l-dīni, “the Day of Judgement”: al-dīni completes "
                                       "yawmi, and is in khafḍ."),
                    ("105:1:7", "idafa", "Aṣḥābi l-fīli, “the people of the elephant”: aṣḥābi "
                                         "is bare, and al-fīli, in khafḍ, completes it."),
                ],
            },
            {
                "title": "The first noun loses al- and tanwīn",
                "matn": ("QatrNada", "ولا تجامع الإضافة تنوينا ولا نونا تالية للإعراب مطلقا، ولا أل"),
                "en": "The first noun of an annexation has neither al- nor tanwīn: rabbi, not "
                      "al-rabbi and not rabbun. That bare first noun is how you know what "
                      "follows is annexed. Ibn Hishām gives the rule: annexation never comes "
                      "together with tanwīn, with a nūn after the sign of iʿrāb, or with al-, "
                      "except in a few phrases.",
                "examples": [
                    ("1:2:4", "idafa", "Rabbi l-ʿālamīna: rabbi is bare, and al-ʿālamīna "
                                       "after it is in khafḍ."),
                    ("111:1:4", "idafa", "Abī lahabin: abī has no tanwīn, lahabin does. Only "
                                         "the last noun of an annexation can take it."),
                ],
            },
            {
                "title": "The adjective: a noun and its description",
                "matn": ("Ajrumiyya", "النعت: تابع للمنعوت في رفعه، ونصبه، وخفضه، وتعريفه، وتنكيره"),
                "en": "In the [[naat|adjectival]] compound the second word describes the first, "
                      "and follows it in its state and in being definite or indefinite. Lesson 9 "
                      "is about it.",
                "examples": [
                    ("1:6:3", "naat", "Al-ṣirāṭa l-mustaqīma, “the straight path”: both "
                                      "definite, both in naṣb."),
                    ("88:4:3", "naat", "Nāran ḥāmiyatan, “a blazing fire”: both indefinite."),
                ],
            },
            {
                "title": "The joined: two words and a particle",
                "matn": ("Ajrumiyya", "فإن عطفت بها على مرفوع رفعت، أو على منصوب نصبت، أو على مخفوض خفضت"),
                "en": "In the [[atf|joined]] compound a particle, most often wa-, “and”, joins a "
                      "word to the one before, and it takes the same state. Lesson 8 is about it.",
                "examples": [
                    ("55:5:2", "atf", "Al-shamsu wa-l-qamaru, “the sun and the moon”: both "
                                      "in rafʿ."),
                ],
            },
            {
                "title": "Trying it on al-Fātiḥa",
                "matn": None,
                "en": "Run the test on al-Fātiḥa. Al-raḥmāni l-raḥīmi: both have al-, nothing "
                      "stands between them, and the second describes the first, so it is naʿt. "
                      "Yawmi l-dīni: yawmi has neither al- nor tanwīn, and al-dīni after it is "
                      "in khafḍ, so it is iḍāfa. Sort the rest in the practice.",
                "examples": [
                    ("1:1:4", "naat", "Al-raḥīmi after al-raḥmāni: both have al-, so naʿt."),
                    ("1:4:3", "idafa", "Al-dīni after the bare yawmi: iḍāfa."),
                ],
            },
        ],
        "how": {"title": "How to tell the three apart",
                "steps": [
                    "Look between the two words: a particle such as wa- or fa-? Then it is "
                    "ʿaṭf, and the second takes the state of the first.",
                    "Is the first noun bare, with no al- and no tanwīn, and the second in "
                    "khafḍ? Then it is iḍāfa: “the … of …”.",
                    "Does the second describe the first, matching it in state and in al-? Then "
                    "it is naʿt.",
                ]},
        "recap": [
            "Words that give a complete sense make speech; words that leave it open make a "
            "phrase.",
            "Iḍāfa is a bare first noun, then a noun in khafḍ that completes it.",
            "Naʿt is a describing word that matches its noun; ʿaṭf has a particle between and "
            "the same state.",
        ],
        "practice": {"suras": [1, 111], "ayas": ["105:1", "105:5", "55:5", "55:6", "55:11", "55:22", "55:27",
                                                 "55:58", "55:68", "88:4", "88:10"],
                     "mode": "compound",
                     "ask": "How is each highlighted word joined to the word before it?"},
    },    {
        "n": 8,
        "slug": "atf",
        "title_ar": "العَطْفُ",
        "title_en": "Joining words: ʿaṭf",
        "book": "Ajrumiyya",
        "pages": (1, 15, 15),
        "goal": "Find the word a joined word follows, and give it the same state.",
        "why": "Fākihatun wa-nakhlun wa-rummānun, “fruit, and palms, and pomegranates”: read "
               "the state of the first word and you have the state of all three. ʿAṭf is the "
               "rule that lets one reading carry down a whole list, and its particles tell you "
               "how the items stand to each other.",
        "steps": [
            {
                "title": "Ten particles that join",
                "matn": ("Ajrumiyya", "وحروف العطف عشرة، وهي: الواو، والفاء، وثم، وأو، وأم"),
                "en": "[[atf|ʿAṭf]] joins a word to the one before it with a particle. Ibn "
                      "Ājurrūm counts ten: wa-, fa-, thumma, aw, am, immā, bal, lā, lākin, and "
                      "ḥattā in some places. The word before the particle is the [[matuf_alayh|one "
                      "joined to]]; the word after it is the [[matuf|joined]] word.",
                "examples": [
                    ("55:5:2", "atf", "Al-shamsu wa-l-qamaru, “the sun and the moon”: al-qamaru "
                                      "is joined to al-shamsu by wa-."),
                ],
            },
            {
                "title": "The joined word takes the same state",
                "matn": ("Ajrumiyya", "فإن عطفت بها على مرفوع رفعت، أو على منصوب نصبت، أو على مخفوض خفضت"),
                "en": "A joined word takes the state of the word it is joined to: rafʿ after "
                      "rafʿ, naṣb after naṣb, khafḍ after khafḍ. Ibn Ājurrūm's rule is that "
                      "short, and it means that once you know the state of the first word, you "
                      "know the state of everything joined to it.",
                "examples": [
                    ("55:68:3", "nom", "Fākihatun wa-nakhlun wa-rummānun, “fruit, and palms, and "
                                       "pomegranates”: rafʿ, all three."),
                    ("3:48:3", "acc", "Al-kitāba wa-l-ḥikmata, “the Book and the wisdom”: naṣb, "
                                      "after the naṣb of al-kitāba."),
                    ("55:27:6", "gen", "Dhū l-jalāli wa-l-ikrāmi, “of majesty and honour”: "
                                       "khafḍ, after the khafḍ of al-jalāli."),
                ],
            },
            {
                "title": "Verbs join too",
                "matn": ("Ajrumiyya", "أو على مجزوم جزمت، تقول: \"قام زيد وعمرو، ورأيت زيدا وعمرا"),
                "en": "The rule ends with jazm, which only a verb has: join to a verb in jazm and "
                      "you put jazm. Ibn Ājurrūm's example is zaydun lam yaqum wa-lam yaqʿud, "
                      "“Zayd did not stand and did not sit”.",
                "examples": [
                    ("12:12:4", "jus", "Yartaʿ, “that he may enjoy himself”: in jazm, as the "
                                       "answer to a command."),
                    ("12:12:5", "jus", "Wa-yalʿab, “and play”: joined to yartaʿ, so in jazm "
                                       "too."),
                ],
            },
            {
                "title": "Wa-, fa- and thumma",
                "matn": ("QatrNada", "وعطف النسق بالواو، وهي لمطلق الجمع، والفاء للترتيب والتعقيب، وثم"),
                "en": "Each particle also adds a meaning of its own. Wa- simply puts things "
                      "together, in no particular order. Fa- puts them in order, one straight "
                      "after the other. Thumma puts them in order with time between. This is "
                      "how Ibn Hishām tells the three apart.",
                "examples": [
                    ("80:21:1", "harf", "Thumma amātahu, “then He made him die”: after a life, "
                                        "so thumma."),
                    ("80:21:3:1", "harf", "Fa-aqbarahu, “and at once put him in a grave”: "
                                          "straight after, so fa-."),
                ],
            },
            {
                "title": "Aw: one of the two",
                "matn": ("QatrNada", "وأو لأحد الشيئين أو الأشياء"),
                "en": "Aw, “or”, is for one of two things or more. After a request it offers a "
                      "choice; after a statement it shows doubt. The word after it still takes "
                      "the state of the word before.",
                "examples": [
                    ("20:44:7", "harf", "Laʿallahu yatadhakkaru aw yakhshā, “that he may take "
                                        "heed or fear”: aw gives one of the two, and yakhshā "
                                        "takes the state of yatadhakkaru."),
                ],
            },
        ],
        "how": {"title": "How to read a joined word",
                "steps": [
                    "Find the particle: wa-, fa-, thumma, aw, or another of the ten.",
                    "Find the word it is joined to: the one before it doing the same job in the"
                    " sentence.",
                    "Give the joined word that word's state: rafʿ, naṣb or khafḍ, or jazm for a"
                    " verb.",
                    "Read the particle for its meaning: wa- adds, fa- follows at once, thumma "
                    "follows after a time, aw gives one of two.",
                ]},
        "recap": [
            "ʿAṭf joins a word to the one before it with one of ten particles.",
            "The joined word takes the same state, and a verb in jazm joins the same way.",
            "Wa- adds, fa- follows at once, thumma follows after a time, and aw gives one of "
            "two.",
        ],
        "practice": {"suras": [112], "ayas": ["55:5", "55:6", "55:11", "55:22", "55:27", "55:33", "55:41",
                                              "55:58", "55:68", "55:78", "3:48"],
                     "mode": "state", "only": "atf",
                     "ask": "Which state is each highlighted joined word in? Look at the word it "
                            "is joined to."},
    },    {
        "n": 9,
        "slug": "naat",
        "title_ar": "النَّعْتُ",
        "title_en": "The adjective follows its noun",
        "book": "Ajrumiyya",
        "pages": (1, 14, 14),
        "goal": "Find a noun's adjective, and read its state, its definiteness and its gender "
                "from the noun it follows.",
        "why": "Al-ṣirāṭa l-mustaqīma, “the straight path”: the adjective comes after its noun,"
               " the reverse of English, and copies its ending. Once you see that, the "
               "adjective is the easiest word in an āya to read, because its noun has already "
               "told you everything about it.",
        "steps": [
            {
                "title": "A follower",
                "matn": ("Ajrumiyya", "النعت: تابع للمنعوت في رفعه، ونصبه، وخفضه، وتعريفه، وتنكيره"),
                "en": "An [[naat|adjective]] follows the noun it describes, the [[manut]]: in "
                      "rafʿ, naṣb and khafḍ, and in being definite or indefinite. Whatever the "
                      "noun is, the adjective is too. Ibn Ājurrūm defines it by exactly that: a"
                      " follower.",
                "examples": [
                    ("1:6:3", "naat", "Al-ṣirāṭa l-mustaqīma: al-ṣirāṭa is in naṣb, so "
                                      "al-mustaqīma is."),
                    ("105:5:3", "naat", "Ka-ʿaṣfin maʾkūlin, “like eaten straw”: both in "
                                        "khafḍ."),
                ],
            },
            {
                "title": "Three states, one rule",
                "matn": ("Ajrumiyya", "تقول: قام زيد العاقل، ورأيت زيدا العاقل، ومررت بزيد العاقل"),
                "en": "Only the noun's state changes, and the adjective changes with it. Ibn "
                      "Ājurrūm shows one adjective in all three: qāma zaydun l-ʿāqilu, “the "
                      "wise Zayd stood”; raʾaytu zaydan l-ʿāqila, “I saw the wise Zayd”; "
                      "marartu bi-zaydin l-ʿāqili, “I passed by the wise Zayd”.",
                "examples": [
                    ("88:12:3", "naat", "ʿAynun jāriyatun, “a flowing spring”: rafʿ."),
                    ("88:4:3", "naat", "Nāran ḥāmiyatan, “a blazing fire”: naṣb."),
                    ("88:10:3", "naat", "Jannatin ʿāliyatin, “a lofty garden”: khafḍ."),
                ],
            },
            {
                "title": "Definite with definite",
                "matn": ("QatrNada", "ويتبع منعوته في واحد من أوجه الإعراب، ومن التعريف والتنكير"),
                "en": "A definite noun takes a definite adjective, with al-, and an indefinite "
                      "noun an indefinite one, usually with tanwīn. That is how lesson 7 told "
                      "naʿt from iḍāfa: in naʿt both words match.",
                "examples": [
                    ("1:1:3", "def", "Allāhi l-raḥmāni: a proper name, and an adjective with "
                                     "al-."),
                    ("88:12:3", "indef", "Jāriyatun: indefinite, after the indefinite ʿaynun."),
                ],
            },
            {
                "title": "Gender and number",
                "matn": ("QatrNada", "ثم إن رفع ضميرا مستترا تبع في واحد من التذكير والتأنيث"),
                "en": "When the adjective describes its noun itself, it also follows it in "
                      "gender, and in being singular, dual or plural. Ibn Hishām puts this as a"
                      " condition, that the adjective “carries a hidden pronoun”: an unseen "
                      "pronoun pointing back to the noun before it. An adjective that is about "
                      "its own noun follows it in everything.",
                "examples": [
                    ("88:10:3", "fem", "ʿĀliyatin: feminine, because jannatin is."),
                    ("1:6:3", "masc", "Al-mustaqīma: masculine, because al-ṣirāṭa is."),
                    ("88:15:1", "plural", "Namāriqu maṣfūfatun, “cushions set in rows”: a "
                                          "plural noun..."),
                    ("88:15:2", "fem", "...and a feminine adjective, with no plural ending."),
                ],
                "note": "The last pair looks like an exception, and you will meet it in the "
                        "practice: a plural of things, not of people, often takes a feminine "
                        "singular adjective. Neither book states that rule in these pages, so it "
                        "is noted here, not taught. The state still follows the noun.",
            },
            {
                "title": "What the adjective is for",
                "matn": ("QatrNada", "وفائدته تخصيص أو توضيح أو مدح أو ذم أو ترحم أو توكيد"),
                "en": "An adjective can do several jobs: narrow the noun, make it clear, "
                      "praise, blame, ask mercy for it, or stress it. Ibn Hishām lists them, "
                      "and a noun may take more than one adjective.",
                "examples": [
                    ("1:1:3", "naat", "Al-raḥmāni l-raḥīmi: two adjectives of Allāh, praise."),
                    ("1:1:4", "naat", "Al-raḥīmi: a second adjective of the same noun, in khafḍ"
                                      " like the first."),
                ],
            },
        ],
        "how": {"title": "How to read an adjective",
                "steps": [
                    "Find the noun it describes, usually the noun just before it.",
                    "Copy the noun's state: rafʿ, naṣb or khafḍ.",
                    "Copy its definiteness: al- after al-, tanwīn after tanwīn.",
                    "Copy its gender and number, but expect a plural of things to take a "
                    "feminine singular.",
                ]},
        "recap": [
            "An adjective comes after its noun and follows it.",
            "It takes the noun's state and whether it is definite.",
            "When it describes the noun itself, it takes the noun's gender and number too.",
        ],
        "practice": {"suras": [1], "ayas": ["88:4", "88:5", "88:10", "88:12", "88:13", "88:14", "88:15", "88:16", "105:3", "105:5"],
                     "mode": "state", "only": "naat",
                     "ask": "Which state is each highlighted adjective in? Look at its noun."},
    },    {
        "n": 10,
        "slug": "mubtada",
        "title_ar": "الجُمْلَةُ الاسْمِيَّةُ",
        "title_en": "The nominal sentence: mubtadaʾ and khabar",
        "book": "Ajrumiyya",
        "pages": (1, 12, 13),
        "goal": "Find the two parts of a nominal sentence, and say why both are in rafʿ.",
        "why": "Allāhu l-ṣamadu has no verb and no word for “is”, yet it is a full sentence: "
               "“God is the Eternal”. Many of the Qurʾān's statements are built this way, and "
               "reading them means finding the two halves: what is spoken of, and what is said "
               "about it.",
        "steps": [
            {
                "title": "The subject: the mubtadaʾ",
                "matn": ("Ajrumiyya", "المبتدأ: هو الاسم المرفوع العاري عن العوامل اللفظية"),
                "en": "A nominal sentence opens with a noun, the [[mubtada]], “what is begun "
                      "with”. Ibn Ājurrūm defines it as a noun in rafʿ that is “bare of spoken "
                      "governors”: no word before it puts it in its state. Its rafʿ comes from "
                      "being where the sentence begins.",
                "examples": [
                    ("112:2:1", "nom", "Allāhu: the mubtadaʾ of Allāhu l-ṣamadu."),
                ],
            },
            {
                "title": "The predicate: the khabar",
                "matn": ("Ajrumiyya", "والخبر: هو الاسم المرفوع المسند إليه، نحو قولك"),
                "en": "The [[khabar]] is what is said about the mubtadaʾ, and it is in rafʿ too: "
                      "zaydun qāʾimun, “Zayd is standing”. Arabic needs no word for “is”: the two "
                      "nouns side by side are already a sentence, as lesson 7 said.",
                "examples": [
                    ("112:2", "nominal", "Allāhu l-ṣamadu, “God is the Eternal”: two nouns, "
                                         "both in rafʿ."),
                    ("112:2:2", "nom", "Al-ṣamadu: the khabar, what is said about Allāh, in "
                                       "rafʿ."),
                ],
            },
            {
                "title": "A pronoun can begin",
                "matn": ("Ajrumiyya", "والمبتدأ قسمان: ظاهر ومضمر"),
                "en": "The mubtadaʾ may be a pronoun: anā, naḥnu, anta, huwa and the rest, as in "
                      "anā qāʾimun, “I am standing”.",
                "examples": [
                    ("109:4:2", "pron_free", "Wa-lā anā ʿābidun, “nor am I a worshipper”: anā is "
                                             "the mubtadaʾ.",
                     ("Ajrumiyya", "أنا، ونحن، وأنت، وأنت، وأنتما، وأنتم، وأنتن، وهو، وهي، وهما، وهم، وهن")),
                    ("109:4:3", "nom", "ʿĀbidun: the khabar, in rafʿ."),
                ],
            },
            {
                "title": "A khabar that is a phrase",
                "matn": ("Ajrumiyya", "وغير المفرد أربعة أشياء: الجار والمجرور، والظرف، والفعل مع فاعله"),
                "en": "The khabar need not be a single word. Ibn Ājurrūm lists four others: a "
                      "particle of khafḍ with its noun, an adverb, a verb with its doer, and a "
                      "second mubtadaʾ with its own khabar. Ibn Hishām's example of the first is "
                      "al-ḥamdu li-llāhi: “praise” is the mubtadaʾ, and “belongs to God” the "
                      "khabar.",
                "examples": [
                    ("1:2:1", "nom", "Al-ḥamdu: the mubtadaʾ, in rafʿ.",
                     ("QatrNada", "وجارا ومجرورا ك {الحمد لله رب العالمين}")),
                    ("1:2:2:2", "after_p", "Li-llāhi: a particle with its noun, the khabar."),
                    ("55:6:3", "verb", "Wa-l-najmu wa-l-shajaru yasjudāni, “the stars and the "
                                       "trees bow down”: the khabar is a verb with its doer."),
                ],
            },
            {
                "title": "Qul huwa llāhu aḥad",
                "matn": ("QatrNada", "والخبر جملة لها رابط ك \"زيد أبوه قائم\""),
                "en": "When the khabar is a whole sentence, it usually holds a pronoun that "
                      "points back to the mubtadaʾ: zaydun abūhu qāʾimun, “Zayd, his father is "
                      "standing”. Ibn Hishām names one exception from the Qurʾān: qul huwa llāhu "
                      "aḥad. Huwa is the mubtadaʾ, the sentence Allāhu aḥad is its khabar, and "
                      "the khabar needs no pronoun, because it is itself what huwa stands for.",
                "examples": [
                    ("112:1:2", "pron_free", "Huwa: the mubtadaʾ. It is mabnī, so its rafʿ "
                                             "cannot be seen.",
                     ("QatrNada", "إلا في نحو: {قل هو الله أحد}")),
                    ("112:1:4", "nom", "Aḥadun: in rafʿ, in the sentence that is the khabar."),
                ],
            },
            {
                "title": "When the khabar comes first",
                "matn": ("QatrNada", "وقد يتقدم، نحو \"في الدار زيد\" و \"أين زيد\""),
                "en": "The khabar may come before the mubtadaʾ: fī l-dāri zaydun, “in the house "
                      "is Zayd”. Then the mubtadaʾ may even be indefinite, since Ibn Hishām "
                      "allows an indefinite mubtadaʾ when it is general or made specific.",
                "examples": [
                    ("109:6:2", "nom", "Lakum dīnukum, “to you your religion”: lakum is the "
                                       "khabar, first; dīnukum the mubtadaʾ.",
                     ("QatrNada", "ويقع المبتدأ نكرة إن عم أو خص")),
                    ("55:11:2", "indef", "Fīhā fākihatun, “in it is fruit”: an indefinite "
                                         "mubtadaʾ after its khabar."),
                ],
            },
        ],
        "how": {"title": "How to find the two parts",
                "steps": [
                    "Does the sentence open with a noun or a pronoun, not a verb? Then it is "
                    "nominal, and that word is usually the mubtadaʾ.",
                    "Find what is said about it, the khabar: one word, a particle with its "
                    "noun, a verb with its doer, or a whole sentence.",
                    "If a particle with its noun comes first, as lakum does, look for the "
                    "mubtadaʾ after it.",
                    "Both parts are in rafʿ. Where one is a pronoun, which is mabnī, look for "
                    "the rafʿ on the other.",
                ]},
        "recap": [
            "A nominal sentence is a mubtadaʾ and a khabar, with no word for “is”.",
            "Both are in rafʿ.",
            "The khabar may be a phrase or a sentence, and it may come first.",
        ],
        "practice": {"suras": [], "ayas": ["112:1", "112:2", "109:4", "109:6", "55:5", "55:6", "55:11", "55:58", "55:68",
                                              "88:12", "88:13", "88:14"],
                     "mode": "state",
                     "ask": "Which state is each highlighted word in? In a nominal sentence both "
                            "parts are in rafʿ."},
    },
    {
        "n": 11,
        "slug": "damir",
        "title_ar": "الضَّمَائِرُ المُنْفَصِلَةُ",
        "title_en": "The detached pronouns",
        "book": "Ajrumiyya",
        "pages": (1, 13, 13),
        "goal": "Name the twelve pronouns that stand on their own, and say whether each is the speaker, the one spoken to, or someone absent.",
        "why": "Anā, antum, huwa: “I”, “you”, “He”. Al-Kāfirūn turns on exactly these, who "
               "worships and who is spoken to. The pronouns that stand on their own are short, "
               "common, and never change their ending, so learning them once pays off on every "
               "page.",
        "steps": [
            {
                "title": "Three persons",
                "matn": ("QatrNada", "الضمير وهو ما دل على متكلم أو مخاطب أو غائب"),
                "en": "A [[damir]], a pronoun, points to one of three: a [[mutakallim]], the "
                      "speaker; a [[mukhatab]], the one spoken to; or a [[ghaib]], someone "
                      "absent: the one spoken about. That is Ibn Hishām's definition, and every"
                      " pronoun is one of the three.",
                "examples": [
                    ("109:4:2", "speaker", "Anā, “I”: the speaker."),
                    ("109:3:2", "addressee", "Antum, “you”: those spoken to."),
                    ("112:1:2", "absent", "Huwa, “He”: the one spoken about."),
                ],
            },
            {
                "title": "The twelve",
                "matn": ("Ajrumiyya", "أنا، ونحن، وأنت، وأنت، وأنتما، وأنتم، وأنتن، وهو، وهي، وهما، وهم، وهن"),
                "en": "Twelve pronouns stand on their own. Two belong to the speaker: anā, “I”,"
                      " and naḥnu, “we”. Five to the one spoken to: anta to a man, anti to a "
                      "woman, antumā to two, antum to men, antunna to women. Five to the "
                      "absent: huwa, “he”; hiya, “she”; humā, “they two”; hum and hunna, "
                      "“they”, men and women. Ibn Ājurrūm's list writes anta and anti alike: "
                      "only the vowel, unwritten, tells them apart.",
                "examples": [
                    ("23:96:6", "speaker", "Naḥnu aʿlamu, “We know best”: naḥnu, the speaker, "
                                           "more than one."),
                    ("7:107:4", "absent", "Fa-idhā hiya thuʿbānun, “and there it was, a "
                                          "serpent”: hiya, the absent and feminine."),
                ],
            },
            {
                "title": "A pronoun as the mubtadaʾ",
                "matn": ("Ajrumiyya", "نحو قولك: \"أنا قائم\" و\"نحن قائمون\" وما أشبه ذلك"),
                "en": "These twelve are the pronouns that begin a nominal sentence: anā qāʾimun, "
                      "“I am standing”, naḥnu qāʾimūna, “we are standing”. The pronoun is the "
                      "mubtadaʾ, and the khabar after it is in rafʿ. The pronoun is mabnī, as "
                      "lesson 2 said, so it shows no sign: the rafʿ is seen on the khabar.",
                "examples": [
                    ("88:21:3", "addressee", "Innamā anta mudhakkirun, “you are only a "
                                             "reminder”: anta, the mubtadaʾ."),
                    ("88:21:4", "nom", "Mudhakkirun: the khabar, in rafʿ."),
                    ("23:118:5", "mabni", "Wa-anta khayru l-rāḥimīna, “and You are the best of "
                                          "those who have mercy”: anta keeps its -a."),
                ],
            },
            {
                "title": "Joined or standing alone",
                "matn": ("QatrNada", "وهاء \"غلامه\"، أو منفصل ك\"أنا وأنت وإياي\""),
                "en": "A pronoun that is heard is either [[muttasil]], joined to the word before "
                      "it, like the -tu of qumtu, “I stood”, the -ka of akramaka, “he honoured "
                      "you”, and the -hu of ghulāmuhu, “his boy”; or [[munfasil]], standing as a "
                      "word of its own, like anā and anta. The twelve are all of this second "
                      "kind. Iyyāya, Ibn Hishām's third example, stands alone too, but it is not "
                      "among Ibn Ājurrūm's twelve: it is not a pronoun of rafʿ.",
                "examples": [
                    ("109:6:2", "pron_suffix", "Dīnukum, “your religion”: the “you” is -kum, "
                                               "joined to the noun."),
                    ("109:5:2", "pron_free", "Antum, the same “you”, standing alone."),
                    ("1:5:1", "pron_free", "Iyyāka, “You”: alone, but not one of the twelve."),
                ],
            },
            {
                "title": "The pronoun not heard",
                "matn": ("QatrNada", "وهو إما مستتر كالمقدر وجوبا في نحو \"أقوم\" و \"تقوم\""),
                "en": "Some pronouns are not heard at all. Ibn Hishām calls them [[mustatir]], "
                      "hidden: the doer of aqūmu, “I stand”, and taqūmu, “you stand”, is "
                      "understood in the verb and must stay hidden. In zaydun yaqūmu, “Zayd "
                      "stands”, the “he” of yaqūmu is hidden too, but Ibn Hishām calls that hidden by "
                      "choice, not of necessity.",
                "examples": [
                    ("109:2:2", "impf", "Lā aʿbudu, “I do not worship”: the “I” is hidden in "
                                        "the verb."),
                ],
            },
        ],
        "how": {"title": "How to name a pronoun's person",
                "steps": [
                    "Anā or naḥnu? The speaker.",
                    "Does it begin with ant-, as anta, anti, antumā, antum, antunna? The one "
                    "spoken to.",
                    "Huwa, hiya, humā, hum or hunna? Someone absent.",
                    "Joined to a word, like -kum, or hidden in a verb? It is still a pronoun, "
                    "but not one of these twelve.",
                ]},
        "recap": [
            "A pronoun points to the speaker, the one spoken to, or someone absent.",
            "Twelve stand on their own: two for the speaker, five for the one spoken to, five "
            "for the absent.",
            "They are mabnī; as a mubtadaʾ, they leave the rafʿ to be seen on the khabar.",
        ],
        "practice": {"suras": [], "ayas": ["109:3", "109:4", "109:5", "112:1", "88:21", "80:6", "80:9",
                                              "80:10", "7:68", "7:107", "23:52", "23:96", "12:14", "23:118"],
                     "mode": "person",
                     "ask": "Who does each highlighted pronoun point to: the speaker, the one "
                            "spoken to, or someone absent?"},
    },
    {
        "n": 12,
        "slug": "idafa",
        "title_ar": "الإِضَافَةُ",
        "title_en": "Iḍāfa: one noun annexed to another",
        "book": "Ajrumiyya",
        "pages": (1, 22, 23),
        "goal": "Find the two terms of an iḍāfa, and say why the second is in khafḍ and the first has neither al- nor tanwīn.",
        "why": "Bismi llāhi, rabbi l-ʿālamīna, māliki yawmi l-dīni: al-Fātiḥa is built of "
               "iḍāfas. It is how Arabic says “of”, and once you can see the bare first noun "
               "and the khafḍ after it, whole chains of “the … of the … of …” fall into place.",
        "steps": [
            {
                "title": "The second way into khafḍ",
                "matn": ("Ajrumiyya", "مخفوض بالحرف، ومخفوض بالإضافة، وتابع للمخفوض"),
                "en": "In [[idafa]], a noun is annexed to the noun after it, and that second "
                      "noun goes into khafḍ. In ghulāmu zaydin, “Zayd's boy”, the first noun, "
                      "the [[mudaf]], is annexed to the second, the [[mudaf_ilayh]]. Ibn "
                      "Ājurrūm names it as one of three things that put a noun in khafḍ, with a"
                      " particle and with following a word in khafḍ. Lesson 7 met iḍāfa as a "
                      "compound; this is its rule.",
                "examples": [
                    ("114:2:2", "idafa", "Maliki l-nāsi, “King of mankind”: al-nāsi, in khafḍ, "
                                         "is what maliki is annexed to."),
                ],
            },
            {
                "title": "“Of”, “made of”, “in”",
                "matn": ("Ajrumiyya", "وهو على قسمين: ما يقدر باللام، وما يقدر بمن"),
                "en": "An iḍāfa stands for an unspoken particle, and that particle gives it its"
                      " meaning. Ghulāmu zaydin is a boy belonging to Zayd, the sense of li-; "
                      "thawbu khazzin is a garment made of silk, the sense of min. Ibn Ājurrūm "
                      "gives these two; Ibn Hishām adds a third, the sense of fī, “in”: makru "
                      "l-layli, “scheming in the night”.",
                "examples": [
                    ("105:1:7", "idafa", "Aṣḥābi l-fīli, “the companions of the elephant”: "
                                         "aṣḥābi is bare, and al-fīli is in khafḍ.",
                     ("QatrNada", "معنى اللام ك \"غلام زيد\" أو من ك\"خاتم حديد\" أو في ك \"مكر الليل\"")),
                    ("99:7:4", "idafa", "Mithqāla dharratin, “the weight of an atom”: mithqāla "
                                        "has no tanwīn, and dharratin, in khafḍ, completes it."),
                ],
            },
            {
                "title": "No tanwīn, no nūn, no al-",
                "matn": ("QatrNada", "ولا تجامع الإضافة تنوينا ولا نونا تالية للإعراب مطلقا"),
                "en": "The first term gives something up. Iḍāfa, Ibn Hishām says, never goes with "
                      "tanwīn, nor with the nūn that follows an ending: the -āni of the dual, the "
                      "-ūna of the plural. Yadāni, “two hands”, annexed becomes yadā. Nor does the "
                      "first term take al-, apart from a few adjectives he lists.",
                "examples": [
                    ("111:1:2", "dual", "Tabbat yadā abī lahabin, “perish the hands of Abū "
                                        "Lahab”: yadā, a dual, its nūn gone."),
                    ("1:2:3", "def_annexed", "Rabbi l-ʿālamīna: rabbi has neither al- nor tanwīn, "
                                             "and is definite through al-ʿālamīna."),
                ],
            },
            {
                "title": "A chain",
                "matn": None,
                "en": "The second term can itself be annexed. In māliki yawmi l-dīni, “Master of "
                      "the Day of Judgement”, māliki is annexed to yawmi, and yawmi to al-dīni. "
                      "Every term after the first is in khafḍ.",
                "examples": [
                    ("1:4:2", "idafa", "Yawmi: in khafḍ, and annexed in its turn."),
                    ("1:4:3", "idafa", "Al-dīni: the last term, in khafḍ."),
                ],
            },
            {
                "title": "The first term keeps its own state",
                "matn": None,
                "en": "Only the second term is put in khafḍ by the iḍāfa. The first is in "
                      "whatever state its place in the sentence gives it: rafʿ as a mubtadaʾ, naṣb "
                      "after a verb, khafḍ after a particle.",
                "examples": [
                    ("97:3:1", "nom", "Laylatu l-qadri khayrun, “the Night of Decree is better”: "
                                      "laylatu, the mubtadaʾ, in rafʿ."),
                    ("99:7:3", "acc", "Man yaʿmal mithqāla dharratin, “whoever does an atom's "
                                      "weight”: mithqāla, in naṣb after the verb."),
                    ("105:1:6:2", "after_p", "Bi-aṣḥābi l-fīli: aṣḥābi, in khafḍ after bi-."),
                ],
            },
            {
                "title": "Of meaning, and of form",
                "matn": ("QatrNada", "وتسمى معنوية لأنها للتعريف أو التخصيص"),
                "en": "Everything above is iḍāfa “of meaning”, maʿnawiyya, because it makes the"
                      " first term definite or specific. When an adjective is annexed to what "
                      "it governs, as bālighu l-kaʿbati, “reaching the Kaʿba”, Ibn Hishām calls"
                      " the iḍāfa lafẓiyya, “of form”: it is only for lightness, and does not "
                      "make the adjective definite, as lesson 6 said.",
                "examples": [
                    ("111:4:3", "idafa", "Ḥammālata l-ḥaṭabi, “carrier of the firewood”: the "
                                         "second term in khafḍ all the same.",
                     ("QatrNada", "\"حسن الوجه\" وتسمى لفظية لأنها لمجرد التخفيف")),
                ],
            },
        ],
        "how": {"title": "How to read an iḍāfa",
                "steps": [
                    "Find a noun with no al- and no tanwīn, or a dual or plural that has lost "
                    "its nūn.",
                    "The noun right after it is what it is annexed to: it is in khafḍ.",
                    "If that noun is bare too, the chain goes on; every term after the first is"
                    " in khafḍ.",
                    "Give the first term the state of its own place in the sentence.",
                ]},
        "recap": [
            "In iḍāfa a noun is annexed to the noun after it, and that noun is in khafḍ.",
            "The first term gives up al-, tanwīn, and the nūn of a dual or plural.",
            "The first term keeps the state its place gives it; the iḍāfa decides only the "
            "second.",
        ],
        "practice": {"suras": [], "ayas": ["1:4", "97:3", "110:1", "85:4", "104:6", "99:7", "102:5", "91:13",
                                              "105:1", "114:2", "114:3", "111:1"],
                     "mode": "state", "only": "idafa",
                     "ask": "Which state is each highlighted word in? Each is one term of an iḍāfa: "
                            "the second is in khafḍ, the first in the state of its place."},
    },
    {
        "n": 13,
        "slug": "muttasil",
        "title_ar": "الضَّمَائِرُ المُتَّصِلَةُ المَجْرُورَةُ",
        "title_en": "Joined pronouns in khafḍ",
        "book": "QatrNada",
        "pages": (1, 8, 9),
        "goal": "Find a pronoun joined to a noun or a particle, say whose it is, and say why it is in khafḍ.",
        "why": "Dīnukum, rabbihim, ʿalayhim: “your religion”, “their Lord”, “upon them”. Arabic"
               " says “my”, “your” and “their” with a small pronoun joined to the end of a "
               "word, and that ending says who is meant. Misread it and you change whose Lord, "
               "whose religion.",
        "steps": [
            {
                "title": "Three joined pronouns, three states",
                "matn": ("QatrNada", "أو بارز وهو إما متصل ك\"تاء\" \"قمت\" وكاف \"أكرمك\" وهاء \"غلامه\""),
                "en": "A [[muttasil]] pronoun, one joined to the word before it, can stand in "
                      "any of the three states, and Ibn Hishām's three examples show them all. "
                      "The tāʾ of qumtu, “I stood”, is the doer, in rafʿ; the kāf of akramaka, "
                      "“he honoured you”, is the one honoured, in naṣb; the hāʾ of ghulāmuhu, "
                      "“his boy”, is what ghulāmu is annexed to, in khafḍ. This lesson is the "
                      "third.",
                "examples": [
                    ("1:7:3:2", "pron", "Anʿamta, “You blessed”: the -ta is the doer."),
                    ("101:9:1:3", "pron_annexed", "Fa-ummuhu, “his mother”: -hu, what ummu is "
                                                  "annexed to."),
                ],
            },
            {
                "title": "After a noun",
                "matn": ("QatrNada", "والمضاف إلى واحد مما ذكر وهو بحسب ما يضاف إليه، إلا المضاف إلى الضمير فكالعلم"),
                "en": "A pronoun joined to a noun is what the noun is annexed to. In dīnukum, "
                      "“your religion”, dīnu is the [[mudaf]] and -kum the [[mudaf_ilayh]], in "
                      "khafḍ, so dīnu has no tanwīn, as lesson 12 said. It is definite too: a noun "
                      "annexed to a pronoun, Ibn Hishām says, is definite as a proper name is.",
                "examples": [
                    ("109:6:2:2", "pron_annexed", "Dīnukum: -kum, in khafḍ."),
                    ("106:2:1:2", "pron_annexed", "Īlāfihim, “their custom”: -him, in khafḍ."),
                ],
            },
            {
                "title": "After a particle",
                "matn": ("Ajrumiyya", "فأما المخفوض بالحرف فهو: ما يخفض بمن، وإلى، وعن، وعلى"),
                "en": "The particles of khafḍ take a pronoun as they take a noun: lakum, “to you”, "
                      "ʿalayhim, “upon them”, minhu, fīhā. The pronoun is mabnī, so nothing on it "
                      "changes: it stands where a noun in khafḍ would stand.",
                "examples": [
                    ("109:6:1:2", "pron_after_p", "Lakum: -kum after la-."),
                    ("1:7:4:2", "pron_after_p", "ʿAlayhim, “upon them”: -him after ʿalā."),
                ],
            },
            {
                "title": "The forms, by person",
                "matn": None,
                "en": "Here are the joined pronouns of khafḍ as the Qurʾān writes them, by "
                      "person. The speaker: -ī, “my”, and -nā, “our”. The one spoken to: -ka "
                      "and -ki, “your”, to a man and to a woman; -kumā, to two; -kum and "
                      "-kunna, to men and to women. The absent: -hu, “his”; -hā, “her”; -humā, "
                      "of two; -hum and -hunna, of men and of women. After i or y, -hu, -hum "
                      "and -hunna are said -hi, -him and -hinna: bihi, ʿalayhim. The books give"
                      " the rule, not this table; the table is ours.",
                "examples": [
                    ("97:4:6:2", "pron_annexed", "Rabbihim, “their Lord”: -him after the i of "
                                                 "rabbi."),
                    ("111:5:2:2", "pron_annexed", "Jīdihā, “her neck”: -hā."),
                    ("88:25:2:2", "pron_after_p", "Ilaynā, “to Us”: -nā."),
                ],
            },
            {
                "title": "The same pronoun after a verb",
                "matn": None,
                "en": "The same -nā, -ka and -hu come after verbs too, and there they are not in "
                      "khafḍ: in ihdinā, “guide us”, -nā is the one guided, like the kāf of "
                      "akramaka. The practice below asks only the pronouns in khafḍ, after a noun "
                      "or a particle.",
                "examples": [
                    ("1:6:1:2", "pron", "Ihdinā: -nā after a verb."),
                ],
            },
        ],
        "how": {"title": "How to read a joined pronoun",
                "steps": [
                    "Split it off the end of the word: -ī, -nā, -ka, -ki, -kum, -hu, -hā, -hum "
                    "and the rest.",
                    "Name its person: -ī and -nā the speaker, a k- form the one spoken to, an "
                    "h- form someone absent.",
                    "After a noun, or a particle of khafḍ, it is in khafḍ; after a verb it is "
                    "not.",
                    "After an i or a y, read -hi for -hu and -him for -hum.",
                ]},
        "recap": [
            "A joined pronoun on a noun is what the noun is annexed to, so it is in khafḍ.",
            "After a particle of khafḍ it stands where a noun in khafḍ would stand.",
            "The speaker's have -ī or -nā, the one spoken to's a k, the absent's an h.",
        ],
        "practice": {"suras": [], "ayas": ["109:6", "1:7", "111:2", "111:5", "108:2", "106:2", "112:4", "97:4",
                                              "93:11", "101:9", "88:25", "88:26", "99:4", "94:1", "94:2", "94:4",
                                              "20:25", "20:26"],
                     "mode": "attached",
                     "ask": "Who does each highlighted joined pronoun point to: the speaker, the one "
                            "spoken to, or someone absent?"},
    },
    {
        "n": 14,
        "slug": "munada",
        "title_ar": "المُنَادَى",
        "title_en": "Calling: the vocative",
        "book": "Ajrumiyya",
        "pages": (1, 21, 21),
        "goal": "Find the noun called with yā, say which of the five kinds it is, and say whether it is built on ḍamma or in naṣb.",
        "why": "Yā qawmi, yā ādamu, yā banī isrāʾīla: the Qurʾān calls out to its listeners "
               "again and again. Calling a noun changes its ending in a way no other rule does,"
               " and just two outcomes cover every case.",
        "steps": [
            {
                "title": "The one called",
                "matn": ("QatrNada", "المفعول به، وهو ما وقع عليه فعل الفاعل ك \"ضربت زيدا\" ومنه المنادى"),
                "en": "The [[munada]] is the noun called with yā, “O”. Ibn Hishām counts it among "
                      "the objects, the nouns in naṣb, and it is in naṣb in three of its five "
                      "kinds. In the other two it is built on ḍamma.",
                "examples": [
                    ("71:2:2", "voc", "Yā qawmi, “O my people”: called with yā."),
                ],
            },
            {
                "title": "Five kinds",
                "matn": ("Ajrumiyya", "المنادى خمسة أنواع: المفرد العلم، والنكرة المقصودة"),
                "en": "Whatever is called comes out one of two ways: built on ḍamma, or in "
                      "naṣb. Which one depends on its kind, and Ibn Ājurrūm sorts the munādā "
                      "into five: a proper name on its own, yā zaydu; an indefinite noun meant "
                      "for one particular thing, yā rajulu said to a man in front of you; an "
                      "indefinite meant for no one in particular; an annexed noun, yā ʿabda "
                      "llāhi; and a noun like an annexed one, completed by the word after it, "
                      "yā ṭāliʿan jabalan, “O you climbing a mountain”.",
                "examples": [
                    ("20:11:4", "voc_damm", "Nūdiya yā mūsā, “he was called: O Mūsā”: a proper "
                                            "name on its own.",
                     ("QatrNada", "ك \"يا حسنا وجهه\" و \"يا طالعا جبلا\" و \"يا رفيقا بالعباد\"")),
                ],
            },
            {
                "title": "Built on ḍamma",
                "matn": ("Ajrumiyya", "فأما المفرد العلم والنكرة المقصودة فيبنيان على الضم من غير تنوين"),
                "en": "The first two are built on ḍamma, with no tanwīn: yā zaydu, yā rajulu. "
                      "Built, not declined: like the mabnī words of lesson 2, the ending stays. Ibn "
                      "Hishām puts it more widely: such a noun is built on whatever shows its rafʿ, "
                      "so a dual is yā zaydāni and a plural yā zaydūna.",
                "examples": [
                    ("2:35:2", "voc_damm", "Yā ādamu: a proper name, ḍamma, no tanwīn.",
                     ("QatrNada", "والمفرد المعرفة يبنى على ما يرفع به")),
                    ("21:69:2", "voc_damm", "Yā nāru kūnī bardan, “O fire, be cool”: one fire, "
                                            "the one in front of the speaker, so ḍamma."),
                ],
                "note": "Yā ayyuhā l-nāsu, “O people”, is the commonest call in the Qurʾān, but "
                        "neither book treats ayyuhā on these pages, so the practice leaves it out.",
            },
            {
                "title": "The other three: naṣb",
                "matn": ("Ajrumiyya", "والثلاثة الباقية منصوبة لا غير"),
                "en": "The rest are in naṣb: an annexed noun, yā ahla l-kitābi, “O People of the "
                      "Book”; a noun like an annexed one, yā ṭāliʿan jabalan; and an indefinite "
                      "meant for no one, as when a blind man calls out yā rajulan khudh bi-yadī, "
                      "“someone, take my hand!”",
                "examples": [
                    ("2:40:1", "voc_nasb", "Yā banī isrāʾīla, “O Children of Israel”: annexed, so "
                                           "naṣb."),
                    ("36:30:1", "voc_nasb", "Yā ḥasratan ʿalā l-ʿibādi, “alas for the servants”: "
                                            "naṣb, with tanwīn.",
                     ("QatrNada", "أو نكرة غير مقصودة كقول الأعمى: \"يا رجلا خذ بيدي\"")),
                ],
            },
            {
                "title": "Yā qawmi, yā abati",
                "matn": ("QatrNada", "وتقول: \"يا غلام\" بالثلاث وبالياء فتحا وإسكانا وبالألف"),
                "en": "A noun annexed to “my” is in naṣb too, and in calling its -ī is often "
                      "dropped, leaving a kasra: yā qawmi, “O my people”. Ibn Hishām lists the "
                      "ways one may say yā ghulāmī, “O my boy”, and adds yā abati, “O my father”, "
                      "said with fatḥa or with kasra.",
                "examples": [
                    ("71:2:2", "voc_nasb", "Yā qawmi: annexed to an -ī the text does not write, so "
                                           "naṣb, though it ends in kasra."),
                    ("12:4:5", "voc_nasb", "Yā abati, “O my father”: annexed to “my”, so in "
                                           "naṣb, said here with kasra.",
                     ("QatrNada", "ويا أمت، ويا ابن أم، ويا ابن عم\" بفتح وكسر")),
                ],
            },
        ],
        "how": {"title": "How to read a called noun",
                "steps": [
                    "Find the noun right after yā.",
                    "Is it annexed, completed by the word after it, or an indefinite meant for "
                    "no one? Then it is in naṣb.",
                    "Is it a proper name on its own, or an indefinite meant for the one in "
                    "front of you? Then it is built on ḍamma, with no tanwīn.",
                    "A kasra at the end, as in yā qawmi, is usually a dropped “my”: annexed, so"
                    " in naṣb.",
                ]},
        "recap": [
            "The noun called with yā is the munādā.",
            "A name on its own, or one particular person addressed, is built on ḍamma.",
            "An annexed noun, a noun like one, or no one in particular is in naṣb.",
        ],
        "practice": {"suras": [], "ayas": ["20:11", "20:49", "19:12", "3:42", "2:35", "11:44", "21:69", "34:10",
                                              "36:30", "2:40", "71:2", "12:4", "19:28", "2:179", "12:11"],
                     "mode": "vocative",
                     "ask": "Is each highlighted noun, called with yā, built on ḍamma or in naṣb?"},
    },
    {
        "n": 15,
        "slug": "jarr",
        "title_ar": "الجَارُّ وَالمَجْرُورُ",
        "title_en": "A particle and its noun",
        "book": "Ajrumiyya",
        "pages": (1, 22, 23),
        "goal": "Find a noun in khafḍ and say which of the three things put it there: a particle, iḍāfa, or the word it follows.",
        "why": "Bismi llāhi l-raḥmāni l-raḥīmi: three nouns in khafḍ in a row, each for a "
               "different reason. Khafḍ endings are everywhere in the Qurʾān, and knowing what "
               "caused each one tells you how that word hangs on the word before it.",
        "steps": [
            {
                "title": "Three ways into khafḍ",
                "matn": ("Ajrumiyya", "مخفوض بالحرف، ومخفوض بالإضافة، وتابع للمخفوض"),
                "en": "A noun is in khafḍ for one of three reasons: after a particle, as the "
                      "ism of bismi; by iḍāfa, as llāhi in bismi llāhi; or by following a word "
                      "in khafḍ, as al-raḥmāni follows llāhi. Ibn Ājurrūm names these three. "
                      "Lessons 8, 9 and 12 taught the last two. This lesson is the first, and "
                      "its practice asks all three.",
                "examples": [
                    ("1:1:1", "kh_harf", "Bismi: in khafḍ after bi-."),
                    ("1:1:2", "kh_idafa", "Llāhi: in khafḍ, ismi annexed to it."),
                    ("1:1:3", "kh_tabi", "Al-raḥmāni: in khafḍ, an adjective following llāhi."),
                ],
            },
            {
                "title": "The particles",
                "matn": ("Ajrumiyya", "فأما المخفوض بالحرف فهو: ما يخفض بمن، وإلى، وعن، وعلى"),
                "en": "The particles of khafḍ are the ones lesson 1 met, with a few more: min, "
                      "ilā, ʿan, ʿalā, fī, rubba, bi-, ka- and li-; the particles of oath wa-, "
                      "bi- and ta-; the wāw that stands for rubba; and mudh and mundhu, "
                      "“since”. Ibn Ājurrūm lists them all here. The particle with its noun is "
                      "called al-jārr wa-l-majrūr, “what puts in khafḍ and what is put in it”.",
                "examples": [
                    ("97:1:5", "kh_idafa", "Fī laylati l-qadri, “in the Night of Decree”: laylati "
                                           "after fī, and al-qadri annexed to."),
                    ("97:1:4", "kh_harf", "Laylati: in khafḍ after fī."),
                    ("88:17:4", "kh_harf", "Ilā l-ibili, “at the camels”: after ilā."),
                ],
            },
            {
                "title": "Shared particles, and particles for nouns only",
                "matn": ("QatrNada", "يخفض الاسم إما بحرف مشترك"),
                "en": "Most particles of khafḍ take a noun or a pronoun alike, so min gives "
                      "minhu and ʿalā gives ʿalayhim. A few take only a noun that is seen, "
                      "never a pronoun: rubba, mudh, mundhu, ka-, ḥattā, and the wāw and tāʾ of"
                      " oath. That is how Ibn Hishām sorts them.",
                "examples": [
                    ("1:7:4:2", "pron_after_p", "ʿAlayhim, “upon them”: ʿalā is shared, so it "
                                                "takes a pronoun."),
                    ("103:1:1", "kh_harf", "Wa-l-ʿaṣri, “By the time”: the wāw of oath, with a "
                                           "noun.",
                     ("QatrNada", "وهو رب ومذ ومنذ والكاف وحتى وواو القسم وتاؤه")),
                ],
            },
            {
                "title": "The phrase at work",
                "matn": None,
                "en": "A particle and its noun together make a phrase that does a noun's work in "
                      "the sentence. Lesson 10 showed one as a khabar: in lakum dīnukum, “to you "
                      "your religion”, lakum is the khabar, put first.",
                "examples": [
                    ("109:6:1:2", "pron_after_p", "Lakum: la- with its pronoun, the khabar."),
                    ("1:2:2:2", "after_p", "Li-llāhi, in al-ḥamdu li-llāhi: the khabar of "
                                           "al-ḥamdu."),
                ],
            },
        ],
        "how": {"title": "How to say what put a noun in khafḍ",
                "steps": [
                    "Is there a particle of khafḍ right before it, or joined to its front? Then"
                    " the particle.",
                    "Is the word before it a bare noun, with no al- and no tanwīn, that it "
                    "completes? Then iḍāfa.",
                    "Does it describe a word in khafḍ before it, or is it joined to one by wa-?"
                    " Then it follows that word.",
                ]},
        "recap": [
            "A noun is in khafḍ after a particle, by iḍāfa, or by following a word in khafḍ.",
            "Most particles of khafḍ take a pronoun too; a few take only a noun.",
            "A particle with its noun works as one unit, and can be the khabar.",
        ],
        "practice": {"suras": [], "ayas": ["1:1", "1:2", "1:3", "113:1", "113:2", "97:1", "97:3", "105:1", "85:1",
                                              "85:2", "89:1", "89:2", "95:1", "95:3", "88:17", "103:1"],
                     "mode": "khafd",
                     "ask": "Each highlighted noun is in khafḍ. What put it there: a particle, "
                            "iḍāfa, or the word it follows?"},
    },
    {
        "n": 16,
        "slug": "ishara",
        "title_ar": "اسْمُ الإِشَارَةِ",
        "title_en": "Pointing words: this and that",
        "book": "QatrNada",
        "pages": (1, 8, 8),
        "goal": "Find a demonstrative, say what it points at, and say whether it is for something near or far.",
        "why": "Dhālika l-kitābu, “that Book”, opens al-Baqara; wa-hādhā l-baladi l-amīni, “and"
               " this safe land”, is sworn by in al-Tīn. Near and far are built into the word "
               "itself, and a small kāf at its end is all that tells them apart.",
        "steps": [
            {
                "title": "A word that points",
                "matn": ("Ajrumiyya", "والاسم المبهم، نحو: هذا وهذه وهؤلاء، والاسم الذي فيه الألف واللام"),
                "en": "Among the definite, lesson 6 met the [[mubham]], the word that points: "
                      "hādhā, hādhihi, hāʾulāʾi, “this, these”. It is definite because it points "
                      "at one thing in front of the speaker, and like the pronoun it is mabnī.",
                "examples": [
                    ("2:2:1", "dem", "Dhālika l-kitābu, “that Book”: a pointing word, definite,"
                                     " before a noun with al-."),
                    ("106:3:3", "mabni", "Rabba hādhā l-bayti, “the Lord of this House”: hādhā, "
                                         "mabnī."),
                ],
            },
            {
                "title": "One, two, many",
                "matn": ("QatrNada", "ثم الإشارة وهي ذا للمذكر، وذي وذه وتي وته وتا للمؤنث"),
                "en": "The pointing word changes with what it points at. For one masculine "
                      "thing it is dhā. For one feminine, Ibn Hishām lists five forms, dhī, "
                      "dhih, tī, tih and tā; hādhihi in 2:35 is built on dhih. For two it is "
                      "dhāni and tāni, with an alif in rafʿ and a yāʾ in khafḍ and naṣb, as the"
                      " dual of lesson 5. For many, masculine or feminine, it is ulāʾi.",
                "examples": [
                    ("2:35:14", "fem", "Hādhihi l-shajarata, “this tree”: hādhihi, for one "
                                       "feminine."),
                    ("28:27:8", "dual", "Ibnatayya hātayni, “these two daughters of mine”: "
                                        "hātayni, for two, with the yāʾ.",
                     ("QatrNada", "وذان وتان للمثنى بالألف رفعا وبالياء جرا ونصبا، وأولاء لجمعهما")),
                ],
            },
            {
                "title": "Near and far",
                "matn": ("QatrNada", "والبعيد بالكاف مجردة من اللام مطلقا أو مقرونة بها"),
                "en": "For something far, a kāf is added: dhāka, or with a lām before the kāf, "
                      "dhālika. The feminine is tilka, the plural ulāʾika. Ibn Hishām adds that the "
                      "lām never comes in the dual. So a [[mubham]] with a kāf points far, and one "
                      "without points near.",
                "examples": [
                    ("2:2:1", "dem_far", "Dhālika: the lām and the kāf, so far."),
                    ("2:5:1", "dem_far", "Ulāʾika, “those”: far, for many."),
                    ("20:17:2", "dem_far", "Wa-mā tilka bi-yamīnika, “what is that in your right "
                                           "hand”: tilka, far and feminine."),
                ],
            },
            {
                "title": "The hā of attention",
                "matn": ("QatrNada", "وفي الجمع في لغة من مده وفيما تقدمته ها التنبيه"),
                "en": "The hā- in front of hādhā, hādhihi and hāʾulāʾi is hā al-tanbīh, “the hā "
                      "that calls attention”. Where it stands, Ibn Hishām says, the lām of the far "
                      "form does not: one says hādhā and dhālika, but not hā-dhālika.",
                "examples": [
                    ("87:18:2", "dem_near", "Inna hādhā la-fī l-ṣuḥufi l-ūlā, “this is in the "
                                            "former scriptures”: hādhā, near."),
                    ("95:3:1", "dem_near", "Wa-hādhā l-baladi l-amīni, “and this safe land”."),
                ],
            },
        ],
        "how": {"title": "How to read a pointing word",
                "steps": [
                    "Set aside a hā- at the front: it only calls attention.",
                    "Look at the end: a kāf, often with a lām before it, points far; no kāf "
                    "points near.",
                    "Read the middle for what it points at: dhā one masculine, dhih or tī one "
                    "feminine, -āni or -ayni two, ulāʾ many.",
                ]},
        "recap": [
            "A pointing word is definite and mabnī.",
            "Its form changes for one, two or many, and for masculine and feminine.",
            "A kāf at the end points far; without it, near.",
        ],
        "practice": {"suras": [], "ayas": ["2:2", "2:5", "2:35", "106:3", "95:3", "20:17", "2:252", "87:18", "83:17",
                                              "76:22", "98:7", "98:8", "2:16"],
                     "mode": "pointing",
                     "ask": "Does each highlighted word point at something near or something far?"},
    },
    {
        "n": 17,
        "slug": "istifham",
        "title_ar": "الاسْتِفْهَامُ",
        "title_en": "Asking: question words",
        "book": "QatrNada",
        "pages": (1, 4, 18),
        "goal": "Find the word that asks, and say whether it is a particle, like hal, or a noun, like man and kam.",
        "why": "Hal atāka ḥadīthu l-ghāshiyati, “Has the story of the Overwhelming come to "
               "you?” The Qurʾān often asks, and the question word decides what follows: a "
               "particle like hal only asks, while a noun like man or kam also takes a place in"
               " the sentence.",
        "steps": [
            {
                "title": "Asking with a particle",
                "matn": ("QatrNada", "وأما الحرف: فيعرف بأن لا يقبل شيئا من علامات الاسم والفعل، نحو هل وبل"),
                "en": "A question can open with a particle. Hal, “is it that…?”, is Ibn Hishām's "
                      "own example of one: it takes none of the signs of the noun or of the verb. "
                      "The a- of asking, joined to the front of a word, is a particle too.",
                "examples": [
                    ("88:1:1", "ask_harf", "Hal atāka ḥadīthu l-ghāshiyati, “has the story of the "
                                           "Overwhelming come to you?”: hal, a particle."),
                    ("94:1:1:1", "ask_harf", "A-lam nashraḥ laka ṣadraka, “did We not open your "
                                             "breast for you?”: the a-, a particle."),
                ],
            },
            {
                "title": "Man and kam: nouns that keep their sukūn",
                "matn": ("QatrNada", "وكمن وكم في لزوم السكون وهو أصل البناء"),
                "en": "Other words of asking are nouns. Ibn Hishām names man, “who?”, and kam, “how "
                      "many?”, among the mabnī nouns: they keep their sukūn, which he calls the "
                      "root of all building. A noun, so it can do a noun's work in its sentence.",
                "examples": [
                    ("23:112:2", "ask_noun", "Kam labithtum fī l-arḍi ʿadada sinīna, “how many "
                                             "years did you remain on the earth?”: kam, a noun."),
                ],
            },
            {
                "title": "Mā, and mādhā",
                "matn": ("QatrNada", "وذا بعد ما أو من الاستفهاميتين"),
                "en": "Mā, “what?”, is the partner of man: Ibn Hishām pairs them as “the two of"
                      " asking”, and notes that dhā after either of them can be a relative "
                      "noun: mādhā, “what is it that…?”. Lesson 18 takes up the relatives.",
                "examples": [
                    ("101:2:1", "ask_noun", "Mā l-qāriʿatu, “what is the Striking?”: mā, a noun."),
                    ("2:26:24", "ask_noun", "Mādhā arāda llāhu, “what did God mean?”: mā with dhā "
                                            "after it."),
                ],
            },
            {
                "title": "What kam counts",
                "matn": ("QatrNada", "ومنه تمييز كم الاستفهامية نحو \"كم عبدا ملكت؟ \""),
                "en": "The noun that says what kam is counting comes after it in naṣb: kam ʿabdan "
                      "malakta, “how many slaves did you own?”. When a particle of khafḍ comes "
                      "before kam, Ibn Hishām allows that noun khafḍ as well as naṣb.",
                "examples": [
                    ("23:112:6", "acc", "ʿAdada sinīna: what kam counts, in naṣb.",
                     ("QatrNada", "ولك في تمييز الاستفهامية المجرورة بالحرف جر ونصب")),
                ],
            },
            {
                "title": "Ayy takes endings",
                "matn": ("Ajrumiyya", "فالاسم يعرف: بالخفض، والتنوين، ودخول الألف واللام، وحروف الخفض"),
                "en": "Ayy, “which?”, shows it is a noun in the plainest way lesson 1 taught: it "
                      "takes khafḍ after a particle, and rafʿ or naṣb elsewhere, as its place "
                      "requires.",
                "examples": [
                    ("80:18:2", "ask_noun", "Min ayyi shayʾin khalaqahu, “from what thing did He "
                                            "create him?”: ayyi, a noun."),
                    ("80:18:2", "after_p", "Ayyi: after the particle min, so in khafḍ."),
                ],
            },
            {
                "title": "Kayfa, matā, ayna, ayyāna: nouns as well",
                "matn": ("Mughni", "وهو اسم لدخول الجار عليه بلا تأويل في قولهم على كيف تبيع الأحمرين"),
                "en": "Kayfa, “how?”, is a noun too, because a particle of khafḍ can come "
                      "before it, as in ʿalā kayfa tabīʿu. Qaṭr al-Nadā does not say so; Ibn "
                      "Hishām's longer book, Mughnī al-Labīb, does. In the same book he calls "
                      "matā, “when?”, a noun of asking, and counts ayna, “where?”, and ayyāna, "
                      "“when?”, among the nouns of asking.",
                "examples": [
                    ("2:28:1", "ask_noun", "Kayfa takfurūna bi-llāhi, “how can you disbelieve in "
                                           "God?”: kayfa, a noun."),
                    ("2:214:23", "ask_noun", "Matā naṣru llāhi, “when is God's help?”: matā, a noun.",
                     ("Mughni", "اسم استفهام نحو متى نصر الله")),
                    ("81:26:1:2", "ask_noun", "Fa-ayna tadhhabūna, “so where are you going?”: ayna, "
                                              "a noun.",
                     ("Mughni", "فإن وقعت على زمان نحو أيان يبعثون أو مكان نحو فأين تذهبون")),
                    ("51:12:2", "ask_noun", "Yasʾalūna ayyāna yawmu l-dīni, “they ask, when is the "
                                            "Day of Judgement?”: ayyāna, a noun."),
                ],
                "note": "Annā, “how?, from where?”, also asks; Mughnī names it only in another "
                        "scholar's view, so the practice still leaves it out.",
            },
        ],
        "how": {"title": "How to class a question word",
                "steps": [
                    "Hal, or an a- joined to the front? A particle: it only asks.",
                    "Man, mā, mādhā, kam, ayy, kayfa, matā, ayna or ayyāna? A noun.",
                    "To check a noun, look for the noun's signs: ayy takes khafḍ after min, and"
                    " kayfa can follow ʿalā.",
                ]},
        "recap": [
            "A question opens with a particle, hal or a-, or with a noun.",
            "Man, mā, kam and ayy are nouns, and so, in Mughnī, are kayfa, matā, ayna and "
            "ayyāna.",
            "After kam, the thing counted comes in naṣb.",
        ],
        "practice": {"suras": [], "ayas": ["88:1", "76:1", "51:24", "94:1", "95:8", "88:17", "105:1", "23:112",
                                              "20:17", "101:2", "101:3", "82:17", "69:2", "80:18",
                                              "81:26", "51:12", "75:6"],
                     "mode": "asking",
                     "ask": "Is each highlighted word of asking a noun or a particle?"},
    },
    {
        "n": 18,
        "slug": "mawsul",
        "title_ar": "الاسْمُ المَوْصُولُ",
        "title_en": "Relative nouns: alladhī, man and mā",
        "book": "QatrNada",
        "pages": (1, 9, 9),
        "goal": "Find a relative noun and its ṣila, and say whether it has a form of its own for one gender and number, or is shared by all.",
        "why": "Alladhīna anʿamta ʿalayhim, “those whom You have blessed”: al-Fātiḥa asks for "
               "the path of people named only by a relative noun and the sentence after it. "
               "Relatives are how the Qurʾān describes people by what they do, and each one "
               "leans on a sentence to finish it.",
        "steps": [
            {
                "title": "A form for each",
                "matn": ("QatrNada", "ثم الموصول، وهو الذي والتي، واللذان واللتان"),
                "en": "The [[mawsul]], the relative noun, has a form for each gender and "
                      "number: alladhī for one masculine, allatī for one feminine, alladhāni "
                      "and allatāni for two, with an alif in rafʿ and a yāʾ in khafḍ and naṣb; "
                      "alladhīna for men, with the yāʾ always, and al-ulā; allāʾī and allātī "
                      "for women. Ibn Hishām lists them among the definite.",
                "examples": [
                    ("1:7:2", "rel_specific", "Ṣirāṭa lladhīna, “the path of those who”: "
                                              "alladhīna, for men.",
                     ("QatrNada", "ولجمع المذكر الذين بالياء مطلقا والألى، ولجمع المؤنث اللائي واللاتي")),
                    ("89:8:1", "rel_specific", "Allatī lam yukhlaq mithluhā, “the like of which "
                                               "was never created”: allatī, for one feminine."),
                ],
            },
            {
                "title": "Man and mā, shared by all",
                "matn": ("QatrNada", "واللاتي، وبمعنى الجميع من وما وأي"),
                "en": "Three relatives serve for all of them: man, mā and ayy, “with the sense "
                      "of all of them”, as Ibn Hishām says. The same word serves for one or "
                      "many, masculine or feminine. Lesson 17 met mā and man asking; here they "
                      "join a sentence instead.",
                "examples": [
                    ("2:8:3", "rel_shared", "Wa-mina l-nāsi man yaqūlu, “and among the people is "
                                            "one who says”: man."),
                    ("109:2:3", "rel_shared", "Lā aʿbudu mā taʿbudūna, “I do not worship what you "
                                              "worship”: mā."),
                ],
            },
            {
                "title": "The ṣila and its pronoun",
                "matn": ("QatrNada", "وصلة غيرها إما جملة خبرية ذات ضمير طبق للموصول يسمى عائدا"),
                "en": "A relative noun is not complete alone. A [[sila]] follows it: a sentence "
                      "that tells something and holds a pronoun matching the relative, called the "
                      "[[aid]], “the one that returns”. In alladhīna anʿamta ʿalayhim, “those whom "
                      "You blessed”, anʿamta ʿalayhim is the ṣila, and the -him returns to "
                      "alladhīna.",
                "examples": [
                    ("1:7:3", "verb", "Anʿamta: the ṣila begins, a verb and its doer telling "
                                      "something about alladhīna."),
                    ("1:7:4:2", "pron_after_p", "ʿAlayhim: -him, the ʿāʾid."),
                ],
            },
            {
                "title": "When the pronoun is dropped",
                "matn": ("QatrNada", "وقد يحذف نحو {أيهم أشد} ، {وما عملته أيديهم} ، {فاقض ما أنت قاض}"),
                "en": "The ʿāʾid may be left unsaid, and Ibn Hishām's examples come from the "
                      "Qurʾān. In fa-qḍi mā anta qāḍin, “so decree whatever you will decree”, the "
                      "ṣila anta qāḍin has no pronoun for mā: it is understood.",
                "examples": [
                    ("20:72:12", "rel_shared", "Mā anta qāḍin: mā, its ʿāʾid unsaid."),
                ],
            },
            {
                "title": "A phrase as the ṣila",
                "matn": ("QatrNada", "أو ظرف أو جار ومجرور تامان"),
                "en": "The ṣila may also be an adverb, or a particle with its noun, as long as it "
                      "is complete: man fī l-samāwāti, “whoever is in the heavens”.",
                "examples": [
                    ("19:93:3", "rel_shared", "In kullu man fī l-samāwāti wa-l-arḍi, “there is "
                                              "none in the heavens and the earth”: man, its ṣila "
                                              "fī l-samāwāti."),
                ],
            },
        ],
        "how": {"title": "How to read a relative noun",
                "steps": [
                    "Find the relative: alladhī and its family, or man and mā.",
                    "Read the sentence after it, the ṣila: the relative is not complete without"
                    " it.",
                    "Look in the ṣila for the pronoun that points back, the ʿāʾid; it may be "
                    "left unsaid.",
                    "Ask whether the relative has a form for one gender and number, or serves "
                    "them all.",
                ]},
        "recap": [
            "A relative noun is definite, and needs a ṣila to complete it.",
            "Alladhī and its family have a form for each gender and number; man and mā serve "
            "for all.",
            "The ṣila holds a pronoun pointing back to the relative, though it may be unsaid.",
        ],
        "practice": {"suras": [], "ayas": ["1:7", "96:1", "96:4", "96:5", "87:2", "104:2", "107:5", "106:4", "89:8",
                                              "2:8", "109:2", "109:3", "111:2", "19:93", "2:3"],
                     "mode": "relative",
                     "ask": "Does each highlighted relative noun have a form of its own, or is it "
                            "shared by every gender and number?"},
    },
    {
        "n": 19,
        "slug": "wazn",
        "title_ar": "المَادَّةُ وَالوَزْنُ",
        "title_en": "Roots and patterns",
        "book": "Miftah",
        "pages": (1, 26, 36),
        "goal": "Weigh a word against f-ʿ-l, and tell the three patterns of the bare three-letter past verb apart: faʿala, faʿila and faʿula.",
        "why": "If you speak Malay or Indonesian, you already know the root ʿ-l-m: ilmu, alim, "
               "ulama and maklumat all come from it. Arabic builds its words this way, a root "
               "poured into a pattern. Learn to see the two apart and a new word often arrives "
               "with its meaning half known; it is also how Arabic dictionaries, and the Roots "
               "part of this site, are ordered.",
        "steps": [
            {
                "title": "One word, many words",
                "matn": ("Miftah", "وهو أن تصرف الكلمة المفردة فتتولد منها ألفاظ مختلفة"),
                "en": "[[sarf]] is the study of how one word becomes many. Al-Jurjānī defines it "
                      "at the opening of his book: you turn a single word so that different "
                      "words, with different meanings, are born from it. What stays through all "
                      "of them is the [[asl|root]], usually three letters. ʿ-l-m runs through "
                      "al-ʿālamīna, “the worlds”, ʿallama, “He taught”, and yaʿlam, “he knows”: "
                      "the vowels and added letters change, the three letters stay in order.",
                "examples": [
                    ("1:2:4:2", "root:Elm", "Al-ʿālamīna, “the worlds”: ʿ-l-m."),
                    ("96:4:2", "root:Elm", "ʿAllama bi-l-qalami, “He taught by the pen”: ʿ-l-m."),
                    ("96:5:5", "root:Elm", "Mā lam yaʿlam, “what he did not know”: ʿ-l-m."),
                ],
            },
            {
                "title": "The scale: fāʾ, ʿayn, lām",
                "matn": ("Miftah", "وهو أن تقابل حروف الكلمة الثلاثية"),
                "en": "A word is weighed on a [[wazn|scale]] made of the letters of faʿala, “he "
                      "did”. Its first root letter is set against the fāʾ, the second against the "
                      "ʿayn, the third against the lām. Mālik is on the pattern fāʿil: m stands "
                      "where f stands, l where ʿ stands, k where l stands. A four-letter root "
                      "repeats the lām: daḥraja, “he rolled”, is faʿlala.",
                "examples": [
                    ("1:4:1", "wazn:fāʿil", "Māliki yawmi l-dīni, “Master of the Day of "
                                            "Judgement”: mālik, on fāʿil."),
                    ("105:1:4", "wazn:faʿala", "Kayfa faʿala rabbuka, “how your Lord dealt”: "
                                               "faʿala, the scale itself."),
                ],
            },
            {
                "title": "Added letters weigh themselves",
                "matn": ("Miftah", "فنقول: ضرب على وزن \"فعل \" وبنائه ووزانه، ودحرج مثال"),
                "en": "A letter that is not of the root goes into the pattern just as it is. "
                      "Al-Jurjānī weighs ḍaraba as faʿala, and akhraja, “he brought out”, as "
                      "afʿala: the root is kh-r-j, and the alif in front is added, so it stays an "
                      "alif on the scale. In the same way al-akram, “the most generous”, is "
                      "afʿal, its alif added; and maghḍūb, “angered”, is mafʿūl, its m and its ū "
                      "added around gh-ḍ-b.",
                "examples": [
                    ("96:3:3", "wazn:afʿal", "Wa-rabbuka l-akramu, “and your Lord is the Most "
                                             "Generous”: akram, on afʿal."),
                    ("1:7:6", "wazn:mafʿūl", "Ghayri l-maghḍūbi ʿalayhim, “not of those who are "
                                             "angered against”: maghḍūb, on mafʿūl."),
                ],
            },
            {
                "title": "Three patterns for the three-letter past",
                "matn": ("Miftah", "فالثلاثي ثلاثة أبنية: فعل، وفعل، وفعل"),
                "en": "The bare three-letter past verb, the [[mujarrad]], comes on one of three "
                      "patterns, and a single vowel tells them apart: the vowel on the ʿayn, the "
                      "middle root letter. Faʿala has fatḥa there, faʿila kasra, faʿula ḍamma. "
                      "Our unvowelled copy of al-Jurjānī shows why the vowel is everything: his "
                      "list reads فعل، وفعل، وفعل, three words that look the same. An ending for "
                      "the doer (-at, -tu, -ū) comes after the pattern and does not change it.",
                "examples": [
                    ("105:1:4", "wazn:faʿala", "Faʿala, “he did”: fatḥa on the ʿayn."),
                    ("75:7:2", "wazn:faʿila", "Fa-idhā bariqa l-baṣaru, “when the sight is "
                                              "dazzled”: the root is b-r-q, and the r, at the "
                                              "ʿayn, has kasra, so bariqa is faʿila."),
                    ("61:3:1", "wazn:faʿula", "Kabura maqtan ʿinda llāhi, “it is greatly hateful "
                                              "to God”: the root is k-b-r, and the b, at the "
                                              "ʿayn, has ḍamma, so kabura is faʿula."),
                ],
                "note": "A verb whose root has a weak or a doubled letter, like qāla, ramā or "
                        "radda, does not show the vowel on its ʿayn. Those come in their own "
                        "lessons, so the practice leaves them out, along with the passive.",
            },
        ],
        "how": {"title": "How to weigh a past verb",
                "steps": [
                    "Take off what is not the verb: a fa- or wa- in front, and an ending for the "
                    "doer behind, such as -at, -tu, -ū or -nā.",
                    "Find the three root letters and set them against f, ʿ and l.",
                    "Read the vowel on the middle one, the letter at the ʿayn: fatḥa is faʿala, "
                    "kasra is faʿila, ḍamma is faʿula.",
                    "If the middle letter is a long ā, or the last two are one doubled letter, "
                    "the vowel cannot be seen: such verbs wait for their own lesson.",
                ]},
        "recap": [
            "Many words grow from one root, usually of three letters, that stays through all "
            "of them.",
            "A pattern weighs a word against f-ʿ-l; a letter that is not of the root stands in it "
            "as it is.",
            "The bare past verb is faʿala, faʿila or faʿula, and only the vowel on the middle "
            "root letter tells which.",
        ],
        "practice": {"suras": [], "ayas": ["105:1", "96:1", "96:2", "111:2", "95:4", "87:2", "75:7", "92:8", "81:14",
                                          "82:5", "26:80", "37:12", "101:6", "25:76", "23:102", "61:3"],
                     "mode": "bab",
                     "ask": "Is each highlighted past verb on faʿala, faʿila or faʿula?"},
    },
    {
        "n": 20,
        "slug": "madi",
        "title_ar": "الفِعْلُ المَاضِي",
        "title_en": "The past verb",
        "book": "Miftah",
        "pages": (1, 53, 56),
        "goal": "Know a past verb by its meaning and its sign, and read what its end is built on: "
                "fatḥa, ḍamma before -ū, or sukūn before a doer's -tu, -ta or -nā.",
        "why": "Much of the Qurʾān tells what was done, and it tells it with the past verb: khalaqa, "
               "“He created”, in the first āyāt revealed, and āmanū wa-ʿamilū l-ṣāliḥāti, “those "
               "who believed and did good deeds”, in al-ʿAṣr and many times after. Once you can see "
               "a past verb and the doer joined to its end, you can tell who did what in āyāt you "
               "already recite.",
        "steps": [
            {
                "title": "A verb for a time before now",
                "matn": ("Miftah", "فالماضي:ما دل على زمان قبل زمان إخبارك"),
                "en": "A [[fil|verb]] tells of an event and a time. Al-Jurjānī defines the [[madi|past "
                      "verb]] by its time: it points to a time before the time you tell of it. "
                      "Khalaqa, “He created”, and faʿala, “He did”, are past. Naʿbudu, “we "
                      "worship”, is not: it is the present verb, for now and what is to come, and "
                      "it has its own lesson.",
                "examples": [
                    ("96:2:1", "perf", "Khalaqa l-insāna min ʿalaqin, “He created man from a "
                                       "clinging clot”: khalaqa, past.",
                     ("Miftah", "الفعل ما دل على الحدث مع أحد الأزمنة")),
                    ("105:1:4", "perf", "A-lam tara kayfa faʿala rabbuka, “have you not seen how "
                                        "your Lord dealt”: faʿala, past."),
                    ("1:5:2", "impf", "Iyyāka naʿbudu, “You alone we worship”: naʿbudu, present, "
                                      "not past."),
                ],
            },
            {
                "title": "Its sign: a silent -t",
                "matn": ("QatrNada", "ماض: ويعرف بتاء التأنيث الساكنة"),
                "en": "Ibn Hishām gives the past verb a sign you met in lesson 1: it takes the -t of "
                      "the feminine, with no vowel on it, when its doer is female. Tabbat yadā abī "
                      "lahabin, “perish the hands of Abū Lahab”: yad, “hand”, is feminine, so the "
                      "verb takes -t. This -t is a sign, not a pronoun; the doer still comes after "
                      "it.",
                "examples": [
                    ("111:1:1", "fem_verb", "Tabbat, “perish”: its doer, yadā, “the two hands”, is "
                                            "feminine."),
                    ("101:6:3", "fem_verb", "Fa-ammā man thaqulat mawāzīnuhu, “as for him whose "
                                            "scales are heavy”: thaqulat, its doer mawāzīn, "
                                            "“scales”."),
                ],
            },
            {
                "title": "Built on fatḥa",
                "matn": ("Miftah", "وهو مبني على الفتح، كفعل، ما لم يتصل به ضمير جماعة الرجال"),
                "en": "The past verb is [[mabni]]: its end does not change with the words around "
                      "it. Al-Jurjānī says it is built on fatḥa, like faʿala, unless the pronoun of "
                      "a group of men is joined to it. So khalaqa ends in -a, and keeps it when "
                      "something else is joined after: the -t of a woman in tabbat, or a pronoun "
                      "for the one it was done to, as in aṭʿamahum, “He fed them”.",
                "examples": [
                    ("96:2:1", "madi_fatha", "Khalaqa, “He created”: fatḥa on the qāf."),
                    ("111:1:1", "madi_fatha", "Tabbat: fatḥa on the bāʾ, then the silent -t."),
                    ("106:4:2", "madi_fatha", "Alladhī aṭʿamahum min jūʿin, “who fed them against "
                                              "hunger”: -hum is who was fed, and the fatḥa "
                                              "stays."),
                ],
            },
            {
                "title": "Ḍamma before -ū, sukūn before -tu",
                "matn": ("Miftah", "فإن اتصل يضم الآخر، نحو: ضربوا، كما يسكن ذلك بالضمائر التي في "
                                   "نحو: ضربن وضربت"),
                "en": "Joined to -ū, the wāw of a group of men, the end takes ḍamma: ḍarabū, "
                      "“they struck”. Joined to a doer's pronoun that carries a vowel, -tu, -ta, "
                      "-nā, -tum or -na, it falls silent, with sukūn: ḍarabtu, “I struck”, "
                      "ḍarabna, “they (women) struck”. Ibn Hishām says the same, and names the "
                      "second kind the moving pronoun of rafʿ, because the doer is in rafʿ.",
                "examples": [
                    ("103:3:3", "madi_damma", "Illā lladhīna āmanū, “except those who believed”: "
                                              "ḍamma on the nūn, before -ū."),
                    ("1:7:3", "madi_sukun", "Anʿamta ʿalayhim, “You have blessed”: sukūn on the "
                                            "mīm, before -ta, “You”.",
                     ("QatrNada", "إلا مع واو الجماعة فيضم ك\"ضربوا\"، والضمير المرفوع المتحرك "
                                  "فيسكن ك\"ضربت\"")),
                    ("97:1:2", "madi_sukun", "Innā anzalnāhu, “We sent it down”: sukūn on the lām "
                                             "before -nā, “We”; -hu after it is what was sent "
                                             "down."),
                    ("95:4:2", "madi_sukun",
                     "Laqad khalaqnā l-insāna, “We created man”: khalaqnā. Here the books differ. "
                     "Ibn Ājurrūm says only that the past verb always ends in -a; al-Jurjānī and "
                     "Ibn Hishām name these two exceptions. The practice follows them, because "
                     "the Qurʾān's spelling shows the ḍamma and the sukūn.",
                     ("Ajrumiyya", "فالماضي: مفتوح الآخر أبدا. والأمر: مجزوم أبدا")),
                ],
                "note": "A verb whose last root letter is wāw or yāʾ, like hadā, “He guided”, ends in "
                        "a long ā, and its fatḥa cannot be seen. Those verbs have their own lesson, "
                        "so the practice leaves them out.",
            },
            {
                "title": "Built for its doer",
                "matn": ("Miftah", "والمبني للفاعل: ما فتح أوله، كخرج"),
                "en": "Every verb in this lesson is active: built for its doer, the one who did "
                      "it. Al-Jurjānī's mark for this is the first letter, open with fatḥa, as "
                      "in kharaja, “he went out”, and khalaqa. Ibn Ājurrūm describes the other "
                      "kind, whose doer is not named: its first letter takes ḍamma, as in "
                      "kutiba, “it was prescribed”. That is the passive, and it has its own "
                      "lesson.",
                "examples": [
                    ("96:2:1", "active", "Khalaqa: fatḥa on the khāʾ. Who created is known: "
                                         "rabbika, “your Lord”, in the āya before."),
                    ("2:183:4", "passive", "Kutiba ʿalaykumu l-ṣiyāmu, “fasting is prescribed for "
                                           "you”: ḍamma on the kāf, and who prescribed it is not "
                                           "said.",
                     ("Ajrumiyya", "فإن كان الفعل ماضيا: ضم أوله وكسر ما قبل آخره")),
                ],
            },
        ],
        "how": {"title": "How to read a past verb's end",
                "steps": [
                    "Is it a past verb? It tells of something already done, and it would take a "
                    "silent -t for a woman.",
                    "Take off a fa- or wa- in front. Find the verb's last root letter, before "
                    "anything joined after it.",
                    "Look at what is joined after it. -ū: that letter takes ḍamma. A doer's -tu, "
                    "-ta, -nā, -tum or -na: sukūn. Anything else, or nothing: fatḥa.",
                    "A pronoun for the one it was done to, like -hu or -hum, does not change it: "
                    "aṭʿamahum keeps its fatḥa.",
                ]},
        "recap": [
            "The past verb tells of an event in a time before you speak of it, and it takes a "
            "silent -t when its doer is female.",
            "It is mabnī, built on fatḥa; before -ū it takes ḍamma, and before a doer's -tu, -ta "
            "or -nā it takes sukūn.",
            "Built for its doer, it opens with fatḥa; when the doer is not named, it opens with "
            "ḍamma.",
        ],
        "practice": {"suras": [], "ayas": ["105:1", "111:1", "106:4", "101:6", "103:3", "85:10", "83:29",
                                          "1:7", "97:1", "94:4", "95:4", "109:4", "102:2"],
                     "mode": "madi",
                     "ask": "What is each highlighted past verb built on: fatḥa, ḍamma or sukūn?"},
    },
    {
        "n": 21,
        "slug": "fail",
        "title_ar": "الفَاعِلُ مَعَ المَاضِي وَالنَّفْيُ",
        "title_en": "The doer of the past verb, and its negation",
        "book": "Ajrumiyya",
        "pages": (1, 11, 11),
        "goal": "Find the doer of a past verb, whether it is named after the verb, joined to its end "
                "or hidden in it; say whose it is; and read a past made negative by mā or by lam.",
        "why": "Anʿamta in al-Fātiḥa, ʿabadtum in al-Kāfirūn, aʿṭaynāka in al-Kawthar: in each, "
               "who did it is in the last letters of the verb itself. Read them and you know "
               "whether God, the Prophet or the listener is meant, before any other word of the "
               "āya. And mā aghnā ʿanhu māluhu in al-Masad shows how the same verb is denied.",
        "steps": [
            {
                "title": "The doer",
                "matn": ("Ajrumiyya", "الفاعل هو: الاسم المرفوع المذكور قبله فعله"),
                "en": "Ibn Ājurrūm defines the [[faail|doer]], the fāʿil: a noun in rafʿ whose "
                      "verb is mentioned before it. Idhā jāʾa naṣru llāhi, “when the help of God "
                      "comes”: jāʾa is the verb, naṣru the doer, in rafʿ with ḍamma. The verb "
                      "comes first; the doer follows.",
                "examples": [
                    ("110:1:3", "doer", "Naṣru llāhi, “the help of God”: the doer of jāʾa, "
                                        "in rafʿ."),
                    ("105:1:5", "doer", "Kayfa faʿala rabbuka, “how your Lord dealt”: rabbu, "
                                        "the doer of faʿala."),
                ],
            },
            {
                "title": "Twelve doers joined to the verb",
                "matn": ("Ajrumiyya", "والمضمر اثنا عشر، نحو قولك: \"ضربت، وضربنا، وضربت، وضربت، "
                                      "وضربتما، وضربتم، وضربتن، وضرب، وضربت، وضربا، وضربوا، "
                                      "وضربن\""),
                "en": "The doer can also be a pronoun, and then it is part of the verb. Ibn "
                      "Ājurrūm lists twelve, all on ḍaraba, “he struck”. For the speaker: ḍarabtu, "
                      "“I”, and ḍarabnā, “we”. For the one spoken to: ḍarabta to a man, ḍarabti to "
                      "a woman, ḍarabtumā to two, ḍarabtum to men, ḍarabtunna to women. For "
                      "someone absent: ḍaraba, “he”, ḍarabat, “she”, ḍarabā, “they two”, ḍarabū, "
                      "“they”, men, and ḍarabna, “they”, women. Unvowelled, the first and third "
                      "to fifth all look alike, ضربت; only the vowel tells them apart.",
                "examples": [
                    ("89:24:3", "by_speaker", "Yā laytanī qaddamtu, “if only I had sent ahead”: "
                                              "-tu, “I”."),
                    ("95:4:2", "by_speaker", "Laqad khalaqnā l-insāna, “We created man”: -nā, "
                                             "“We”."),
                    ("1:7:3", "by_addressee", "Anʿamta ʿalayhim, “You have blessed”: -ta, “You”."),
                    ("109:4:5", "by_addressee", "Mā ʿabadtum, “what you worshipped”: -tum, “you”, "
                                                "men."),
                    ("103:3:3", "by_absent", "Alladhīna āmanū, “those who believed”: -ū, "
                                             "“they”."),
                ],
            },
            {
                "title": "The doer you cannot see",
                "matn": ("QatrNada", "وهو إما مستتر كالمقدر وجوبا في نحو \"أقوم\" و \"تقوم\""),
                "en": "In ḍaraba and ḍarabat nothing is written for the doer, yet Ibn Ājurrūm "
                      "counts them among the twelve: the doer is there, unseen. Ibn Hishām calls "
                      "such a pronoun [[mustatir]], hidden; his examples are present verbs, aqūmu "
                      "and taqūmu. In Alladhī khalaqa, “who created”, the doer of khalaqa is "
                      "hidden in it, “He”. A -t on the verb, as in tabbat, is only the sign of a "
                      "feminine doer, not the doer.",
                "examples": [
                    ("96:2:1", "by_absent", "Khalaqa l-insāna, “He created man”: the doer is "
                                            "hidden, “He”."),
                    ("111:2:6", "by_absent", "Wa-mā kasaba, “and what he earned”: hidden, "
                                             "“he”, Abū Lahab."),
                ],
            },
            {
                "title": "The verb stays single before its doer",
                "matn": ("QatrNada", "ولا تلحقه علامة تثنية ولا جمع، بل يقال \"قام رجلان، ورجال، "
                                     "ونساء\" كما يقال \"قام رجل\""),
                "en": "When the doer is named after the verb, the verb takes no sign of two or of "
                      "many. Ibn Hishām: you say qāma rajulāni, “two men stood”, and qāma rijālun, "
                      "“men stood”, as you say qāma rajulun. So qad aflaḥa l-muʾminūna, “the "
                      "believers have succeeded”: many believers, one aflaḥa. The verb still "
                      "takes the silent -t of lesson 20 for a feminine doer, and with a plural "
                      "doer Ibn Hishām allows it or not.",
                "examples": [
                    ("23:1:3", "doer", "Qad aflaḥa l-muʾminūna: al-muʾminūna, plural, is the doer "
                                       "of a singular aflaḥa."),
                    ("49:14:1", "fem_verb", "Qālati l-aʿrābu, “the Bedouin said”: a plural doer, "
                                            "and qālat takes the -t. This is Ibn Hishām's own "
                                            "example.",
                     ("QatrNada", "وفي الجمع نحو {قالت الأعراب}")),
                ],
            },
            {
                "title": "Denying the past: mā and lam",
                "matn": ("Mughni", "لم حرف جزم لنفي المضارع وقلبه ماضيا نحو"),
                "en": "There are two ways to say something was not done. Mā before the past verb: "
                      "mā aghnā ʿanhu māluhu, “his wealth did not avail him”. Ibn Hishām says that "
                      "mā, before a verb, does not govern it, so the past verb is unchanged. Or "
                      "[[lam]] before the present verb: it puts the verb in jazm and turns its "
                      "time to the past. His example is from al-Ikhlāṣ: lam yalid wa-lam yūlad, "
                      "“He did not beget, nor was He begotten”.",
                "examples": [
                    ("111:2:1", "neg", "Mā aghnā ʿanhu māluhu: mā denies, and aghnā keeps its "
                                       "form.",
                     ("Mughni", "وإن دخلت على الفعلية لم تعمل نحو")),
                    ("111:2:4", "nom", "Māluhu, “his wealth”: in rafʿ, the doer of aghnā, with "
                                       "ʿanhu, “him”, between them."),
                    ("112:3:2", "jus", "Lam yalid, “He did not beget”: a present verb in jazm "
                                       "after lam, telling of the past."),
                ],
            },
        ],
        "how": {"title": "How to find a past verb's doer",
                "steps": [
                    "Find the past verb, and set aside a fa-, wa- or mā in front of it.",
                    "Look at its end. -tu or -nā after a silent letter: the speaker. -ta, -ti, "
                    "-tumā, -tum or -tunna: the one spoken to.",
                    "-ū, -ā or -na: someone absent, joined to the verb.",
                    "Nothing joined? Look after the verb for a noun in rafʿ: that is the doer. If "
                    "there is none, the doer is hidden in the verb, “he” or “she”.",
                ]},
        "recap": [
            "The doer is a noun in rafʿ whose verb comes before it, or a pronoun joined to the "
            "verb, or a pronoun hidden in it.",
            "The joined doers say whose: -tu and -nā the speaker, -ta and its kin the one spoken "
            "to, -ū, -ā and -na someone absent.",
            "Before a named doer the verb stays single. Mā denies the past verb and leaves it as "
            "it is; lam puts the present verb in jazm and makes it past.",
        ],
        "practice": {"suras": [], "ayas": ["95:4", "97:1", "108:1", "89:24", "94:4", "1:7", "102:2",
                                          "109:4", "110:2", "107:1", "94:7", "111:1", "111:2",
                                          "110:1", "105:1"],
                     "mode": "doer",
                     "ask": "Whose is the doer of each highlighted past verb: the speaker, the one "
                            "spoken to, or someone absent?"},
    },
    {
        "n": 22,
        "slug": "jumla-filiyya",
        "title_ar": "الجُمْلَةُ الفِعْلِيَّةُ",
        "title_en": "The verbal sentence",
        "book": "Ajrumiyya",
        "pages": (1, 11, 11),
        "goal": "Tell a verbal sentence from a nominal one by its first word, and say whether a noun "
                "in rafʿ is the doer of a verb or the mubtadaʾ of its sentence.",
        "why": "Idhā jāʾa naṣru llāhi in al-Naṣr opens with its verb; al-raḥmānu, then ʿallama "
               "l-qurʾāna, in al-Raḥmān opens with a noun. Both hold a verb and a noun in rafʿ, yet "
               "they are two kinds of sentence, and the noun does a different job in each. Seeing "
               "which is the first step in reading any āya that has a verb in it.",
        "steps": [
            {
                "title": "Named by its first word",
                "matn": ("Mughni", "والفعلية هي التي صدرها فعل كقام زيد"),
                "en": "Ibn Hishām names a sentence by the word at its head. If it is a verb, the "
                      "sentence is [[jumla_filiyya|verbal]]: qāma zaydun, “Zayd stood”. If it is "
                      "a noun, it is [[jumla_ismiyya|nominal]], like zaydun qāʾimun, “Zayd is "
                      "standing”, the sentence of lesson 10.",
                "examples": [
                    ("111:1", "verbal", "Tabbat yadā abī lahabin wa-tabba: its head is the verb "
                                        "tabbat. A verbal sentence."),
                    ("112:2", "nominal", "Allāhu l-ṣamadu, “God, the Eternal”: two nouns, no "
                                         "verb. A nominal sentence.",
                     ("Mughni", "فالاسمية هي التي صدرها اسم كزيد قائم")),
                ],
            },
            {
                "title": "The verb, then its doer",
                "matn": ("Ajrumiyya", "وهو على قسمين: ظاهر , ومضمر. فالظاهر نحو قولك: قام زيد"),
                "en": "In a verbal sentence the verb comes first and its doer after it. Ibn "
                      "Ājurrūm's first example of a named doer is the same qāma zaydun: the verb, "
                      "then zaydun in rafʿ. When the doer is a pronoun, joined or hidden as in "
                      "lesson 21, the verb carries its own doer: khalaqa, “He created”.",
                "examples": [
                    ("110:1:3", "doer", "Idhā jāʾa naṣru llāhi, “when the help of God comes”: "
                                        "jāʾa, then its doer naṣru."),
                    ("99:2:2", "doer", "Wa-akhrajati l-arḍu athqālahā, “and the earth brings "
                                       "out its burdens”: al-arḍu, the doer of akhrajat."),
                    ("89:22:2", "doer", "Wa-jāʾa rabbuka, “and your Lord comes”: rabbu, the "
                                        "doer of jāʾa."),
                ],
            },
            {
                "title": "A particle in front does not count",
                "matn": ("Mughni", "مرادنا بصدر الجملة المسند أو المسند إليه فلا عبرة بما تقدم "
                                   "عليهما من الحروف"),
                "en": "Ibn Hishām adds that a particle before the head does not count: qad qāma "
                      "zaydun, “Zayd has stood”, is still a verbal sentence. Look past qad, lam, "
                      "fa- or wa- to the first verb or noun.",
                "examples": [
                    ("23:1:3", "doer", "Qad aflaḥa l-muʾminūna: qad is a particle, so the head is "
                                       "aflaḥa, and al-muʾminūna is its doer."),
                    ("99:3:2", "doer", "Wa-qāla l-insānu, “and man says”: past the wa-, the head "
                                       "is qāla; al-insānu is its doer."),
                ],
            },
            {
                "title": "A noun first: the sentence is nominal",
                "matn": ("QatrNada", "ك\"قام زيد\" و \"مات عمرو\". ولا يتأخر عامله عنه"),
                "en": "Ibn Hishām says the doer's verb never comes after it. So when a noun in "
                      "rafʿ opens the sentence and a verb follows, the noun is not that verb's "
                      "doer. In al-raḥmānu ʿallama l-qurʾāna, “the Most Merciful taught the "
                      "Qurʾān”, al-raḥmānu is the [[mubtada]], as in lesson 10. ʿAllama has its "
                      "own doer hidden in it, “He”, and the verb with its doer is the khabar.",
                "examples": [
                    ("55:1:1", "mubtada", "Al-raḥmānu: it opens the sentence, so it is the "
                                          "mubtadaʾ."),
                    ("55:2:1", "by_absent", "ʿAllama l-qurʾāna: its doer is hidden, “He”. Ibn "
                                            "Ājurrūm counts a verb with its doer among the kinds "
                                            "of khabar.",
                     ("Ajrumiyya", "وغير المفرد أربعة أشياء: الجار والمجرور، والظرف، والفعل مع "
                                   "فاعله")),
                    ("20:5:1", "mubtada", "Al-raḥmānu ʿalā l-ʿarshi stawā, “the Most Merciful "
                                          "rose over the Throne”: again a noun first, then the "
                                          "verb."),
                ],
            },
            {
                "title": "The doer can come later",
                "matn": ("QatrNada", "والأصل أن يلي عامله. وقد يتأخر جوازا نحو {ولقد جاء آل فرعون "
                                     "النذر}"),
                "en": "The doer usually comes straight after its verb, but Ibn Hishām allows it to "
                      "come after the one the verb acts on: wa-laqad jāʾa āla firʿawna l-nudhuru, "
                      "“and the warnings came to the people of Pharaoh”. Āla is in naṣb, the one "
                      "reached; al-nudhuru is in rafʿ, the doer. In wa-idhi btalā ibrāhīma "
                      "rabbuhu, “and when his Lord tested Ibrāhīm”, he says the doer must come "
                      "later. Read the endings, not only the order.",
                "examples": [
                    ("54:41:5", "nom", "Al-nudhuru, “the warnings”: in rafʿ, the doer, after "
                                       "āla."),
                    ("2:124:3", "acc", "Ibrāhīma: in naṣb, the one tested."),
                    ("2:124:4", "nom", "Rabbuhu, “his Lord”: in rafʿ, the doer, after ibrāhīma.",
                     ("QatrNada", "ووجوبا نحو {وإذ ابتلى إبراهيم ربه}")),
                ],
                "note": "The practice asks only about a noun right after its verb or at the head of "
                        "its sentence. A doer that comes later, like these two, is left out, and so "
                        "is a noun after kāna or after a passive verb: both have their own lessons.",
            },
        ],
        "how": {"title": "How to tell the doer from the mubtadaʾ",
                "steps": [
                    "Find the head of the sentence: look past a particle such as qad, lam, fa- or "
                    "wa- to the first verb or noun.",
                    "A verb at the head: the sentence is verbal. Its doer is the noun in rafʿ after "
                    "it, or a pronoun joined to it or hidden in it.",
                    "A noun in rafʿ at the head: the sentence is nominal, and that noun is the "
                    "mubtadaʾ, even if a verb comes after it.",
                    "A noun in rafʿ further on: read the endings, since a doer can follow the one "
                    "the verb acts on.",
                ]},
        "recap": [
            "A sentence is named by its head: verbal if a verb, nominal if a noun. A particle in "
            "front does not count.",
            "In a verbal sentence the doer comes after its verb, usually straight after, or is "
            "joined to it or hidden in it.",
            "A noun in rafʿ at the head is the mubtadaʾ, even when a verb follows: the doer never "
            "comes before its verb.",
        ],
        "practice": {"suras": [], "ayas": ["110:1", "105:1", "23:1", "99:2", "75:7", "89:22", "99:3",
                                          "2:255", "112:2", "1:2", "97:3", "55:1", "20:5", "13:2",
                                          "2:2"],
                     "mode": "rafi",
                     "ask": "Is each highlighted noun in rafʿ the doer of a verb, or the mubtadaʾ "
                            "of its sentence?"},
    },
]

# ----------------------------------------------------------------------------- curriculum
# The order of topics follows the IQL Foundation's "Fundamentals of Arabic Grammar and
# Morphology" (iqlfoundation.com), itself drawn from ʿArabī kā Muʿallim by Mawlawī ʿAbd al-Sattār
# Khān. That page names the topics only, in English and Urdu; the details and examples here
# are not theirs. Each topic rests on the classical matn that teaches it - al-Ājurrūmiyya,
# Qaṭr al-Nadā, or al-Jurjānī's al-Miftāḥ for the ṣarf - and each example is a word of the
# Qurʾān whose claim the corpus bears out, checked by build_learn.check() like a lesson's.
# `lessons` names the written lessons that teach the topic; the rest are being written.
Topic = collections.namedtuple("Topic", "en ar matn examples lessons")

CURRICULUM = [
    Topic("Word", "الكلمة", None, [], (1,)),
    Topic("Declension", "الإعراب", None, [], (2, 3)),
    Topic("Gender", "المذكر والمؤنث", ("QatrNada", "من التذكير والتأنيث، وواحد من الإفراد وفرعيه"), [("111:4:1", "fem"), ("111:5:3", "masc")], (4,)),
    Topic("Number", "المفرد والمثنى والجمع", ("Ajrumiyya", "والذي يعرب بالحروف أربعة أنواع: التثنية، وجمع المذكر السالم"), [("103:2:2", "single"), ("111:1:2", "dual"), ("109:1:3", "plural")], (5,)),
    Topic("Kind", "النكرة والمعرفة", ("Ajrumiyya", "والنكرة: كل اسم شائع في جنسه لا يختص به واحد دون آخر"), [("112:1:4", "indef"), ("112:2:2", "def")], (6,)),
    Topic("Introduction to Compounds", "المركبات", ("QatrNada", "والكلام: لفظ مفيد. وأقل ائتلافه من اسمين"), [("112:2", "nominal")], (7,)),
    Topic("Conjunctival Compound", "المركب العطفي", ("Ajrumiyya", "فإن عطفت بها على مرفوع رفعت"), [("55:5:2", "atf")], (8,)),
    Topic("Adjectival Compound", "المركب التوصيفي", ("Ajrumiyya", "النعت: تابع للمنعوت في رفعه، ونصبه، وخفضه، وتعريفه، وتنكيره"), [("1:6:3", "naat")], (9,)),
    Topic("Nominal Sentence", "الجملة الاسمية", ("Ajrumiyya", "المبتدأ: هو الاسم المرفوع العاري عن العوامل اللفظية"), [("112:2", "nominal"), ("1:2:1", "nom")], (10,)),
    Topic("Detached Nominal Pronouns", "الضمائر المنفصلة المرفوعة", ("Ajrumiyya", "أنا، ونحن، وأنت، وأنت، وأنتما، وأنتم، وأنتن، وهو، وهي، وهما، وهم، وهن"), [("109:4:2", "pron_free"), ("109:3:2", "pron_free")], (11,)),
    Topic("Additive Compound", "المركب الإضافي", ("Ajrumiyya", "وأما ما يخفض بالإضافة , فنحو قولك: \"غلام زيد\""), [("1:4:2", "idafa")], (12,)),
    Topic("Attached Genitive Pronouns", "الضمائر المتصلة المجرورة", ("QatrNada", "أو بارز وهو إما متصل ك\"تاء\" \"قمت\" وكاف \"أكرمك\" وهاء \"غلامه\""), [("109:6:2", "pron_suffix")], (13,)),
    Topic("The Vocative", "حروف النداء", ("Ajrumiyya", "المنادى خمسة أنواع: المفرد العلم، والنكرة المقصودة"), [("109:1:2", "voc")], (14,)),
    Topic("Genitive Compound", "شبه الجملة: الجار والمجرور", ("Ajrumiyya", "فأما المخفوض بالحرف فهو: ما يخفض بمن، وإلى، وعن، وعلى"), [("103:2:4", "after_p")], (15,)),
    Topic("Demonstrative Compound", "المركب الإشاري", ("QatrNada", "ثم الإشارة وهي ذا للمذكر، وذي وذه وتي وته وتا للمؤنث"), [("2:2:1", "dem")], (16,)),
    Topic("Interrogative Pronouns", "أسماء الاستفهام", ("QatrNada", "وذا بعد ما أو من الاستفهاميتين"), [("105:1:3", "intg")], (17,)),
    Topic("Relative Pronouns", "الأسماء الموصولة", ("QatrNada", "ثم الموصول، وهو الذي والتي، واللذان واللتان"), [("1:7:2", "rel")], (18,)),
    Topic("Root Words and Patterns", "المادة والوزن", ("Miftah", "فالثلاثي ثلاثة أبنية: فعل، وفعل، وفعل"), [("1:4:1", "wazn:fāʿil"), ("105:1:4", "wazn:faʿala")], (19,)),
    Topic("Past Tense, Active Voice", "الفعل الماضي المعروف", ("Miftah", "فالماضي:ما دل على زمان قبل زمان إخبارك"), [("105:1:4", "perf")], (20,)),
    Topic("The Subject with the Past Tense, and Negation", "الفاعل مع الماضي والنفي", ("Ajrumiyya", "الفاعل هو: الاسم المرفوع المذكور قبله فعله"), [("111:2:1", "neg"), ("111:2:4", "nom")], (21,)),
    Topic("Verbal Sentence", "الجملة الفعلية", ("Ajrumiyya", "وهو على قسمين: ظاهر , ومضمر. فالظاهر نحو قولك: قام زيد"), [("111:1", "verbal"), ("105:1:5", "doer")], (22,)),
    Topic("Intransitive and Transitive Verbs", "الفعل اللازم والمتعدي", ("Miftah", "ما جاوز الفاعل، كنصرته، وضربته، ويسمى واقعا ومجاوزا"), [("1:6:2", "acc")], ()),
    Topic("Phrases in the Verbal Sentence", "المركبات في الجملة الفعلية", ("Ajrumiyya", "وهو الاسم المنصوب الذي يقع به الفعل, نحو: ضربت زيدا"), [("105:2:5", "after_p")], ()),
    Topic("Past Tense, Passive Voice", "الفعل الماضي المجهول", ("Ajrumiyya", "فإن كان الفعل ماضيا: ضم أوله وكسر ما قبل آخره"), [("2:183:4", "passive")], ()),
    Topic("Ditransitive Verbs", "الأفعال المتعدية إلى مفعولين", ("Ajrumiyya", "وأما ظننت وأخواتها فإنها تنصب المبتدأ والخبر على أنهما مفعولان لها"), [("2:31:2", "acc"), ("2:31:3", "acc")], ()),
    Topic("Imperfect Tense, Active Voice", "الفعل المضارع", ("Miftah", "والمضارع: ما دل على زماني الحال والاستقبال"), [("1:5:2", "impf")], ()),
    Topic("Future, Negative and Passive of the Imperfect", "المستقبل والنفي والمجهول في المضارع", ("Ajrumiyya", "وان كان مضارعا: ضم أوله وفتح ما قبل آخره"), [("111:3:1", "fut"), ("112:3:4", "passive")], ()),
    Topic("Groups of Triliteral Verbs", "أبواب الثلاثي المجرد", ("Miftah", "متعديا ولازما، كضرب يضرب، وجلس يجلس"), [("105:1:4", "wazn:faʿala")], ()),
    Topic("Types of Past Tense", "أقسام الماضي", ("Ajrumiyya", "فأما كان وأخواتها , فإنها ترفع الاسم, وتنصب الخبر"), [("23:1:2", "perf")], ()),
    Topic("Moods of the Imperfect", "إعراب المضارع", ("Ajrumiyya", "وهو مرفوع أبدا، حتى يدخل عليه ناصب أو جازم"), [("7:143:14", "subj"), ("112:3:2", "jus")], ()),
    Topic("Imperative and Negative Imperative", "الأمر والنهي", ("Miftah", "والأمر: ما دل على الزمان الآني"), [("112:1:1", "imperative"), ("31:13:9", "prohib")], ()),
    Topic("Triliteral Derived Verb Forms", "أبواب الثلاثي المزيد فيه", ("Miftah", "والمنشعبة: هي ما زادت على ثلاثة أحرف أصول"), [("103:3:3", "form_IV"), ("1:5:4", "form_X")], ()),
    Topic("Derived Nouns", "الأسماء المشتقة", ("Miftah", "الاشتقاق: نزع لفظ من آخر بشرط تناسبهما معنى وتركيبا"), [("105:2:5", "vn")], ()),
    Topic("Active Participle", "اسم الفاعل", ("QatrNada", "واسم الفاعل كضارب ومكرم. فإن كان بأل عمل"), [("109:4:3", "act_pcpl"), ("1:4:1", "wazn:fāʿil")], ()),
    Topic("Passive Participle", "اسم المفعول", ("Miftah", "واسم المفعول: ما دل على من وقع عليه الفعل"), [("1:7:6", "pass_pcpl"), ("1:7:6", "wazn:mafʿūl")], ()),
    Topic("Adjectival Nouns", "الصفة المشبهة", ("QatrNada", "والصفة المشبهة: باسم الفاعل المتعدي لواحد"), [("1:1:4", "wazn:faʿīl")], ()),
    Topic("Nouns of Colours and Defects", "أسماء الألوان والعيوب", ("Miftah", "وافعل وافعال للألوان والعيوب"), [("2:187:40", "wazn:afʿal")], ()),
    Topic("Hyperbolic Participle", "صيغ المبالغة", ("Miftah", "والمبالغة منه: ضروب، وفرار، ومحرب، ومطعان"), [("71:10:6", "wazn:faʿʿāl")], ()),
    Topic("Nouns of Time and Place", "اسم الزمان والمكان", ("Miftah", "واسم زمان الحدث ومكانه: يبنى على"), [("17:1:7", "wazn:mafʿil")], ()),
    Topic("Nouns of Instrument", "اسم الآلة", ("Miftah", "اسم الآلة على \"مفعل \" بكسر الميم، كمحلب"), [("24:35:9", "wazn:mifʿāl")], ()),
    Topic("Comparative and Superlative", "اسم التفضيل", ("QatrNada", "واسم التفضيل: وهو الصفة الدالة على المشاركة والزيادة كأكرم"), [("96:3:3", "wazn:afʿal")], ()),
    Topic("Unsound Verbs", "الأفعال غير الصحيحة", ("Miftah", "والمضاعف، والمهموز، والمثال، والأجوف، والناقص، واللفيف"), [("1:5:4", "root_ajwaf"), ("1:6:1:1", "root_naqis")], ()),
    Topic("Hamzated Verbs", "المهموز", ("Miftah", "المهموز: ما حلت بفائه أو عينه أو لامه همزة"), [("96:1:1", "root_mahmuz")], ()),
    Topic("Doubled Verbs", "المضاعف", ("Miftah", "المضاعف من الثلاثي: ما كان عينه ولامه من جنس واحد مدغم"), [("111:1:1", "root_mudaaf")], ()),
    Topic("Rules of Assimilation", "الإدغام وفكه", ("Miftah", "الجحد: لم يسر، فيجوز فيه الفتح والضم والكسر، وفك الإدغام"), [("111:1:5", "root_mudaaf")], ()),
    Topic("Assimilated Verbs", "المثال", ("Miftah", "المثال: هو ما حلت بفائه واو أو ياء"), [("112:3:2", "root_mithal")], ()),
    Topic("Hollow Verbs", "الأجوف", ("Miftah", "الأجوف: هو ما كان عينه حرف علة، كقال وباع"), [("112:1:1", "root_ajwaf")], ()),
    Topic("Defective Verbs", "الناقص", ("Miftah", "الناقص: هو ما كان لامه حرف علة، واوا كان أو ياء"), [("1:6:1:1", "root_naqis")], ()),
    Topic("Doubly Weak Verbs", "اللفيف", ("Miftah", "المقرون منه: ما اعتل عينه ولامه، ك: قوي"), [("103:3:6", "root_lafif")], ()),
    Topic("Noun Case", "إعراب الأسماء", ("Ajrumiyya", "المرفوعات سبعة، وهي: الفاعل، والمفعول الذي لم يسم فاعله"),
  [("1:2:1", "nom"), ("1:6:2", "acc"), ("1:2:3", "gen")], ()),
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
    # gender (lesson 4)
    "mudhakkar": Term("Gender", "المُذَكَّر", "al-mudhakkar", "masculine",
                  "A noun of the masculine gender. It has no sign of its own.",
                  ("Miftah", "وجوه المستقبل: ينصر ينصران ينصرون، استوى لفظ المذكر والمؤنث")),
    "muannath": Term("Gender", "المُؤَنَّث", "al-muʾannath", "feminine",
                 "A noun of the feminine gender. It usually ends in a tāʾ or an alif of the "
                 "feminine, but some have no sign: nār, “fire”, yad, “hand”.",
                 ("Miftah", "التاء: تزاد في جمع التأنيث، في نحو: ضاربات وجوزات")),
    "alif_tanith": Term("Gender", "أَلِف التَّأْنِيث", "alif al-taʾnīth", "the alif of the feminine",
                    "A feminine sign at the end of a noun: short, as in Salmā, or long with a "
                    "hamza, as in ṣaḥrāʾ, “desert”.",
                    ("Miftah", "أبدلت الهمزة من ألف التأنيث في نحو: حمراء وصحراء")),
    "muannath_haqiqi": Term("Gender", "المُؤَنَّث الحَقِيقِي", "al-muʾannath al-ḥaqīqī",
                        "the real feminine",
                        "A female being: a woman, a she-camel. A verb whose doer it is takes the "
                        "feminine sign.", None),
    "muannath_majazi": Term("Gender", "المُؤَنَّث المَجَازِي", "al-muʾannath al-majāzī",
                        "the figurative feminine",
                        "A word feminine only in the language, such as shams, “sun”. Its verb "
                        "may take the feminine sign or leave it.",
                        ("QatrNada", "ويجوز الوجهان في مجازي التأنيث الظاهر نحو")),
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
    "mufrad": Term("How words show their state", "المُفْرَد", "al-mufrad", "the singular",
               "One of a thing. It shows its state by vowels, as the broken plural does.",
               ("Ajrumiyya", "فأما الضمة فتكون علامة للرفع في أربعة مواضع في الاسم المفرد، وجمع التكسير")),
    # compounds (lesson 7)
    "idafa":   Term("Compounds", "الإِضَافَة", "al-iḍāfa", "annexation",
                "A noun completed by the noun in khafḍ after it, “the … of …”: ghulāmu zaydin, "
                "“Zayd's boy”. The first noun takes neither al- nor tanwīn.",
                ("QatrNada", "أو بإضافة إلى اسم على معنى اللام ك \"غلام زيد\" أو من ك\"خاتم حديد\"")),
    "naat":    Term("Compounds", "النَّعْت", "al-naʿt", "the adjective",
                "A word describing the noun before it, following it in state and in being "
                "definite or indefinite: al-ṣirāṭa l-mustaqīma.",
                ("Ajrumiyya", "النعت: تابع للمنعوت في رفعه، ونصبه، وخفضه، وتعريفه، وتنكيره")),
    "atf":     Term("Compounds", "العَطْف", "al-ʿaṭf", "joining",
                "A word joined to the one before it by a particle such as wa-, taking the same "
                "state: al-shamsu wa-l-qamaru.",
                ("Ajrumiyya", "وحروف العطف عشرة، وهي: الواو، والفاء، وثم، وأو، وأم")),
    "manut":   Term("Compounds", "المَنْعُوت", "al-manʿūt", "the noun described",
                "The noun an adjective describes and follows: al-ṣirāṭa in al-ṣirāṭa "
                "l-mustaqīma.",
                ("Ajrumiyya", "النعت: تابع للمنعوت في رفعه، ونصبه، وخفضه، وتعريفه، وتنكيره")),
    "matuf":   Term("Compounds", "المَعْطُوف", "al-maʿṭūf", "the joined word",
                "The word after the particle of ʿaṭf: al-qamaru in al-shamsu wa-l-qamaru. It "
                "takes the state of the word it is joined to.",
                ("Ajrumiyya", "فإن عطفت بها على مرفوع رفعت، أو على منصوب نصبت، أو على مخفوض خفضت")),
    "matuf_alayh": Term("Compounds", "المَعْطُوف عَلَيْه", "al-maʿṭūf ʿalayhi",
                "the word joined to",
                "The word before the particle of ʿaṭf, whose state the joined word takes: "
                "al-shamsu in al-shamsu wa-l-qamaru.", None),
    # the nominal sentence (lesson 10)
    "mubtada": Term("The sentence", "المُبْتَدَأ", "al-mubtadaʾ", "the subject",
                "The noun a nominal sentence begins with, in rafʿ because nothing before it "
                "governs it: Allāhu in Allāhu l-ṣamadu.",
                ("Ajrumiyya", "المبتدأ: هو الاسم المرفوع العاري عن العوامل اللفظية")),
    "khabar":  Term("The sentence", "الخَبَر", "al-khabar", "the predicate",
                "What is said about the mubtadaʾ, also in rafʿ when it is a single noun: "
                "al-ṣamadu in Allāhu l-ṣamadu. It may also be a phrase or a sentence.",
                ("Ajrumiyya", "والخبر: هو الاسم المرفوع المسند إليه، نحو قولك")),
    # definite and indefinite (lesson 6)
    "nakira":  Term("Definite and indefinite", "النَّكِرَة", "al-nakira", "the indefinite",
                "A noun that fits any one of its kind and singles out none: rajul, “a man”. It "
                "could take al-.",
                ("Ajrumiyya", "والنكرة: كل اسم شائع في جنسه لا يختص به واحد دون آخر")),
    "marifa":  Term("Definite and indefinite", "المَعْرِفَة", "al-maʿrifa", "the definite",
                "A noun that points to one thing in particular: a pronoun, a proper name, a "
                "demonstrative, a noun with al-, or a noun annexed to one of these.",
                ("Ajrumiyya", "والمعرفة خمسة أشياء: الاسم المضمر، نحو: أنا، وأنت، والاسم العلم")),
    "alam":    Term("Definite and indefinite", "العَلَم", "al-ʿalam", "the proper name",
                "The name of one person, place or thing: Zayd, Makka. A kunya such as Abū Lahab "
                "is one too.",
                ("QatrNada", "ثم العلم وهو: إما شخصي ك \"زيد\" أو جنسي ك \"أسامة\"")),
    "mubham":  Term("Definite and indefinite", "الاسْم المُبْهَم", "al-ism al-mubham",
                "the demonstrative",
                "Ibn Ājurrūm's name for the words that point: hādhā, hādhihi, hāʾulāʾi, “this, "
                "these”.",
                ("Ajrumiyya", "والاسم المبهم، نحو: هذا وهذه وهؤلاء، والاسم الذي فيه الألف واللام")),
    "mawsul":  Term("Definite and indefinite", "الاسْم المَوْصُول", "al-ism al-mawṣūl",
                "the relative noun",
                "Alladhī, allatī, mā, man: “who, which”. Ibn Hishām counts it among the definite.",
                ("QatrNada", "ثم الموصول، وهو الذي والتي، واللذان واللتان")),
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
    # pronouns (lesson 11)
    "mutakallim": Term("Pronouns", "المُتَكَلِّم", "al-mutakallim", "the speaker",
                "The one speaking: anā, “I”, and naḥnu, “we”.",
                ("QatrNada", "الضمير وهو ما دل على متكلم أو مخاطب أو غائب")),
    "mukhatab": Term("Pronouns", "المُخَاطَب", "al-mukhāṭab", "the one spoken to",
                "The one addressed: anta, anti, antumā, antum, antunna.", None),
    "ghaib":   Term("Pronouns", "الغَائِب", "al-ghāʾib", "the absent",
                "The one spoken about, not present in the talk: huwa, hiya, humā, hum, "
                "hunna.", None),
    "munfasil": Term("Pronouns", "المُنْفَصِل", "al-munfaṣil", "detached",
                "A pronoun that stands as a word of its own: anā, anta, huwa.",
                ("QatrNada", "وهاء \"غلامه\"، أو منفصل ك\"أنا وأنت وإياي\"")),
    "muttasil": Term("Pronouns", "المُتَّصِل", "al-muttaṣil", "joined",
                "A pronoun joined to the word before it: the -kum of dīnukum.", None),
    "mustatir": Term("Pronouns", "المُسْتَتِر", "al-mustatir", "hidden",
                "A pronoun understood but not heard: the “I” in aʿbudu, “I worship”.",
                ("QatrNada", "وهو إما مستتر كالمقدر وجوبا في نحو \"أقوم\" و \"تقوم\"")),
    # iḍāfa (lesson 12)
    "mudaf":   Term("Compounds", "المُضَاف", "al-muḍāf", "the annexed",
                "The first term of an iḍāfa: ghulāmu in ghulāmu zaydin. It drops its tanwīn, its "
                "nūn and al-, and takes the state of its place in the sentence.",
                ("QatrNada", "ولا تجامع الإضافة تنوينا ولا نونا تالية للإعراب مطلقا")),
    "mudaf_ilayh": Term("Compounds", "المُضَاف إِلَيْه", "al-muḍāf ilayhi", "what it is annexed to",
                "The second term of an iḍāfa, always in khafḍ: zaydin in ghulāmu zaydin.",
                ("Ajrumiyya", "وأما ما يخفض بالإضافة , فنحو قولك: \"غلام زيد\"")),
    # the vocative (lesson 14)
    "munada":  Term("The sentence", "المُنَادَى", "al-munādā", "the one called",
                "The noun called with yā, “O”: built on ḍamma when it is a proper name or one "
                "particular thing, in naṣb otherwise.",
                ("Ajrumiyya", "المنادى خمسة أنواع: المفرد العلم، والنكرة المقصودة")),
    # relative nouns (lesson 18)
    "sila":    Term("Definite and indefinite", "الصِّلَة", "al-ṣila", "the relative clause",
                "The sentence or phrase after a relative noun that completes it: anʿamta "
                "ʿalayhim after alladhīna.",
                ("QatrNada", "وصلة غيرها إما جملة خبرية ذات ضمير طبق للموصول يسمى عائدا")),
    "aid":     Term("Definite and indefinite", "العَائِد", "al-ʿāʾid", "the returning pronoun",
                "The pronoun in the ṣila that points back to the relative noun: the -him of "
                "ʿalayhim. It may be left unsaid.", None),
    "mujarrad": Term("Roots and patterns", "المُجَرَّد", "mujarrad", "bare form",
                "A verb made of its root letters alone, with nothing added: faʿala, faʿila, "
                "faʿula. A verb with letters added is mazīd.", None),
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
    "jumla_filiyya": Term("The doer and negation", "الجُمْلَة الفِعْلِيَّة", "al-jumla al-fiʿliyya",
                "the verbal sentence", "A sentence whose head is a verb: qāma zaydun, “Zayd "
                "stood”. A particle in front of it does not count.",
                ("Mughni", "والفعلية هي التي صدرها فعل كقام زيد")),
    "jumla_ismiyya": Term("The doer and negation", "الجُمْلَة الاسْمِيَّة", "al-jumla al-ismiyya",
                "the nominal sentence", "A sentence whose head is a noun: zaydun qāʾimun, “Zayd is "
                "standing”.", ("Mughni", "فالاسمية هي التي صدرها اسم كزيد قائم")),
    "faail":   Term("The doer and negation", "الفَاعِل", "al-fāʿil", "the doer",
                "The noun in rafʿ whose verb comes before it: naṣru in jāʾa naṣru llāhi. It may "
                "be a pronoun joined to the verb, -tu, -nā, -ū, or hidden in it.",
                ("Ajrumiyya", "الفاعل هو: الاسم المرفوع المذكور قبله فعله")),
    "lam":     Term("The doer and negation", "لَمْ", "lam", "not (of the past)",
                "A particle that puts the present verb in jazm and turns its time to the past: "
                "lam yalid, “He did not beget”.",
                ("Mughni", "لم حرف جزم لنفي المضارع وقلبه ماضيا نحو")),
    "fail":    Term("Roots and patterns", "اسْم الفَاعِل", "ism al-fāʿil", "active participle",
                "A noun for the one who does the action, on the pattern fāʿil: mālik, “owner”.",
                None),
    "sifa":    Term("Roots and patterns", "الصِّفَة", "ṣifa", "adjective",
                "A noun describing another: al-raḥmān, al-raḥīm.", None),
    "mazid":   Term("Roots and patterns", "المَزِيد", "mazīd", "augmented form",
                "A verb with letters added to its root to change the meaning: nastaʿīnu, Form X.",
                None),
}
