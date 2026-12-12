# -*- coding: utf-8 -*-
# SPDX-License-Identifier: GPL-3.0-or-later
# Wasl - a verifiable nasab. Copyright (C) 2026 Hendra Saputra.
"""Malay and Indonesian for the learning section, reviewed line by line.

Drafted by tools/assist.py (qwen3.5:9b), passed its checks, then reviewed for meaning. Lesson 1:
72 of 117 Malay lines and 77 Indonesian rewritten; lesson 2: most of 24 in each. Every
rewritten line had passed the checks. build_learn.check() re-runs the
checks on each line and fails on a line whose English no longer exists, so a changed lesson
cannot keep a stale translation. A string missing here is shown in English. English stays
the default language of the page; the others are chosen with the language switch.

To add or refresh: `assist.py translate-learn --lang ms|id`, review drafts/learn_<lang>.json, mark
each line reviewed, and copy it here. Never copy an unreviewed draft."""

TR = {
"id": {
    "Speech and its three kinds":
        "Kalam dan tiga jenisnya",
    "Tell a noun, a verb and a particle apart in a verse of the Qurʾān.":
        "Membedakan isim, fiil, dan huruf dalam satu ayat Al-Qurʾān.",
    "Is each highlighted word a noun, a verb or a particle?":
        "Apakah setiap kata yang disorot adalah isim, fiil, atau huruf?",
    "What speech is":
        "Apa itu kalam",
    "Ibn Ājurrūm opens with [[kalam]], speech, and gives it four conditions. It is an [[lafz|utterance]], made of sounds with letters. It is [[murakkab|composed]] of more than one word. It is [[mufid]]: it leaves the listener with a complete sense. And it is so [[wad|by convention]], the way the language was set.":
        "Ibn Ājurrūm membuka dengan [[kalam]], yaitu ucapan, dan memberinya empat syarat. Ia berupa [[lafz|lafaz]], yaitu bunyi yang terdiri dari huruf. Ia [[murakkab|tersusun]] dari lebih dari satu kata. Ia [[mufid]]: ia meninggalkan pendengar dengan makna yang utuh. Dan ia demikian [[wad|menurut ketetapan]], yaitu cara bahasa itu ditetapkan.",
    "Four written words and a complete sense: praise belongs to God, Lord of the worlds.":
        "Empat kata tertulis dan satu makna yang lengkap: segala puji bagi Allah, Tuhan seluruh alam.",
    "A word is not yet speech":
        "Satu kata belum menjadi kalam",
    "Ibn Hishām defines the single [[kalima]] as “a single utterance”. Speech is built from words, and one word on its own is usually not yet speech: it does not leave you with a complete sense, unless the rest is understood.":
        "Ibn Hishām mendefinisikan [[kalima]] sebagai “satu lafaz”. Kalam tersusun dari kata-kata, dan satu kata saja biasanya belum menjadi kalam: ia tidak meninggalkan Anda dengan makna yang lengkap, kecuali bagian lainnya dipahami.",
    "Al-ḥamdu, “the praise”, on its own: a word, not yet a sentence.":
        "Al-ḥamdu, “pujian”, sendirian: satu kata, belum menjadi kalimat.",
    "Three kinds, and no fourth":
        "Tiga jenis, dan tidak ada yang keempat",
    "Every word is one of three kinds: an [[ism]], a [[fil]], or a [[harf]] “that comes for a meaning”. There is no fourth kind, so every word you meet in the Qurʾān or in al-Shāfiʿī's Risāla is one of these three.":
        "Setiap kata adalah salah satu dari tiga jenis: [[ism]], [[fil]], atau [[harf]] “yang datang untuk suatu makna”. Tidak ada jenis keempat, sehingga setiap kata yang Anda temui dalam Al-Qurʾān atau dalam Risāla al-Shāfiʿī adalah salah satu dari ketiganya.",
    "How to recognise a noun":
        "Cara mengenali isim",
    "A noun is known by its signs, and one sign is enough: the [[khafd]] ending; [[tanwin]]; the article [[al|al-]]; and coming after one of the [[huruf_khafd]] or the [[huruf_qasam]].":
        "Isim dikenali dari tanda-tandanya, dan satu tanda sudah cukup: akhiran [[khafd]]; [[tanwin]]; kata sandang [[al|al-]]; dan terletak setelah salah satu [[huruf_khafd]] atau [[huruf_qasam]].",
    "Al-Fātiḥa has {tanwin} words with tanwīn, so that sign waits for a later sūra. The count is taken from the corpus, not assumed.":
        "Al-Fātiḥa memiliki {tanwin} kata dengan tanwīn, sehingga tanda itu menunggu sūra berikutnya. Jumlah ini diambil dari korpus, bukan diasumsikan.",
    "Al-ḥamdu takes the article al-, so it is a noun.":
        "Al-ḥamdu menerima kata sandang al-, sehingga ia isim.",
    "Ism comes after the particle bi-, so it is a noun.":
        "Ism terletak setelah huruf bi-, sehingga ia isim.",
    "Rabbi ends in khafḍ, the -i of the genitive, so it is a noun.":
        "Rabbi berakhir dengan khafḍ, yaitu -i genitif, sehingga ia isim.",
    "The particles of khafḍ":
        "Huruf-huruf khafḍ",
    "Ibn Ājurrūm names them: min, ilā, ʿan, ʿalā, fī, rubba, bi-, ka- and li-. Three of them, bi-, ka- and li-, are a single letter written onto the front of the next word.":
        "Ibn Ājurrūm menyebutkannya: min, ilā, ʿan, ʿalā, fī, rubba, bi-, ka- dan li-. Tiga di antaranya, bi-, ka- dan li-, adalah satu huruf yang ditulis menyambung di depan kata berikutnya.",
    "Li-, “for”, written onto Allāh: li-llāhi.":
        "Li-, “bagi”, ditulis menyambung pada Allāh: li-llāhi.",
    "ʿAlā, “upon”, here with the pronoun -him attached.":
        "ʿAlā, “atas”, di sini dengan kata ganti -him yang menyambung.",
    "The particles of oath":
        "Huruf-huruf sumpah",
    "The particles of oath are wa-, bi- and ta-, as in wa-llāhi, “by God”; ta- comes only before Allāh, as in ta-llāhi. A noun after any of them is a noun for that reason alone.":
        "Huruf sumpah adalah wa-, bi-, dan ta-, seperti wa-llāhi, “demi Allah”; ta- hanya datang sebelum Allāh, seperti ta-llāhi. Isim setelah salah satunya adalah isim karena alasan itu saja.",
    "How to recognise a verb":
        "Cara mengenali fiil",
    "The verb has four signs of its own: [[qad]]; the [[sin|sa-]] and [[sawfa]] of the future; and the [[ta_tanith]]. A sign shows that a word is a verb, but its absence shows nothing: none of al-Fātiḥa's verbs carries one. The test is whether the word would take one: you can say sa-naʿbudu, “we will worship”, or qad anʿama, “He has blessed”. The command is the exception to this test, as the third example shows.":
        "Fiil memiliki empat tanda khusus: [[qad]]; [[sin|sa-]] dan [[sawfa]] untuk masa depan; serta [[ta_tanith]]. Tanda menunjukkan bahwa sebuah kata adalah fiil, tetapi ketiadaannya tidak menunjukkan apa pun: tidak ada satu pun fiil dalam al-Fātiḥa yang membawanya. Ujiannya adalah apakah kata itu bisa menerimanya: Anda bisa mengatakan sa-naʿbudu, “kami akan menyembah”, atau qad anʿama, “Dia telah memberi nikmat”. Perintah adalah pengecualian dari ujian ini, seperti ditunjukkan oleh contoh ketiga.",
    "Naʿbudu, “we worship”: it would take sa- or qad.":
        "Naʿbudu, “kami menyembah”: ia bisa menerima sa- atau qad.",
    "A trap: the tāʾ of anʿamta is not the verb's sign. It carries a vowel and is the subject, “you”: a pronoun, and a word of its own. The sign is a tāʾ with no vowel, as in qālat, “she said”. Ibn Hishām counts a tāʾ like this one among the signs of the NOUN: a noun is known by something being said about it, like the tāʾ of ḍarabtu, “I struck”.":
        "Jebakan: tāʾ pada anʿamta bukan tanda fiil. Ia berharakat dan merupakan pelaku, “Engkau”: kata ganti, dan kata tersendiri. Tandanya adalah tāʾ tanpa harakat, seperti pada qālat, “dia (perempuan) berkata”. Ibn Hishām memasukkan tāʾ seperti ini ke dalam tanda-tanda ISIM: isim dikenali karena ada sesuatu yang diberitakan tentangnya, seperti tāʾ pada ḍarabtu, “aku memukul”.",
    "Ihdi, “guide”, is a command, and a command takes none of the four. Ibn Ājurrūm's list does not cover the imperative; you will meet its sign later.":
        "Ihdi, “tunjukilah”, adalah perintah, dan perintah tidak menerima satu pun dari keempat tanda itu. Daftar Ibn Ājurrūm tidak mencakup perintah; Anda akan menemui tandanya nanti.",
    "The particle":
        "Huruf",
    "A [[harf]] is whatever takes neither the noun's signs nor the verb's. Many are short and hang on the front of other words.":
        "[[harf]] adalah apa saja yang tidak menerima tanda isim maupun tanda fiil. Banyak di antaranya pendek dan menyambung di depan kata lain.",
    "Wa-, “and”, written onto iyyāka.":
        "Wa-, “dan”, ditulis menyambung pada iyyāka.",
    "Bi-, “with”, written onto ismi.":
        "Bi-, “dengan”, ditulis menyambung pada ismi.",
    "Count with the grammarians, not the spaces":
        "Hitung seperti ahli nahwu, bukan menurut spasi",
    "One written word can hold several words in the grammarians' sense. Bismi is two: the particle bi- and the noun ism. Ihdinā is the verb ihdi and the pronoun -nā, “us”. Pronouns count as nouns. Al-Fātiḥa is {written} words as written and {kalimat} words as the grammarians count them. Sort them all in the practice below.":
        "Satu kata tertulis bisa memuat beberapa kata menurut ahli nahwu. Bismi terdiri dari dua: huruf bi- dan isim ism. Ihdinā adalah fiil ihdi dan kata ganti -nā, “kami”. Kata ganti dihitung sebagai isim. Al-Fātiḥa terdiri dari {written} kata menurut tulisannya dan {kalimat} kata menurut hitungan ahli nahwu. Kelompokkan semuanya dalam latihan di bawah ini.",
    "Bi- + ism.":
        "Bi- + ism.",
    "Ihdi + -nā.":
        "Ihdi + -nā.",
    "Iyyāka, “You”: a pronoun, and so a noun. Placed before its verb, it gives the sense “You alone”.":
        "Iyyāka, “Engkau”: kata ganti, karena itu isim. Diletakkan sebelum fiilnya, ia memberi makna “hanya Engkau”.",
    "Iʿrāb: why endings change":
        "Iʿrāb: mengapa akhir kata berubah",
    "Say which of the four states a word of the Qurʾān is in, and whether its ending can change at all.":
        "Menyebutkan dalam keadaan mana dari empat keadaan sebuah kata Al-Qurʾān berada, dan apakah akhirnya bisa berubah sama sekali.",
    "Which state is each highlighted word in? Words whose ending cannot change are left out.":
        "Dalam keadaan apa setiap kata yang disorot? Kata yang akhirnya tidak bisa berubah tidak diikutkan.",
    "What iʿrāb is":
        "Apa itu iʿrāb",
    "Ibn Ājurrūm defines [[irab]] as the change at the ends of words, caused by the different [[amil|governors]] that come onto them, “audibly or by assumption”. So a word's last vowel is not part of its spelling, learned once: it answers to what governs the word. By assumption means the change is there even where it cannot be heard, as on a word ending in a long -ā.":
        "Ibn Ājurrūm mendefinisikan [[irab]] sebagai perubahan di akhir kata, yang disebabkan oleh [[amil|ʿāmil]] berbeda yang masuk kepadanya, “secara lafaz atau secara taqdir”. Jadi harakat terakhir sebuah kata bukan bagian dari ejaannya yang dihafal sekali: ia mengikuti apa yang memengaruhi kata itu. Secara taqdir berarti perubahan itu ada walaupun tidak terdengar, seperti pada kata yang berakhir dengan -ā panjang.",
    "After li-, “for”: Allāhi, ending in -i.":
        "Setelah li-, “bagi”: Allāhi, berakhir dengan -i.",
    "In al-Ikhlāṣ the same word is Allāhu, ending in -u. Nothing in it has changed but the last vowel.":
        "Dalam al-Ikhlāṣ kata yang sama adalah Allāhu, berakhir dengan -u. Tidak ada yang berubah padanya kecuali harakat terakhir.",
    "Four states":
        "Empat keadaan",
    "An ending is in one of four states: [[raf]], [[nasb]], [[khafd]] or [[jazm]]. Their usual signs are -u, -a, -i, and no vowel at all. The next lesson gives the other signs, which are letters rather than vowels.":
        "Akhir kata berada dalam salah satu dari empat keadaan: [[raf]], [[nasb]], [[khafd]] atau [[jazm]]. Tanda yang biasa adalah -u, -a, -i, dan tanpa harakat sama sekali. Pelajaran berikutnya memberikan tanda-tanda lain, yang berupa huruf, bukan harakat.",
    "Al-ḥamdu: -u, so rafʿ.":
        "Al-ḥamdu: -u, jadi rafʿ.",
    "Al-ṣirāṭa: -a, so naṣb.":
        "Al-ṣirāṭa: -a, jadi naṣb.",
    "Rabbi: -i, so khafḍ.":
        "Rabbi: -i, jadi khafḍ.",
    "Yalid: no vowel on its last letter, so jazm.":
        "Yalid: tidak ada harakat pada huruf terakhirnya, jadi jazm.",
    "Kufuwan: tanwīn doubles the vowel and the state reads the same, -an for naṣb. Al-Fātiḥa has no tanwīn; al-Ikhlāṣ has it twice.":
        "Kufuwan: tanwīn menggandakan harakat dan keadaannya dibaca sama, -an untuk naṣb. Al-Fātiḥa tidak memiliki tanwīn; al-Ikhlāṣ memilikinya dua kali.",
    "Nouns and verbs share three":
        "Isim dan fiil sama-sama punya tiga",
    "Nouns take rafʿ, naṣb and khafḍ, and never jazm. Verbs take rafʿ, naṣb and jazm, and never khafḍ. That is why khafḍ was a sign of the noun in lesson 1: a verb cannot have it.":
        "Isim menerima rafʿ, naṣb dan khafḍ, dan tidak pernah jazm. Fiil menerima rafʿ, naṣb dan jazm, dan tidak pernah khafḍ. Itulah sebabnya khafḍ menjadi tanda isim di pelajaran 1: fiil tidak bisa menerimanya.",
    "Naʿbudu, “we worship”: a present verb in rafʿ, ending in -u. Ibn Ājurrūm says the present verb stays in rafʿ until a particle of naṣb or of jazm comes before it.":
        "Naʿbudu, “kami menyembah”: fiil sekarang dalam keadaan rafʿ, berakhir dengan -u. Ibn Ājurrūm menyatakan bahwa fiil sekarang tetap dalam keadaan rafʿ sampai huruf naṣb atau huruf jazm datang sebelumnya.",
    "Wa-lam yūlad, “nor was He born”: lam is first in Ibn Ājurrūm's list of the particles of jazm, and the verb after it ends with no vowel.":
        "Wa-lam yūlad, “dan tidak pula diperanakkan”: lam adalah yang pertama dalam daftar huruf jazm Ibn Ājurrūm, dan fiil setelahnya berakhir tanpa harakat.",
    "Words whose ending never changes":
        "Kata yang akhirnya tidak pernah berubah",
    "Ibn Hishām divides words in two. A [[murab]] word's ending changes with what governs it. A [[mabni]] word keeps one ending wherever it stands, like hāʾulāʾi, “these”, always with -i. Pronouns and relative nouns are mabnī, and among verbs only the present verb has iʿrāb.":
        "Ibn Hishām membagi kata menjadi dua. Akhir kata [[murab]] berubah sesuai apa yang memengaruhinya. Kata [[mabni]] tetap pada satu akhir di mana pun letaknya, seperti hāʾulāʾi, “ini”, selalu dengan -i. Kata ganti dan isim mausul adalah mabnī, dan di antara fiil hanya fiil sekarang yang memiliki iʿrāb.",
    "Huwa, “He”: a pronoun. Its -a is not naṣb; it is the word's fixed ending.":
        "Huwa, “Dia”: kata ganti. -a-nya bukan naṣb; itu akhir tetap kata tersebut.",
    "Alladhīna, “those who”: a relative noun, mabnī.":
        "Alladhīna, “orang-orang yang”: isim mausul, mabnī.",
    "Ihdi, “guide”: a command. Here the two books differ, and you should know both. Ibn Ājurrūm says the past verb always ends in -a and the command is always in jazm.":
        "Ihdi, “tunjukilah”: perintah. Di sini kedua kitab berbeda, dan Anda perlu mengetahui keduanya. Ibn Ājurrūm mengatakan fiil lampau selalu berakhir dengan -a dan perintah selalu dalam keadaan jazm.",
    "Qul, “say”: Ibn Hishām calls the command mabnī, built on its final silence, rather than in jazm. They agree on what you see, an ending that does not move, and differ on what to call it.":
        "Qul, “katakanlah”: Ibn Hishām menyebut perintah itu mabnī, dibangun di atas sukun di akhirnya, bukan dalam keadaan jazm. Keduanya sepakat tentang apa yang terlihat, akhir yang tidak bergerak, dan berbeda tentang namanya.",
    "The signs of iʿrāb":
        "Tanda-tanda iʿrāb",
    "Ḍamma, wāw, alif and nūn for rafʿ, and the rest.":
        "Ḍamma, wāw, alif dan nūn untuk rafʿ, dan sisanya.",
    "The verb":
        "Fiil",
    "Past, present and command, and which endings each can take.":
        "Masa lampau, sekarang dan perintah, serta akhiran mana yang dapat diambil masing-masing.",
    "Roots and patterns":
        "Akar dan pola",
    "The root, the pattern, and how to find a word in the dictionary.":
        "Akar, pola, dan cara menemukan kata dalam kamus.",
    "syntax":
        "sintaksis",
    "The study of how words combine into sentences and why their endings change.":
        "Kajian tentang bagaimana kata-kata bergabung menjadi kalimat dan mengapa akhiran-akhirannya berubah.",
    "morphology":
        "morfologi",
    "The study of the forms of a single word: its root, its pattern, and the changes made to them.":
        "Kajian tentang bentuk satu kata: akarnya, polanya, dan perubahan yang dilakukan padanya.",
    "speech, a sentence":
        "ucapan, kalimat",
    "An utterance, composed of more than one word, that gives a complete sense, by the conventions of the language.":
        "Lafaz yang tersusun dari lebih dari satu kata, yang memberi makna lengkap, menurut ketetapan bahasa.",
    "word":
        "kata",
    "A single utterance: one noun, verb or particle.":
        "Satu lafaz: satu isim, fiil, atau huruf.",
    "utterance":
        "lafaz",
    "Sound made up of letters.":
        "Bunyi yang terdiri dari huruf.",
    "composed":
        "tersusun",
    "Made of two or more words.":
        "Terdiri dari dua kata atau lebih.",
    "giving complete sense":
        "memberikan makna yang lengkap",
    "Leaving the listener with a full meaning, not waiting for more.":
        "Meninggalkan pendengar dengan makna yang lengkap, tanpa menunggu lebih lanjut.",
    "convention":
        "ketetapan bahasa",
    "The way the language was set: Arabic words used as the Arabs use them.":
        "Cara bahasa itu ditetapkan: kata-kata Arab dipakai sebagaimana orang Arab memakainya.",
    "noun":
        "isim",
    "A word with a meaning of its own and no time attached: a person, thing, quality or pronoun.":
        "Kata yang memiliki makna sendiri dan tidak terikat waktu: orang, benda, sifat, atau kata ganti.",
    "verb":
        "fiil",
    "A word with a meaning of its own and a time attached: past, present or command.":
        "Kata yang memiliki makna sendiri dan terikat waktu: lampau, sekarang, atau perintah.",
    "particle":
        "huruf",
    "A word that takes neither the noun's signs nor the verb's, and whose meaning shows only with other words.":
        "Kata yang tidak mengambil tanda isim maupun fiil, dan maknanya hanya tampak bersama kata lain.",
    "the genitive":
        "genitif",
    "The state of a noun after a particle of khafḍ or after another noun it belongs to, usually marked by -i. Al-Ājurrūmiyya calls it khafḍ; most later books call it jarr.":
        "Keadaan isim setelah huruf khafḍ atau setelah isim lain yang disandarkan kepadanya, biasanya ditandai dengan -i. Al-Ājurrūmiyya menyebutnya khafḍ; sebagian besar kitab sesudahnya menyebutnya jarr.",
    "nunation":
        "tanwīn",
    "An n-sound at the end of a noun, written by doubling the final vowel mark: -un, -an, -in.":
        "Bunyi n di akhir isim, ditulis dengan menggandakan harakat akhir: -un, -an, -in.",
    "the article al-":
        "kata sandang al-",
    "The definite article al-, “the”. It is itself a particle, and only a noun takes it.":
        "Kata sandang takrif al-. Ia sendiri adalah huruf, dan hanya isim yang menerimanya.",
    "particles of the genitive":
        "huruf-huruf khafḍ",
    "min, ilā, ʿan, ʿalā, fī, rubba, bi-, ka- and li-. A noun after one of them is in khafḍ.":
        "min, ilā, ʿan, ʿalā, fī, rubba, bi-, ka- dan li-. Isim setelah salah satunya berada dalam keadaan khafḍ.",
    "particles of oath":
        "huruf-huruf sumpah",
    "wa-, bi- and ta-, as in wa-llāhi, “by God”.":
        "wa-, bi-, dan ta-, seperti wa-llāhi, “demi Allah”.",
    "already, indeed":
        "sudah, sesungguhnya",
    "A particle. Before a past verb it means “has already” or “indeed”; before a present verb, “sometimes” or “certainly”. Only a verb takes it.":
        "Huruf. Sebelum fiil lampau artinya “sudah” atau “sungguh”; sebelum fiil sekarang, “kadang-kadang” atau “pasti”. Hanya fiil yang menerimanya.",
    "the future sa-":
        "sa- untuk masa depan",
    "The prefix sa- on a present verb, making it future: sa-naʿbudu, “we will worship”.":
        "Awalan sa- pada fiil sekarang, yang menjadikannya masa depan: sa-naʿbudu, “kami akan menyembah”.",
    "will":
        "akan",
    "A particle of the future before a present verb; it is often said to point farther ahead than sa-.":
        "Huruf masa depan sebelum fiil sekarang; sering dikatakan menunjuk waktu yang lebih jauh daripada sa-.",
    "the unvowelled feminine t":
        "t feminin tanpa harakat",
    "A -t with no vowel on a past verb when the doer is feminine: qālat, “she said”.":
        "-t tanpa harakat pada fiil lampau ketika pelakunya perempuan: qālat, “dia (perempuan) berkata”.",
    "inflection, case":
        "infleksi, iʿrāb",
    "The change at the end of a word caused by the words that govern it, heard or understood.":
        "Perubahan di akhir kata yang disebabkan oleh kata-kata yang memengaruhinya, baik terdengar maupun dipahami.",
    "governor":
        "pemengaruh (ʿāmil)",
    "The word that causes another word's ending to change.":
        "Kata yang menyebabkan perubahan pada akhir kata lain.",
    "declinable":
        "yang bisa berubah",
    "A word whose ending changes with the words that govern it.":
        "Kata yang akhirnya berubah mengikuti kata-kata yang memengaruhinya.",
    "indeclinable":
        "yang tidak berubah",
    "A word whose ending never changes, such as hāʾulāʾi, “these”.":
        "Kata yang akhirannya tidak pernah berubah, seperti hāʾulāʾi, \"ini\".",
    "the nominative":
        "nominatif",
    "One of the four states of an ending, usually marked by -u. A word in it is marfūʿ.":
        "Salah satu dari empat keadaan akhir kata, biasanya ditandai dengan -u. Kata dalam keadaan ini disebut marfūʿ.",
    "the accusative":
        "akusatif",
    "One of the four states, usually marked by -a. A word in it is manṣūb.":
        "Salah satu dari empat keadaan, biasanya ditandai dengan -a. Kata dalam keadaan itu adalah manṣūb.",
    "the jussive":
        "jusif",
    "A state of the present verb only, usually marked by no vowel. A verb in it is majzūm.":
        "Keadaan yang khusus bagi fiil sekarang, biasanya ditandai tanpa harakat. Fiil dalam keadaan ini disebut majzūm.",
    "root":
        "akar",
    "A word's root: the letters that carry its core meaning, usually three. Ibn Fāris calls a root with its core sense an aṣl; modern books often say jidhr.":
        "Akar kata: huruf-huruf yang membawa makna intinya, biasanya tiga. Ibn Fāris menyebut akar beserta makna intinya aṣl; kitab-kitab modern sering menyebutnya jidhr.",
    "pattern":
        "pola",
    "The shape a root is poured into, written with the letters f-ʿ-l: mālik is on the pattern fāʿil.":
        "Bentuk tempat akar dituangkan, ditulis dengan huruf f-ʿ-l: mālik mengikuti pola fāʿil.",
    "pronoun":
        "kata ganti",
    "A word standing for a person or thing: anā, -nā, -ka, -him. Grammatically a noun.":
        "Kata yang merujuk pada orang atau benda: anā, -nā, -ka, -him. Secara tata bahasa merupakan isim.",
    "the past verb":
        "fiil lampau",
    "A verb for a finished action: anʿama, “He blessed”.":
        "Fiil untuk perbuatan yang telah selesai: anʿama, “Dia memberi nikmat”.",
    "the present verb":
        "fiil sekarang",
    "A verb for an action now or to come: naʿbudu, “we worship”.":
        "Fiil untuk perbuatan sekarang atau yang akan datang: naʿbudu, \"kami menyembah\".",
    "the command":
        "perintah",
    "A verb that orders: ihdi, “guide”.":
        "Fiil yang memerintah: ihdi, “tunjukilah”.",
    "active participle":
        "isim fāʿil",
    "A noun for the one who does the action, on the pattern fāʿil: mālik, “owner”.":
        "Isim untuk pelaku perbuatan, dengan pola fāʿil: mālik, \"pemilik\".",
    "adjective":
        "sifat",
    "A noun describing another: al-raḥmān, al-raḥīm.":
        "Isim yang mendeskripsikan isim lain: al-raḥmān, al-raḥīm.",
    "augmented form":
        "bentuk yang ditambah",
    "A verb with letters added to its root to change the meaning: nastaʿīnu, Form X.":
        "Fiil yang memiliki huruf tambahan pada akar katanya untuk mengubah makna: nastaʿīnu, Bentuk X.",
},
"ms": {
    "Speech and its three kinds":
        "Kalam dan tiga jenisnya",
    "Tell a noun, a verb and a particle apart in a verse of the Qurʾān.":
        "Membezakan isim, fiil dan huruf dalam satu ayat al-Qurʾān.",
    "Is each highlighted word a noun, a verb or a particle?":
        "Adakah setiap perkataan yang ditekankan itu isim, fiil atau huruf?",
    "What speech is":
        "Apakah kalam itu",
    "Ibn Ājurrūm opens with [[kalam]], speech, and gives it four conditions. It is an [[lafz|utterance]], made of sounds with letters. It is [[murakkab|composed]] of more than one word. It is [[mufid]]: it leaves the listener with a complete sense. And it is so [[wad|by convention]], the way the language was set.":
        "Ibn Ājurrūm membuka dengan [[kalam]], iaitu ucapan, dan memberinya empat syarat. Ia ialah [[lafz|lafaz]], iaitu bunyi yang terdiri daripada huruf. Ia [[murakkab|tersusun]] daripada lebih daripada satu perkataan. Ia [[mufid]]: ia meninggalkan pendengar dengan makna yang lengkap. Dan ia begitu [[wad|mengikut ketetapan]], iaitu cara bahasa itu ditetapkan.",
    "Four written words and a complete sense: praise belongs to God, Lord of the worlds.":
        "Empat perkataan bertulis dan satu makna yang lengkap: segala puji bagi Allah, Tuhan sekalian alam.",
    "A word is not yet speech":
        "Satu perkataan belum lagi kalam",
    "Ibn Hishām defines the single [[kalima]] as “a single utterance”. Speech is built from words, and one word on its own is usually not yet speech: it does not leave you with a complete sense, unless the rest is understood.":
        "Ibn Hishām mentakrifkan [[kalima]] sebagai “satu lafaz”. Kalam dibina daripada perkataan, dan satu perkataan sahaja biasanya belum lagi kalam: ia tidak meninggalkan anda dengan makna yang lengkap, melainkan bahagian selebihnya difahami.",
    "Al-ḥamdu, “the praise”, on its own: a word, not yet a sentence.":
        "Al-ḥamdu, “pujian”, secara bersendirian: satu perkataan, belum lagi ayat.",
    "Three kinds, and no fourth":
        "Tiga jenis, tiada yang keempat",
    "Every word is one of three kinds: an [[ism]], a [[fil]], or a [[harf]] “that comes for a meaning”. There is no fourth kind, so every word you meet in the Qurʾān or in al-Shāfiʿī's Risāla is one of these three.":
        "Setiap perkataan ialah salah satu daripada tiga jenis: [[ism]], [[fil]], atau [[harf]] “yang datang untuk sesuatu makna”. Tiada jenis keempat, jadi setiap perkataan yang anda temui dalam al-Qurʾān atau dalam Risāla al-Shāfiʿī ialah salah satu daripada ketiga-tiga ini.",
    "How to recognise a noun":
        "Cara mengenal pasti isim",
    "A noun is known by its signs, and one sign is enough: the [[khafd]] ending; [[tanwin]]; the article [[al|al-]]; and coming after one of the [[huruf_khafd]] or the [[huruf_qasam]].":
        "Isim dikenali dengan tanda-tandanya, dan satu tanda sudah cukup: akhiran [[khafd]]; [[tanwin]]; kata sandang [[al|al-]]; dan datang selepas salah satu daripada [[huruf_khafd]] atau [[huruf_qasam]].",
    "Al-Fātiḥa has {tanwin} words with tanwīn, so that sign waits for a later sūra. The count is taken from the corpus, not assumed.":
        "Al-Fātiḥa mempunyai {tanwin} perkataan dengan tanwīn, jadi tanda itu menunggu sūra yang kemudian. Bilangan ini diambil daripada korpus, bukan diandaikan.",
    "Al-ḥamdu takes the article al-, so it is a noun.":
        "Al-ḥamdu mengambil artikel al-, jadi ia adalah isim.",
    "Ism comes after the particle bi-, so it is a noun.":
        "Isim datang selepas huruf bi-, jadi ia adalah isim.",
    "Rabbi ends in khafḍ, the -i of the genitive, so it is a noun.":
        "Rabbi berakhir dengan khafḍ, iaitu -i bagi genitif, jadi ia isim.",
    "The particles of khafḍ":
        "Huruf-huruf khafḍ",
    "Ibn Ājurrūm names them: min, ilā, ʿan, ʿalā, fī, rubba, bi-, ka- and li-. Three of them, bi-, ka- and li-, are a single letter written onto the front of the next word.":
        "Ibn Ājurrūm menyebutnya: min, ilā, ʿan, ʿalā, fī, rubba, bi-, ka- dan li-. Tiga daripadanya, bi-, ka- dan li-, ialah satu huruf yang ditulis bersambung di hadapan perkataan seterusnya.",
    "Li-, “for”, written onto Allāh: li-llāhi.":
        "Li-, “bagi”, ditulis bersambung pada Allāh: li-llāhi.",
    "ʿAlā, “upon”, here with the pronoun -him attached.":
        "ʿAlā, “atas”, di sini dengan kata ganti -him yang bersambung.",
    "The particles of oath":
        "Huruf-huruf sumpah",
    "The particles of oath are wa-, bi- and ta-, as in wa-llāhi, “by God”; ta- comes only before Allāh, as in ta-llāhi. A noun after any of them is a noun for that reason alone.":
        "Huruf sumpah ialah wa-, bi- dan ta-, seperti wa-llāhi, “demi Allah”; ta- hanya datang sebelum Allāh, seperti ta-llāhi. Isim selepas mana-mana daripadanya ialah isim kerana sebab itu sahaja.",
    "How to recognise a verb":
        "Cara mengenal pasti fiil",
    "The verb has four signs of its own: [[qad]]; the [[sin|sa-]] and [[sawfa]] of the future; and the [[ta_tanith]]. A sign shows that a word is a verb, but its absence shows nothing: none of al-Fātiḥa's verbs carries one. The test is whether the word would take one: you can say sa-naʿbudu, “we will worship”, or qad anʿama, “He has blessed”. The command is the exception to this test, as the third example shows.":
        "Fiil mempunyai empat tanda khusus: [[qad]]; [[sin|sa-]] dan [[sawfa]] bagi masa hadapan; serta [[ta_tanith]]. Tanda menunjukkan bahawa sesuatu perkataan itu fiil, tetapi ketiadaannya tidak menunjukkan apa-apa: tiada satu pun fiil dalam al-Fātiḥa yang membawanya. Ujiannya ialah sama ada perkataan itu boleh menerimanya: anda boleh berkata sa-naʿbudu, “kami akan menyembah”, atau qad anʿama, “Dia telah memberi nikmat”. Perintah ialah pengecualian bagi ujian ini, seperti yang ditunjukkan oleh contoh ketiga.",
    "Naʿbudu, “we worship”: it would take sa- or qad.":
        "Naʿbudu, “kami menyembah”: ia boleh menerima sa- atau qad.",
    "A trap: the tāʾ of anʿamta is not the verb's sign. It carries a vowel and is the subject, “you”: a pronoun, and a word of its own. The sign is a tāʾ with no vowel, as in qālat, “she said”. Ibn Hishām counts a tāʾ like this one among the signs of the NOUN: a noun is known by something being said about it, like the tāʾ of ḍarabtu, “I struck”.":
        "Perangkap: tāʾ pada anʿamta bukan tanda fiil. Ia berbaris dan ialah pelaku, “engkau”: kata ganti, dan satu perkataan tersendiri. Tanda itu ialah tāʾ yang tidak berbaris, seperti pada qālat, “dia (perempuan) berkata”. Ibn Hishām mengira tāʾ seperti ini antara tanda ISIM: isim dikenali dengan sesuatu dikhabarkan tentangnya, seperti tāʾ pada ḍarabtu, “aku memukul”.",
    "Ihdi, “guide”, is a command, and a command takes none of the four. Ibn Ājurrūm's list does not cover the imperative; you will meet its sign later.":
        "Ihdi, “tunjukilah”, ialah perintah, dan perintah tidak menerima satu pun daripada empat tanda itu. Senarai Ibn Ājurrūm tidak merangkumi perintah; anda akan bertemu tandanya kemudian.",
    "The particle":
        "Huruf",
    "A [[harf]] is whatever takes neither the noun's signs nor the verb's. Many are short and hang on the front of other words.":
        "[[harf]] ialah apa sahaja yang tidak menerima tanda isim mahupun tanda fiil. Banyak daripadanya pendek dan bersambung di hadapan perkataan lain.",
    "Wa-, “and”, written onto iyyāka.":
        "Wa-, “dan”, ditulis bersambung pada iyyāka.",
    "Bi-, “with”, written onto ismi.":
        "Bi-, “dengan”, ditulis bersambung pada ismi.",
    "Count with the grammarians, not the spaces":
        "Kira seperti ahli nahu, bukan mengikut ruang",
    "One written word can hold several words in the grammarians' sense. Bismi is two: the particle bi- and the noun ism. Ihdinā is the verb ihdi and the pronoun -nā, “us”. Pronouns count as nouns. Al-Fātiḥa is {written} words as written and {kalimat} words as the grammarians count them. Sort them all in the practice below.":
        "Satu perkataan bertulis boleh mengandungi beberapa perkataan menurut ahli nahu. Bismi ialah dua: huruf bi- dan isim ism. Ihdinā ialah fiil ihdi dan kata ganti -nā, “kami”. Kata ganti dikira sebagai isim. Al-Fātiḥa ialah {written} perkataan mengikut tulisan dan {kalimat} perkataan mengikut kiraan ahli nahu. Susun semuanya dalam latihan di bawah.",
    "Bi- + ism.":
        "Bi- + ism.",
    "Ihdi + -nā.":
        "Ihdi + -nā.",
    "Iyyāka, “You”: a pronoun, and so a noun. Placed before its verb, it gives the sense “You alone”.":
        "Iyyāka, “Engkau”: kata ganti, maka ia isim. Diletakkan sebelum fiilnya, ia memberi makna “Hanya Engkau”.",
    "Iʿrāb: why endings change":
        "Iʿrāb: mengapa hujung perkataan berubah",
    "Say which of the four states a word of the Qurʾān is in, and whether its ending can change at all.":
        "Menyatakan dalam keadaan mana daripada empat keadaan sesuatu perkataan al-Qurʾān berada, dan sama ada hujungnya boleh berubah sama sekali.",
    "Which state is each highlighted word in? Words whose ending cannot change are left out.":
        "Dalam keadaan manakah setiap perkataan yang diserlahkan? Perkataan yang hujungnya tidak boleh berubah tidak disertakan.",
    "What iʿrāb is":
        "Apakah iʿrāb itu",
    "Ibn Ājurrūm defines [[irab]] as the change at the ends of words, caused by the different [[amil|governors]] that come onto them, “audibly or by assumption”. So a word's last vowel is not part of its spelling, learned once: it answers to what governs the word. By assumption means the change is there even where it cannot be heard, as on a word ending in a long -ā.":
        "Ibn Ājurrūm mentakrifkan [[irab]] sebagai perubahan pada hujung perkataan, disebabkan oleh [[amil|ʿāmil]] berbeza yang masuk ke atasnya, “secara lafaz atau secara taqdir”. Jadi baris terakhir sesuatu perkataan bukan sebahagian daripada ejaannya yang dipelajari sekali: ia mengikut apa yang mempengaruhi perkataan itu. Secara taqdir bermaksud perubahan itu ada walaupun tidak dapat didengar, seperti pada perkataan yang berakhir dengan -ā panjang.",
    "After li-, “for”: Allāhi, ending in -i.":
        "Selepas li-, “bagi”: Allāhi, berakhir dengan -i.",
    "In al-Ikhlāṣ the same word is Allāhu, ending in -u. Nothing in it has changed but the last vowel.":
        "Dalam al-Ikhlāṣ perkataan yang sama ialah Allāhu, berakhir dengan -u. Tiada apa yang berubah padanya kecuali baris terakhir.",
    "Four states":
        "Empat keadaan",
    "An ending is in one of four states: [[raf]], [[nasb]], [[khafd]] or [[jazm]]. Their usual signs are -u, -a, -i, and no vowel at all. The next lesson gives the other signs, which are letters rather than vowels.":
        "Hujung perkataan berada dalam salah satu daripada empat keadaan: [[raf]], [[nasb]], [[khafd]] atau [[jazm]]. Tanda biasanya ialah -u, -a, -i, dan tiada baris langsung. Pelajaran seterusnya memberikan tanda-tanda lain, yang berupa huruf, bukan baris.",
    "Al-ḥamdu: -u, so rafʿ.":
        "Al-ḥamdu: -u, jadi rafʿ.",
    "Al-ṣirāṭa: -a, so naṣb.":
        "Al-ṣirāṭa: -a, jadi naṣb.",
    "Rabbi: -i, so khafḍ.":
        "Rabbi: -i, jadi khafḍ.",
    "Yalid: no vowel on its last letter, so jazm.":
        "Yalid: tiada baris pada huruf terakhirnya, jadi jazm.",
    "Kufuwan: tanwīn doubles the vowel and the state reads the same, -an for naṣb. Al-Fātiḥa has no tanwīn; al-Ikhlāṣ has it twice.":
        "Kufuwan: tanwīn menggandakan baris dan keadaannya dibaca sama, -an bagi naṣb. Al-Fātiḥa tiada tanwīn; al-Ikhlāṣ ada dua.",
    "Nouns and verbs share three":
        "Isim dan fiil berkongsi tiga",
    "Nouns take rafʿ, naṣb and khafḍ, and never jazm. Verbs take rafʿ, naṣb and jazm, and never khafḍ. That is why khafḍ was a sign of the noun in lesson 1: a verb cannot have it.":
        "Isim menerima rafʿ, naṣb dan khafḍ, dan tidak sekali-kali jazm. Fiil menerima rafʿ, naṣb dan jazm, dan tidak sekali-kali khafḍ. Sebab itulah khafḍ menjadi tanda isim dalam pelajaran 1: fiil tidak boleh menerimanya.",
    "Naʿbudu, “we worship”: a present verb in rafʿ, ending in -u. Ibn Ājurrūm says the present verb stays in rafʿ until a particle of naṣb or of jazm comes before it.":
        "Naʿbudu, “kami menyembah”: fiil kini dalam rafʿ, berakhir dengan -u. Ibn Ājurrūm berkata fiil kini kekal dalam rafʿ sehingga huruf naṣb atau huruf jazm datang sebelumnya.",
    "Wa-lam yūlad, “nor was He born”: lam is first in Ibn Ājurrūm's list of the particles of jazm, and the verb after it ends with no vowel.":
        "Wa-lam yūlad, “dan Dia tidak diperanakkan”: lam ialah yang pertama dalam senarai huruf jazm Ibn Ājurrūm, dan fiil selepasnya berakhir tanpa baris.",
    "Words whose ending never changes":
        "Perkataan yang hujungnya tidak pernah berubah",
    "Ibn Hishām divides words in two. A [[murab]] word's ending changes with what governs it. A [[mabni]] word keeps one ending wherever it stands, like hāʾulāʾi, “these”, always with -i. Pronouns and relative nouns are mabnī, and among verbs only the present verb has iʿrāb.":
        "Ibn Hishām membahagikan perkataan kepada dua. Hujung perkataan [[murab]] berubah mengikut apa yang mempengaruhinya. Perkataan [[mabni]] mengekalkan satu hujung di mana pun ia berada, seperti hāʾulāʾi, “ini”, sentiasa dengan -i. Kata ganti dan isim mausul adalah mabnī, dan antara fiil hanya fiil kini yang mempunyai iʿrāb.",
    "Huwa, “He”: a pronoun. Its -a is not naṣb; it is the word's fixed ending.":
        "Huwa, “Dia”: kata ganti. -a padanya bukan naṣb; ia hujung tetap perkataan itu.",
    "Alladhīna, “those who”: a relative noun, mabnī.":
        "Alladhīna, “orang-orang yang”: isim mausul, mabnī.",
    "Ihdi, “guide”: a command. Here the two books differ, and you should know both. Ibn Ājurrūm says the past verb always ends in -a and the command is always in jazm.":
        "Ihdi, “tunjukilah”: perintah. Di sini kedua-dua kitab berbeza, dan anda patut mengetahui kedua-duanya. Ibn Ājurrūm berkata fiil lampau sentiasa berakhir dengan -a dan perintah sentiasa dalam jazm.",
    "Qul, “say”: Ibn Hishām calls the command mabnī, built on its final silence, rather than in jazm. They agree on what you see, an ending that does not move, and differ on what to call it.":
        "Qul, “katakanlah”: Ibn Hishām menamakan perintah itu mabnī, dibina atas sukun di hujungnya, bukan dalam jazm. Mereka sepakat tentang apa yang anda lihat, iaitu hujung yang tidak bergerak, dan berbeza tentang namanya.",
    "The signs of iʿrāb":
        "Tanda-tanda iʿrāb",
    "Ḍamma, wāw, alif and nūn for rafʿ, and the rest.":
        "Ḍamma, wāw, alif dan nūn untuk rafʿ, dan yang lain.",
    "The verb":
        "Fiil",
    "Past, present and command, and which endings each can take.":
        "Masa lampau, masa kini dan perintah, serta akhiran mana yang boleh diambil oleh masing-masing.",
    "Roots and patterns":
        "Akar dan pola",
    "The root, the pattern, and how to find a word in the dictionary.":
        "Akar, pola, dan cara mencari perkataan dalam kamus.",
    "syntax":
        "sintaksis",
    "The study of how words combine into sentences and why their endings change.":
        "Kajian tentang bagaimana perkataan bergabung menjadi ayat dan mengapa akhiran mereka berubah.",
    "morphology":
        "morfologi",
    "The study of the forms of a single word: its root, its pattern, and the changes made to them.":
        "Kajian tentang bentuk satu perkataan: akarnya, polanya, dan perubahan yang dibuat padanya.",
    "speech, a sentence":
        "ucapan, satu ayat",
    "An utterance, composed of more than one word, that gives a complete sense, by the conventions of the language.":
        "Lafaz yang tersusun daripada lebih daripada satu perkataan, yang memberi makna yang lengkap, mengikut ketetapan bahasa.",
    "word":
        "perkataan",
    "A single utterance: one noun, verb or particle.":
        "Satu lafaz: satu isim, fiil atau huruf.",
    "utterance":
        "lafaz",
    "Sound made up of letters.":
        "Bunyi yang terdiri daripada huruf.",
    "composed":
        "tersusun",
    "Made of two or more words.":
        "Terdiri daripada dua perkataan atau lebih.",
    "giving complete sense":
        "memberi makna yang lengkap",
    "Leaving the listener with a full meaning, not waiting for more.":
        "Meninggalkan pendengar dengan makna yang lengkap, tanpa menunggu lagi.",
    "convention":
        "ketetapan bahasa",
    "The way the language was set: Arabic words used as the Arabs use them.":
        "Cara bahasa itu ditetapkan: perkataan Arab digunakan sebagaimana kaum Arab menggunakannya.",
    "noun":
        "isim",
    "A word with a meaning of its own and no time attached: a person, thing, quality or pronoun.":
        "Perkataan yang mempunyai makna sendiri dan tidak terikat dengan masa: orang, benda, sifat atau kata ganti.",
    "verb":
        "fiil",
    "A word with a meaning of its own and a time attached: past, present or command.":
        "Perkataan yang mempunyai makna sendiri dan terikat dengan masa: lampau, kini atau perintah.",
    "particle":
        "huruf",
    "A word that takes neither the noun's signs nor the verb's, and whose meaning shows only with other words.":
        "Kata yang tidak mengambil tanda isim atau fiil, dan maknanya hanya diketahui bersama kata lain.",
    "the genitive":
        "genitif",
    "The state of a noun after a particle of khafḍ or after another noun it belongs to, usually marked by -i. Al-Ājurrūmiyya calls it khafḍ; most later books call it jarr.":
        "Keadaan isim selepas huruf khafḍ atau selepas isim lain yang disandarkan kepadanya, biasanya ditandakan dengan -i. Al-Ājurrūmiyya menamakannya khafḍ; kebanyakan kitab terkemudian menamakannya jarr.",
    "nunation":
        "tanwīn",
    "An n-sound at the end of a noun, written by doubling the final vowel mark: -un, -an, -in.":
        "Bunyi n di hujung isim, ditulis dengan menggandakan baris akhir: -un, -an, -in.",
    "the article al-":
        "kata sandang al-",
    "The definite article al-, “the”. It is itself a particle, and only a noun takes it.":
        "Kata sandang tentu al-. Ia sendiri ialah huruf, dan hanya isim yang menerimanya.",
    "particles of the genitive":
        "huruf-huruf khafḍ",
    "min, ilā, ʿan, ʿalā, fī, rubba, bi-, ka- and li-. A noun after one of them is in khafḍ.":
        "min, ilā, ʿan, ʿalā, fī, rubba, bi-, ka- dan li-. Isim selepas salah satu daripadanya berada dalam keadaan khafḍ.",
    "particles of oath":
        "huruf sumpah",
    "wa-, bi- and ta-, as in wa-llāhi, “by God”.":
        "wa-, bi- dan ta-, seperti wa-llāhi, “demi Allah”.",
    "already, indeed":
        "sudah, sesungguhnya",
    "A particle. Before a past verb it means “has already” or “indeed”; before a present verb, “sometimes” or “certainly”. Only a verb takes it.":
        "Huruf. Sebelum fiil lampau ia bermaksud “sudah” atau “sungguh”; sebelum fiil kini, “kadang-kadang” atau “pasti”. Hanya fiil yang menerimanya.",
    "the future sa-":
        "sa- untuk masa hadapan",
    "The prefix sa- on a present verb, making it future: sa-naʿbudu, “we will worship”.":
        "Imbuhan sa- pada fiil mudhari yang menjadikannya masa hadapan: sa-naʿbudu, \"kami akan menyembah\".",
    "will":
        "akan",
    "A particle of the future before a present verb; it is often said to point farther ahead than sa-.":
        "Huruf masa hadapan sebelum fiil kini; ia sering dikatakan menunjukkan masa yang lebih jauh daripada sa-.",
    "the unvowelled feminine t":
        "t feminin yang tidak berbaris",
    "A -t with no vowel on a past verb when the doer is feminine: qālat, “she said”.":
        "-t yang tidak berbaris pada fiil lampau apabila pelakunya perempuan: qālat, “dia (perempuan) berkata”.",
    "inflection, case":
        "infleksi, iʿrāb",
    "The change at the end of a word caused by the words that govern it, heard or understood.":
        "Perubahan pada hujung perkataan yang disebabkan oleh perkataan yang mempengaruhinya, sama ada didengar atau difahami.",
    "governor":
        "pengaruh (ʿāmil)",
    "The word that causes another word's ending to change.":
        "Kata yang menyebabkan akhir kata lain berubah.",
    "declinable":
        "yang boleh berubah",
    "A word whose ending changes with the words that govern it.":
        "Perkataan yang hujungnya berubah mengikut perkataan yang mempengaruhinya.",
    "indeclinable":
        "tidak boleh berubah",
    "A word whose ending never changes, such as hāʾulāʾi, “these”.":
        "Kata yang akhirannya tidak pernah berubah, seperti hāʾulāʾi, \"ini\".",
    "the nominative":
        "nominatif",
    "One of the four states of an ending, usually marked by -u. A word in it is marfūʿ.":
        "Salah satu daripada empat keadaan hujung perkataan, biasanya ditandakan dengan -u. Perkataan dalam keadaan ini ialah marfūʿ.",
    "the accusative":
        "akusatif",
    "One of the four states, usually marked by -a. A word in it is manṣūb.":
        "Salah satu daripada empat keadaan, biasanya ditandakan dengan -a. Kata dalam keadaan itu adalah manṣūb.",
    "the jussive":
        "jusif",
    "A state of the present verb only, usually marked by no vowel. A verb in it is majzūm.":
        "Keadaan yang khusus bagi fiil kini, biasanya ditandakan dengan tiada baris. Fiil dalam keadaan ini ialah majzūm.",
    "root":
        "akar",
    "A word's root: the letters that carry its core meaning, usually three. Ibn Fāris calls a root with its core sense an aṣl; modern books often say jidhr.":
        "Akar sesuatu perkataan: huruf-huruf yang membawa makna terasnya, biasanya tiga. Ibn Fāris menamakan akar beserta makna terasnya aṣl; kitab moden sering menyebutnya jidhr.",
    "pattern":
        "pola",
    "The shape a root is poured into, written with the letters f-ʿ-l: mālik is on the pattern fāʿil.":
        "Bentuk yang akar dituangkan ke dalamnya, ditulis dengan huruf f-ʿ-l: mālik berada pada pola fāʿil.",
    "pronoun":
        "kata ganti",
    "A word standing for a person or thing: anā, -nā, -ka, -him. Grammatically a noun.":
        "Kata yang mewakili orang atau benda: anā, -nā, -ka, -him. Secara tatabahasa ialah isim.",
    "the past verb":
        "fiil lampau",
    "A verb for a finished action: anʿama, “He blessed”.":
        "Fiil bagi perbuatan yang telah selesai: anʿama, “Dia memberi nikmat”.",
    "the present verb":
        "fiil mudhari",
    "A verb for an action now or to come: naʿbudu, “we worship”.":
        "Fiil untuk tindakan sekarang atau yang akan datang: naʿbudu, \"kami menyembah\".",
    "the command":
        "perintah",
    "A verb that orders: ihdi, “guide”.":
        "Fiil yang memerintah: ihdi, “tunjukilah”.",
    "active participle":
        "isim fāʿil",
    "A noun for the one who does the action, on the pattern fāʿil: mālik, “owner”.":
        "Isim bagi yang melakukan perbuatan, menurut pola fāʿil: mālik, \"pemilik\".",
    "adjective":
        "sifat",
    "A noun describing another: al-raḥmān, al-raḥīm.":
        "Isim yang menerangkan isim lain: al-raḥmān, al-raḥīm.",
    "augmented form":
        "bentuk yang ditambah",
    "A verb with letters added to its root to change the meaning: nastaʿīnu, Form X.":
        "Fiil yang ditambah huruf pada akarnya untuk mengubah makna: nastaʿīnu, Bentuk X.",
},
}
