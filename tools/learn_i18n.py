# -*- coding: utf-8 -*-
# SPDX-License-Identifier: GPL-3.0-or-later
# Wasl - a verifiable nasab. Copyright (C) 2026 Hendra Saputra.
"""Malay for the learning section, reviewed line by line.

Drafted by tools/assist.py (qwen3.5:9b), passed its checks, then reviewed for meaning: 72 of
117 lines were rewritten, every one of which had passed. build_learn.check() re-runs the
checks on each line and fails on a line whose English no longer exists, so a changed lesson
cannot keep a stale translation. A string missing here is shown in English. English stays
the default language of the page; Malay is chosen with the language switch.

To add or refresh: `assist.py translate-learn --lang ms`, review drafts/learn_ms.json, mark
each line reviewed, and copy it here. Never copy an unreviewed draft."""

TR = {"ms": {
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
    "al-Iʿrāb":
        "al-Iʿrāb",
    "Why word endings change, and the four states of an ending.":
        "Mengapa akhiran kata berubah, dan empat keadaan bagi sebuah akhiran.",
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
}}
