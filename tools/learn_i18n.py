# -*- coding: utf-8 -*-
# SPDX-License-Identifier: GPL-3.0-or-later
# Wasl - a verifiable nasab. Copyright (C) 2026 Hendra Saputra.
"""Malay and Indonesian for the learning section, reviewed line by line.

Drafted by tools/assist.py (qwen3.5:9b through lesson 5, the Codex CLI after), passed its checks, then reviewed for meaning. Lesson 1:
72 of 117 Malay lines and 77 Indonesian rewritten; lessons 2 and 3: most of
24 and 47 in each; the curriculum's 96 titles and claims, nearly all; lesson 4's 35, most. Every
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
    "Four written words and a complete sense: praise belongs to God, Lord of the worlds.":
        "Empat kata tertulis dan satu makna yang lengkap: segala puji bagi Allah, Tuhan seluruh alam.",
    "A word is not yet speech":
        "Satu kata belum menjadi kalam",
    "Al-ḥamdu, “the praise”, on its own: a word, not yet a sentence.":
        "Al-ḥamdu, “pujian”, sendirian: satu kata, belum menjadi kalimat.",
    "Three kinds, and no fourth":
        "Tiga jenis, dan tidak ada yang keempat",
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
    "Li-, “for”, written onto Allāh: li-llāhi.":
        "Li-, “bagi”, ditulis menyambung pada Allāh: li-llāhi.",
    "ʿAlā, “upon”, here with the pronoun -him attached.":
        "ʿAlā, “atas”, di sini dengan kata ganti -him yang menyambung.",
    "The particles of oath":
        "Huruf-huruf sumpah",
    "How to recognise a verb":
        "Cara mengenali fiil",
    "The verb has four signs of its own: [[qad]]; the [[sin|sa-]] and [[sawfa]] of the future; and the [[ta_tanith]]. A sign shows that a word is a verb, but its absence shows nothing: none of al-Fātiḥa's verbs carries one. The test is whether the word would take one: you can say sa-naʿbudu, “we will worship”, or qad anʿama, “He has blessed”. The command is the exception to this test, as the third example shows.":
        "Fiil memiliki empat tanda khusus: [[qad]]; [[sin|sa-]] dan [[sawfa]] untuk masa depan; serta [[ta_tanith]]. Tanda menunjukkan bahwa sebuah kata adalah fiil, tetapi ketiadaannya tidak menunjukkan apa pun: tidak ada satu pun fiil dalam al-Fātiḥa yang membawanya. Ujiannya adalah apakah kata itu bisa menerimanya: Anda bisa mengatakan sa-naʿbudu, “kami akan menyembah”, atau qad anʿama, “Dia telah memberi nikmat”. Perintah adalah pengecualian dari ujian ini, seperti ditunjukkan oleh contoh ketiga.",
    "Naʿbudu, “we worship”: it would take sa- or qad.":
        "Naʿbudu, “kami menyembah”: ia bisa menerima sa- atau qad.",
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
    "Read a word's state from its sign, including the signs that are letters, and the signs that cannot be heard.":
        "Membaca keadaan sebuah kata dari tandanya, termasuk tanda yang berupa huruf dan tanda yang tidak terdengar.",
    "Which state is each highlighted word in? Read the sign, not only the last vowel.":
        "Dalam keadaan apa setiap kata yang disorot? Baca tandanya, bukan hanya harakat terakhir.",
    "Rafʿ: ḍamma, and three letters":
        "Rafʿ: ḍamma, dan tiga huruf",
    "Rafʿ has four signs: ḍamma, wāw, alif and nūn. Ḍamma is the usual one: on a single noun, a [[jam_taksir|broken plural]], a [[jam_muannath|sound feminine plural]], and a present verb with nothing joined to its end. The three letters take its place in words built another way.":
        "Rafʿ memiliki empat tanda: ḍamma, wāw, alif, dan nūn. Ḍamma adalah tanda yang biasa: pada isim tunggal, [[jam_taksir|jamak taksir]], [[jam_muannath|jamak muannats salim]], dan fiil sekarang yang tidak bersambung apa pun di akhirnya. Ketiga huruf itu menggantikannya pada kata yang dibentuk dengan cara lain.",
    "Aʿbudu, “I worship”: a present verb with nothing joined to its end, so ḍamma.":
        "Aʿbudu, “aku menyembah”: fiil sekarang yang tidak bersambung apa pun di akhirnya, jadi ḍamma.",
    "Ḥablun, “a rope”: a single noun, with tanwīn on its ḍamma.":
        "Ḥablun, “seutas tali”: isim tunggal, dengan tanwīn pada ḍammanya.",
    "The wāw":
        "Wāw",
    "The wāw shows rafʿ in two places: the [[jam_mudhakkar|sound masculine plural]], which ends in -ūna, and the [[asma_khamsa|five nouns]], which Ibn Ājurrūm lists as abūka, akhūka, ḥamūka, fūka and dhū māl.":
        "Wāw menunjukkan rafʿ di dua tempat: [[jam_mudhakkar|jamak mudzakkar salim]], yang berakhir dengan -ūna, dan [[asma_khamsa|isim yang lima]], yang disebutkan Ibn Ājurrūm: abūka, akhūka, ḥamūka, fūka, dan dhū māl.",
    "Al-kāfirūna, “the disbelievers”: the wāw of -ūna is the sign. The -na after it is not.":
        "Al-kāfirūna, “orang-orang kafir”: wāw pada -ūna adalah tandanya. -na setelahnya bukan tanda.",
    "ʿĀbidun, “a worshipper”: one, so ḍamma.":
        "ʿĀbidun, “seorang penyembah”: satu orang, jadi ḍamma.",
    "ʿĀbidūna, “worshippers”: many, so the wāw. The same word, the same state, a different sign.":
        "ʿĀbidūna, “para penyembah”: banyak, jadi wāw. Kata yang sama, keadaan yang sama, tanda yang berbeda.",
    "The alif":
        "Alif",
    "The alif shows rafʿ in the [[muthanna|dual]], and only there.":
        "Alif menunjukkan rafʿ pada [[muthanna|mutsanna]], dan hanya di situ.",
    "Yadā, “the two hands”: a dual, its rafʿ shown by the alif.":
        "Yadā, “kedua tangan”: mutsanna, rafʿnya ditunjukkan oleh alif.",
    "The nūn":
        "Nūn",
    "The nūn shows rafʿ on a present verb with a subject pronoun joined to it: of two, of many, or of a woman spoken to. These are the [[afal_khamsa|five verbs]].":
        "Nūn menunjukkan rafʿ pada fiil sekarang yang bersambung dengan kata ganti pelaku: untuk dua orang, banyak orang, atau seorang perempuan yang diajak bicara. Inilah [[afal_khamsa|fiil yang lima]].",
    "Taʿbudūna, “you worship”, said to many: the -ū- is the subject, and the nūn after it is the sign of rafʿ. Aʿbudu, “I worship”, in the same āya, shows the same state by ḍamma.":
        "Taʿbudūna, “kalian menyembah”, kepada banyak orang: -ū- adalah pelakunya, dan nūn setelahnya adalah tanda rafʿ. Aʿbudu, “aku menyembah”, dalam āya yang sama, menunjukkan keadaan yang sama dengan ḍamma.",
    "Naṣb, and a kasra in the place of fatḥa":
        "Naṣb, dan kasra menggantikan fatḥa",
    "Naṣb has five signs: fatḥa; alif, for the five nouns, as in Ibn Ājurrūm's raʾaytu abāka, “I saw your father”; kasra; yāʾ, for the dual and the plural; and dropping the nūn of the five verbs. The kasra is the trap: it shows naṣb on a sound feminine plural, which never takes fatḥa.":
        "Naṣb memiliki lima tanda: fatḥa; alif, untuk isim yang lima, seperti contoh Ibn Ājurrūm raʾaytu abāka, “aku melihat ayahmu”; kasra; yāʾ, untuk mutsanna dan jamak; dan membuang nūn fiil yang lima. Kasra adalah jebakannya: ia menunjukkan naṣb pada jamak muannats salim, yang tidak pernah menerima fatḥa.",
    "Al-insāna, “man”: fatḥa, the usual sign.":
        "Al-insāna, “manusia”: fatḥa, tanda yang biasa.",
    "Al-ṣāliḥāti, “righteous deeds”: in naṣb, yet ending in -i. A sound feminine plural shows naṣb by kasra.":
        "Al-ṣāliḥāti, “amal saleh”: dalam keadaan naṣb, namun berakhir dengan -i. Jamak muannats salim menunjukkan naṣb dengan kasra.",
    "Khafḍ: kasra, yāʾ and fatḥa":
        "Khafḍ: kasra, yāʾ, dan fatḥa",
    "Khafḍ has three signs: kasra; yāʾ, for the five nouns, the dual and the plural; and fatḥa, on a [[mamnu|noun that takes no tanwīn]].":
        "Khafḍ memiliki tiga tanda: kasra; yāʾ, untuk isim yang lima, mutsanna, dan jamak; dan fatḥa, pada [[mamnu|isim yang tidak menerima tanwīn]].",
    "Al-ʿālamīna, “the worlds”: khafḍ by the yāʾ of -īna. In rafʿ the same plural would end in -ūna, as al-kāfirūna does.":
        "Al-ʿālamīna, “seluruh alam”: khafḍ dengan yāʾ pada -īna. Dalam rafʿ, jamak yang sama akan berakhir dengan -ūna, seperti al-kāfirūna.",
    "Abī, “father of”: one of the five nouns, in khafḍ by its yāʾ.":
        "Abī, “ayah dari”: salah satu isim yang lima, dalam keadaan khafḍ dengan yāʾnya.",
    "Jazm: sukūn, or a letter dropped":
        "Jazm: sukūn, atau huruf yang dibuang",
    "Jazm has two signs: sukūn, on a present verb whose last letter is sound; and dropping a letter, on one whose last letter is weak, and on the five verbs, which lose their nūn.":
        "Jazm memiliki dua tanda: sukūn, pada fiil sekarang yang huruf akhirnya huruf sahih; dan membuang huruf, pada fiil yang huruf akhirnya huruf illat, serta pada fiil yang lima, yang kehilangan nūnnya.",
    "When the sign cannot be heard":
        "Ketika tanda tidak terdengar",
    "Lesson 2 said the change comes “audibly or by assumption”. These sūras have both kinds side by side.":
        "Pelajaran 2 menyebut perubahan itu terjadi “secara lafaz atau secara taqdir”. Keduanya terdapat berdampingan dalam sūra ini.",
    "Dīnukum, “your religion”: rafʿ, heard as ḍamma.":
        "Dīnukum, “agama kalian”: rafʿ, terdengar sebagai ḍamma.",
    "Dīni, “my religion”, in the same āya: the same state, yet it ends in -i. The “my”, not written here, takes the ending's place, and the ḍamma is there by assumption.":
        "Dīni, “agamaku”, dalam āya yang sama: keadaan yang sama, namun berakhir dengan -i. “-ku” yang tidak tertulis di sini menempati akhirnya, dan ḍamma itu ada secara taqdir.",
    "Sa-yaṣlā, “he will burn”: a present verb in rafʿ, but it ends in an alif, which cannot carry a ḍamma. Its sa- is a sign of the verb from lesson 1.":
        "Sa-yaṣlā, “dia akan terbakar”: fiil sekarang dalam keadaan rafʿ, tetapi berakhir dengan alif, yang tidak bisa menerima ḍamma. Sa-nya adalah tanda fiil dari pelajaran 1.",
    "Gender: masculine and feminine":
        "Mudzakkar dan muannats",
    "Tell a masculine noun from a feminine one, with or without a sign, and see the verb and the adjective follow it.":
        "Membedakan isim mudzakkar dari isim muannats, dengan atau tanpa tanda, dan melihat fiil serta sifat mengikutinya.",
    "Is each highlighted noun masculine or feminine? Some feminines have no sign.":
        "Apakah setiap isim yang disorot itu mudzakkar atau muannats? Sebagian muannats tidak bertanda.",
    "Two genders, and the signs of the feminine":
        "Dua jenis, dan tanda-tanda muannats",
    "Imraʾatu-hu, “his wife”: feminine, with the tāʾ, written open here because a pronoun follows.":
        "Imraʾatu-hu, “istrinya”: muannats, dengan tāʾ, ditulis terbuka di sini karena diikuti kata ganti.",
    "Ḥammālata, “the carrier”: the tāʾ added to a masculine pattern, ḥammāl.":
        "Ḥammālata, “pembawa”: tāʾ ditambahkan pada bentuk mudzakkar, ḥammāl.",
    "Al-ṣāliḥāti: a feminine plural in -āt.":
        "Al-ṣāliḥāti: jamak muannats dengan -āt.",
    "The sign is not the gender":
        "Tanda bukan jenisnya",
    "Nāran, “a fire”: feminine, with no sign at all.":
        "Nāran, “api”: muannats, tanpa tanda sama sekali.",
    "Ḥablun, “a rope”: masculine, and no sign either.":
        "Ḥablun, “seutas tali”: mudzakkar, dan juga tanpa tanda.",
    "A feminine doer makes the verb feminine":
        "Pelaku muannats menjadikan fiilnya muannats",
    "When the doer is feminine, the verb before it takes a sign of the feminine: qāmat Hind, “Hind stood”, and ṭalaʿat al-shams, “the sun rose”. The sign is the -t with no vowel that lesson 1 called a sign of the verb.":
        "Jika pelakunya muannats, fiil sebelumnya menerima tanda muannats: qāmat Hind, “Hind berdiri”, dan ṭalaʿat al-shams, “matahari terbit”. Tanda itu adalah -t tanpa harakat yang disebut tanda fiil di pelajaran 1.",
    "Tabbat yadā, “perish the two hands”: yad, “hand”, is feminine, so its verb takes the -t.":
        "Tabbat yadā, “binasalah kedua tangan”: yad, “tangan”, adalah muannats, maka fiilnya menerima -t.",
    "Real and figurative feminine":
        "Muannats hakiki dan muannats majazi",
    "Qad jāʾat-kum mawʿiẓatun, “an admonition has come to you”: the -t, for a figurative feminine. Jāʾa, without it, would be right as well.":
        "Qad jāʾat-kum mawʿiẓatun, “telah datang kepadamu pelajaran”: -t itu untuk muannats majazi. Jāʾa, tanpanya, juga benar.",
    "Qālati l-aʿrābu, “the Bedouins said”: a broken plural of men, and the verb takes the -t.":
        "Qālati l-aʿrābu, “orang-orang Arab Badui berkata”: jamak taksir laki-laki, dan fiilnya menerima -t.",
    "The adjective follows its noun":
        "Sifat mengikuti isimnya",
    "An adjective follows its noun in gender, as it follows it in state. A feminine noun takes a feminine adjective, even when the noun itself shows no sign.":
        "Sifat mengikuti isimnya dalam jenis, sebagaimana mengikutinya dalam keadaan. Isim muannats menerima sifat muannats, meskipun isim itu sendiri tidak bertanda.",
    "Nāran dhāta lahabin, “a fire of flame”: dhāta is the feminine of dhū, because nār is feminine.":
        "Nāran dhāta lahabin, “api yang bergejolak”: dhāta adalah bentuk muannats dari dhū, karena nār muannats.",
    "Al-ṣirāṭa l-mustaqīma, “the straight path”: masculine after a masculine noun.":
        "Al-ṣirāṭa l-mustaqīma, “jalan yang lurus”: mudzakkar setelah isim mudzakkar.",
    "Word":
        "Kalimah",
    "Declension":
        "Iʿrāb",
    "Gender":
        "Mudzakkar dan muannats",
    "is feminine":
        "adalah muannats",
    "is masculine":
        "adalah mudzakkar",
    "Number":
        "Mufrad, mutsanna, dan jamak",
    "is singular":
        "adalah mufrad",
    "is dual":
        "adalah mutsanna",
    "is plural":
        "adalah jamak",
    "Kind":
        "Ma'rifah dan nakirah",
    "is indefinite":
        "adalah nakirah",
    "is definite":
        "adalah ma'rifah",
    "Introduction to Compounds":
        "Pengantar murakkab",
    "is a nominal sentence: it opens with a noun in rafʿ, and has no verb":
        "adalah jumlah ismiyyah: diawali isim dalam keadaan rafʿ, dan tidak ada fiil",
    "Conjunctival Compound":
        "Murakkab athfi",
    "is joined by wa- to the word before, in the same state":
        "disambung dengan wa- ke kata sebelumnya, dalam keadaan yang sama",
    "Adjectival Compound":
        "Murakkab taushifi",
    "is an adjective, following its noun's state":
        "adalah sifat, mengikuti keadaan isim yang disifatinya",
    "Nominal Sentence":
        "Jumlah ismiyyah",
    "is in rafʿ (the nominative)":
        "berada dalam keadaan rafʿ",
    "Detached Nominal Pronouns":
        "Dhamir munfashil marfu'",
    "is a pronoun standing on its own":
        "adalah kata ganti yang berdiri sendiri",
    "Additive Compound":
        "Murakkab idhafi",
    "is the second term of an annexation, in khafḍ":
        "adalah mudhaf ilaih, dalam keadaan khafḍ",
    "Attached Genitive Pronouns":
        "Dhamir muttashil majrur",
    "carries a pronoun joined to it":
        "membawa kata ganti yang bersambung dengannya",
    "is called with yā":
        "dipanggil dengan yā",
    "Genitive Compound":
        "Jar dan majrur",
    "follows a particle of khafḍ":
        "datang setelah huruf khafḍ",
    "Demonstrative Compound":
        "Murakkab isyari",
    "is a demonstrative":
        "adalah isim isyarah",
    "Interrogative Pronouns":
        "Isim istifham, kata tanya",
    "is a word of asking":
        "adalah kata tanya",
    "Relative Pronouns":
        "Isim maushul",
    "is a relative noun":
        "adalah isim maushul",
    "Root Words and Patterns":
        "Akar kata dan wazan",
    "is on the pattern fāʿil":
        "mengikuti wazan fāʿil",
    "is on the pattern faʿala":
        "mengikuti wazan faʿala",
    "Past Tense, Active Voice":
        "Fiil madhi ma'lum",
    "is a past verb":
        "adalah fiil lampau",
    "The Subject with the Past Tense, and Negation":
        "Fa'il bersama fiil madhi, dan cara menafikan",
    "is a particle of negation":
        "adalah huruf nafi",
    "Verbal Sentence":
        "Jumlah fi'liyyah",
    "is a verbal sentence: it opens with its verb":
        "adalah jumlah fi'liyyah: diawali fiilnya",
    "is the doer, in rafʿ after its verb":
        "adalah pelaku, dalam keadaan rafʿ setelah fiilnya",
    "Intransitive and Transitive Verbs":
        "Fiil lazim dan muta'addi",
    "is in naṣb (the accusative)":
        "berada dalam keadaan naṣb",
    "Phrases in the Verbal Sentence":
        "Murakkab dalam jumlah fi'liyyah",
    "Past Tense, Passive Voice":
        "Fiil madhi majhul",
    "is a passive verb":
        "adalah fiil majhul",
    "Ditransitive Verbs":
        "Fiil yang memiliki dua maf'ul",
    "Imperfect Tense, Active Voice":
        "Fiil mudhari' ma'lum",
    "is a present verb":
        "adalah fiil sekarang",
    "Future, Negative and Passive of the Imperfect":
        "Masa depan, penafian, dan majhul fiil sekarang",
    "is made future by sa-":
        "dijadikan masa depan dengan sa-",
    "Groups of Triliteral Verbs":
        "Bab-bab fiil tsulatsi mujarrad",
    "Types of Past Tense":
        "Jenis-jenis fiil madhi",
    "Moods of the Imperfect":
        "Iʿrāb fiil sekarang",
    "is a present verb in naṣb":
        "adalah fiil sekarang dalam keadaan naṣb",
    "is a verb in jazm":
        "adalah fiil dalam keadaan jazm",
    "Imperative and Negative Imperative":
        "Amar dan nahi: perintah dan larangan",
    "is a command":
        "adalah perintah",
    "is a prohibition: a verb put in jazm by lā":
        "adalah larangan: fiil yang di-jazm oleh lā",
    "Triliteral Derived Verb Forms":
        "Bab-bab fiil tsulatsi mazid",
    "is a Form IV verb":
        "adalah fiil Bentuk IV",
    "is a Form X verb":
        "adalah fiil Bentuk X",
    "Derived Nouns":
        "Isim musytaq",
    "is a verbal noun":
        "adalah mashdar, isim bagi perbuatan",
    "Active Participle":
        "Isim fāʿil",
    "is an active participle":
        "adalah isim fāʿil",
    "Passive Participle":
        "Isim mafʿūl",
    "is a passive participle":
        "adalah isim mafʿūl",
    "is on the pattern mafʿūl":
        "mengikuti wazan mafʿūl",
    "Adjectival Nouns":
        "Sifat musyabbahah, sejenis isim sifat",
    "is on the pattern faʿīl":
        "mengikuti wazan faʿīl",
    "Nouns of Colours and Defects":
        "Isim warna dan cacat",
    "is on the pattern afʿal":
        "mengikuti wazan afʿal",
    "Hyperbolic Participle":
        "Shighah mubalaghah",
    "is on the pattern faʿʿāl":
        "mengikuti wazan faʿʿāl",
    "Nouns of Time and Place":
        "Isim zaman dan makan",
    "is on the pattern mafʿil":
        "mengikuti wazan mafʿil",
    "Nouns of Instrument":
        "Isim alat",
    "is on the pattern mifʿāl":
        "mengikuti wazan mifʿāl",
    "Comparative and Superlative":
        "Isim tafdhil: perbandingan",
    "Unsound Verbs":
        "Fiil yang tidak shahih",
    "has a root whose middle letter is weak":
        "akarnya berhuruf illat di tengah",
    "has a root whose last letter is weak":
        "akarnya berhuruf illat di akhir",
    "Hamzated Verbs":
        "Fiil mahmuz",
    "has a hamza in its root":
        "akarnya mengandung hamzah",
    "Doubled Verbs":
        "Fiil mudha'af",
    "has a doubled root":
        "akarnya rangkap",
    "Rules of Assimilation":
        "Hukum idgham dan fakkul idgham",
    "Assimilated Verbs":
        "Fiil mitsal",
    "has a root whose first letter is weak":
        "akarnya berhuruf illat di awal",
    "Hollow Verbs":
        "Fiil ajwaf",
    "Defective Verbs":
        "Fiil naqish",
    "Doubly Weak Verbs":
        "Fiil lafif",
    "has a root with two weak letters":
        "akarnya memiliki dua huruf illat",
    "Noun Case":
        "Iʿrāb isim",
    "is in khafḍ (the genitive)":
        "berada dalam keadaan khafḍ",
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
    "masculine":
        "mudzakkar",
    "A noun of the masculine gender. It has no sign of its own.":
        "Isim berjenis mudzakkar. Ia tidak punya tanda sendiri.",
    "feminine":
        "muannats",
    "A noun of the feminine gender. It usually ends in a tāʾ or an alif of the feminine, but some have no sign: nār, “fire”, yad, “hand”.":
        "Isim berjenis muannats. Biasanya berakhir dengan tāʾ atau alif taʾnīth, tetapi ada yang tidak bertanda: nār, “api”, yad, “tangan”.",
    "the alif of the feminine":
        "alif taʾnīth, alif muannats",
    "A feminine sign at the end of a noun: short, as in Salmā, or long with a hamza, as in ṣaḥrāʾ, “desert”.":
        "Tanda muannats di akhir isim: pendek, seperti Salmā, atau panjang dengan hamzah, seperti ṣaḥrāʾ, “gurun”.",
    "the real feminine":
        "muannats hakiki",
    "A female being: a woman, a she-camel. A verb whose doer it is takes the feminine sign.":
        "Makhluk betina: seorang perempuan, seekor unta betina. Fiil yang pelakunya demikian menerima tanda muannats.",
    "the figurative feminine":
        "muannats majazi",
    "A word feminine only in the language, such as shams, “sun”. Its verb may take the feminine sign or leave it.":
        "Kata yang muannats hanya dalam bahasa, seperti shams, “matahari”. Fiilnya boleh menerima tanda muannats atau meninggalkannya.",
    "the broken plural":
        "jamak taksir",
    "A plural made by changing the inside of the word, as kitāb, kutub. It shows its state as a single noun does.":
        "Jamak yang dibentuk dengan mengubah bagian dalam kata, seperti kitāb, kutub. Ia menunjukkan keadaannya seperti isim tunggal.",
    "the sound masculine plural":
        "jamak mudzakkar salim",
    "A plural that keeps the singular whole and adds -ūna in rafʿ and -īna in naṣb and khafḍ: kāfir, kāfirūna.":
        "Jamak yang mempertahankan bentuk tunggalnya utuh dan menambahkan -ūna dalam rafʿ dan -īna dalam naṣb dan khafḍ: kāfir, kāfirūna.",
    "the sound feminine plural":
        "jamak muannats salim",
    "A plural in -āt: ṣāliḥa, ṣāliḥāt. It shows naṣb by kasra, never by fatḥa.":
        "Jamak dengan -āt: ṣāliḥa, ṣāliḥāt. Ia menunjukkan naṣb dengan kasra, tidak pernah dengan fatḥa.",
    "the dual":
        "mutsanna",
    "Two of a thing: -āni in rafʿ, -ayni in naṣb and khafḍ. Its nūn drops when the word is joined to the next.":
        "Dua dari sesuatu: -āni dalam rafʿ, -ayni dalam naṣb dan khafḍ. Nūnnya gugur ketika kata itu disandarkan kepada kata setelahnya.",
    "the five nouns":
        "isim yang lima",
    "abū, akhū, ḥamū, fū and dhū: they show their state by a long vowel, wāw in rafʿ, alif in naṣb, yāʾ in khafḍ.":
        "abū, akhū, ḥamū, fū, dan dhū: keadaannya ditunjukkan oleh vokal panjang, wāw dalam rafʿ, alif dalam naṣb, yāʾ dalam khafḍ.",
    "the five verbs":
        "fiil yang lima",
    "A present verb with a subject pronoun of two, of many, or of a woman spoken to joined to it. Rafʿ shows by its nūn; naṣb and jazm by dropping the nūn.":
        "Fiil sekarang yang bersambung dengan kata ganti pelaku untuk dua orang, banyak orang, atau seorang perempuan yang diajak bicara. Rafʿnya ditunjukkan oleh nūn; naṣb dan jazmnya dengan membuang nūn.",
    "the diptote":
        "isim ghairu munsharif",
    "A noun that takes no tanwīn and shows khafḍ by fatḥa. Many proper names are of this kind.":
        "Isim yang tidak menerima tanwīn dan menunjukkan khafḍ dengan fatḥa. Banyak nama diri termasuk jenis ini.",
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
    "Number: one, two, many":
        "Bilangan: satu, dua, banyak",
    "Tell a singular noun from a dual and a plural, and the three kinds of plural from each other.":
        "Membedakan isim mufrad dari mutsanna dan jamak, serta membedakan tiga jenis jamak satu sama lain.",
    "Is each highlighted noun singular, dual or plural?":
        "Apakah setiap isim yang disorot mufrad, mutsanna, atau jamak?",
    "One, two, many":
        "Satu, dua, banyak",
    "Al-insāna, “man”: one.":
        "Al-insāna, “manusia”: satu.",
    "Yadā, “the two hands”: two.":
        "Yadā, “kedua tangan”: dua.",
    "Al-kāfirūna, “the disbelievers”: many.":
        "Al-kāfirūna, “orang-orang kafir”: banyak.",
    "The dual":
        "Mutsanna",
    "The dual adds an ending to the singular: -āni in rafʿ, -ayni in naṣb and khafḍ. Its sign is a letter, the alif or the yāʾ, as lesson 3 showed.":
        "Mutsanna menambahkan akhiran pada bentuk mufrad: -āni dalam rafʿ, -ayni dalam naṣb dan khafḍ. Tandanya berupa huruf, alif atau yāʾ, seperti yang ditunjukkan pelajaran 3.",
    "Jannatāni, “two gardens”: janna, “garden”, with -āni.":
        "Jannatāni, “dua kebun”: janna, “kebun”, dengan -āni.",
    "ʿAynāni, “two springs”: rafʿ, shown by the alif.":
        "ʿAynāni, “dua mata air”: rafʿ, ditunjukkan oleh alif.",
    "The dual before an annexed noun":
        "Mutsanna yang disandarkan pada isim berikutnya",
    "Yadā: still a dual in rafʿ by the alif, with its nūn gone.":
        "Yadā: tetap mutsanna dalam rafʿ dengan alif, hanya nūnnya yang gugur.",
    "The sound masculine plural":
        "Jamak mudzakkar salim",
    "The [[jam_mudhakkar|sound masculine plural]] keeps the singular whole and adds -ūna in rafʿ, -īna in naṣb and khafḍ. It is “sound” because the singular inside it is not broken.":
        "[[jam_mudhakkar|Jamak mudzakkar salim]] membiarkan bentuk mufradnya utuh lalu menambahkan -ūna dalam rafʿ, -īna dalam naṣb dan khafḍ. Ia disebut “salim” (selamat) karena bentuk mufrad di dalamnya tidak dipecah.",
    "ʿĀbidun, “a worshipper”: one.":
        "ʿĀbidun, “seorang penyembah”: satu.",
    "ʿĀbidūna, “worshippers”: ʿābid kept whole, with -ūna.":
        "ʿĀbidūna, “para penyembah”: ʿābid tetap utuh, ditambah -ūna.",
    "Al-ḍāllīna, “those who go astray”: -īna, in khafḍ.":
        "Al-ḍāllīna, “orang-orang yang sesat”: -īna, dalam khafḍ.",
    "Words treated as that plural":
        "Kata yang diperlakukan seperti jamak itu",
    "Some words take the endings of the sound masculine plural without being a regular one. Ibn Hishām lists them, and al-ʿālamūna, “the worlds”, is among them: it is declined “like the plural”.":
        "Sebagian kata memakai akhiran jamak mudzakkar salim padahal bukan jamak yang biasa. Ibn Hishām menyebutkan daftarnya, dan al-ʿālamūna, “alam semesta”, termasuk di dalamnya: ia diiʿrābkan “seperti jamak”.",
    "Al-ʿālamīna: khafḍ by the yāʾ, as a plural would show it.":
        "Al-ʿālamīna: khafḍ dengan yāʾ, sebagaimana jamak menunjukkannya.",
    "The sound feminine plural":
        "Jamak muannats salim",
    "The [[jam_muannath|sound feminine plural]] adds -āt. Ibn Hishām defines it as what is pluralised “with an added alif and tāʾ”, and repeats that it shows naṣb by kasra. His example is a phrase of the Qurʾān, khalaqa l-samāwāti, “He created the heavens”.":
        "[[jam_muannath|Jamak muannats salim]] menambahkan -āt. Ibn Hishām mendefinisikannya sebagai yang dijamakkan “dengan tambahan alif dan tāʾ”, dan mengulang bahwa ia menunjukkan naṣb dengan kasra. Contohnya adalah penggalan Al-Qurʾān, khalaqa l-samāwāti, “Dia menciptakan langit”.",
    "Al-ṣāliḥāti, “righteous deeds”: ṣāliḥa with -āt.":
        "Al-ṣāliḥāti, “amal-amal saleh”: ṣāliḥa dengan -āt.",
    "Al-samāwāti, “the heavens”, in another āya.":
        "Al-samāwāti, “langit”, dalam āya yang lain.",
    "The broken plural":
        "Jamak taksir",
    "The [[jam_taksir|broken plural]] changes the inside of the word instead of adding an ending: ṭāʾir, “a bird”, ṭayr, “birds”. Ibn Ājurrūm puts it with the singular: both show rafʿ by ḍamma, naṣb by fatḥa and khafḍ by kasra. There is no single pattern to learn, so each broken plural is learned with its word.":
        "[[jam_taksir|Jamak taksir]] mengubah bagian dalam kata, bukan menambahkan akhiran: ṭāʾir, “seekor burung”, ṭayr, “burung-burung”. Ibn Ājurrūm mengelompokkannya bersama mufrad: keduanya menunjukkan rafʿ dengan ḍamma, naṣb dengan fatḥa, dan khafḍ dengan kasra. Tidak ada satu pola yang bisa dihafal, jadi setiap jamak taksir dipelajari bersama katanya.",
    "Ṭayran, “birds”, with tanwīn like any singular.":
        "Ṭayran, “burung-burung”, dengan tanwīn seperti mufrad mana pun.",
    "the singular":
        "mufrad",
    "One of a thing. It shows its state by vowels, as the broken plural does.":
        "Satu dari sesuatu. Ia menunjukkan keadaannya dengan harakat, seperti jamak taksir.",
    "Indefinite and definite":
        "Nakirah dan makrifat",
    "Say whether a noun is definite or indefinite, and which of the kinds of definite it is.":
        "Sebutkan apakah isim itu makrifat atau nakirah, dan termasuk jenis isim makrifat yang mana.",
    "Is each highlighted noun definite or indefinite?":
        "Apakah setiap isim yang disorot makrifat atau nakirah?",
    "The indefinite":
        "Nakirah",
    "An [[nakira|indefinite]] noun is “common in its kind”: it fits any one of its kind and singles out none, as rajul, “a man”, does. Ibn Ājurrūm gives a test: an indefinite noun is one that could take al-, as rajul becomes al-rajul.":
        "Isim [[nakira|nakirah]] itu “umum dalam jenisnya”: ia cocok untuk siapa saja dari jenisnya dan tidak mengkhususkan satu pun, seperti rajul, “seorang laki-laki”. Ibn Ājurrūm memberi sebuah ujian: isim nakirah adalah isim yang bisa menerima al-, seperti rajul menjadi al-rajul.",
    "Ḥablun, “a rope”: some rope, no rope in particular.":
        "Ḥablun, “seutas tali”: tali apa saja, bukan tali yang tertentu.",
    "Tanwīn and al-":
        "Tanwīn dan al-",
    "Most indefinite nouns you meet carry [[tanwin]], and a noun with al- never does. Ḥablun has tanwīn; al-ḥaṭabi, in the āya before it, has al- and none. So tanwīn is usually the first thing to look for. It is not the only sign: a plural in -ūna takes no tanwīn, and is indefinite all the same.":
        "Kebanyakan isim nakirah yang Anda temui memakai [[tanwin]], sedangkan isim yang memakai al- tidak pernah. Ḥablun memakai tanwīn; al-ḥaṭabi, dalam āya sebelumnya, memakai al- dan tidak memakai tanwīn. Jadi, tanwīn biasanya menjadi hal pertama yang perlu dicari. Itu bukan satu-satunya tanda: bentuk jamak berakhiran -ūna tidak memakai tanwīn, tetapi tetap nakirah.",
    "Al-ḥaṭabi, “the firewood”: al-, and no tanwīn.":
        "Al-ḥaṭabi, “kayu bakar”: al-, dan tanpa tanwīn.",
    "ʿĀbidūna, “worshippers”: no tanwīn, no al-.":
        "ʿĀbidūna, “para penyembah”: tanpa tanwīn, tanpa al-.",
    "The definite: five kinds":
        "Makrifat: lima jenis",
    "A [[marifa|definite]] noun points to one thing in particular. Ibn Ājurrūm counts five kinds: the pronoun, as anā, “I”; the [[alam|proper name]], as Zayd and Makka; the [[mubham|demonstrative]], as hādhā, “this”; the noun with al-; and a noun annexed to any of these four.":
        "Isim [[marifa|makrifat]] menunjuk pada satu hal tertentu. Ibn Ājurrūm menghitung lima jenis: kata ganti, seperti anā, “saya”; [[alam|nama diri]], seperti Zayd dan Makka; [[mubham|kata tunjuk]], seperti hādhā, “ini”; isim yang memakai al-; dan isim yang disandarkan kepada salah satu dari empat jenis tersebut.",
    "Anā, “I”: a pronoun.":
        "Anā, “saya”: kata ganti.",
    "Allāhu: a proper name.":
        "Allāhu: nama diri.",
    "Dhālika, “that”: a demonstrative.":
        "Dhālika, “itu”: kata tunjuk.",
    "Al-ṣamadu: definite by al-.":
        "Al-ṣamadu: makrifat karena al-.",
    "Definite through the word it is annexed to":
        "Makrifat melalui kata yang disandarkan kepadanya",
    "The fifth kind has no sign of its own. Ibn Hishām says the annexed noun is “according to what it is annexed to”: definite if that word is definite, indefinite if it is not. Lesson 7 shows what annexation is.":
        "Jenis kelima tidak memiliki tanda tersendiri. Ibn Hishām mengatakan bahwa isim yang disandarkan mengikuti kata yang menjadi sandarannya: makrifat jika kata itu makrifat, dan nakirah jika tidak. Pelajaran 7 menjelaskan apa itu idhafah.",
    "Rabbi l-ʿālamīna, “Lord of the worlds”: rabbi has no al-, and is definite through al-ʿālamīna.":
        "Rabbi l-ʿālamīna, “Tuhan seluruh alam”: rabbi tidak memiliki al-, dan berstatus makrifat melalui al-ʿālamīna.",
    "Dīnu-kum, “your religion”: definite through the pronoun -kum.":
        "Dīnu-kum, “agamamu”: makrifat melalui kata ganti -kum.",
    "Dhāta lahabin, “of flame”: annexed to an indefinite noun, so it stays indefinite.":
        "Dhāta lahabin, “yang bergejolak”: disandarkan kepada isim nakirah, sehingga tetap nakirah.",
    "Alladhīna, “those who”: definite.":
        "Alladhīna, “orang-orang yang”: makrifat.",
    "Mā, “what”, in mā taʿbudūna, “what you worship”.":
        "Mā, “apa”, dalam mā taʿbudūna, “apa yang kalian sembah”.",
    "An annexation that does not make definite":
        "Idhafah yang tidak menjadikannya makrifat",
    "Ḥammālata l-ḥaṭabi, “carrier of firewood”: ḥammāla describes, and governs al-ḥaṭab.":
        "Ḥammālata l-ḥaṭabi, “pembawa kayu bakar”: ḥammāla menyifati, dan beramal pada al-ḥaṭab.",
    "the indefinite":
        "nakirah",
    "A noun that fits any one of its kind and singles out none: rajul, “a man”. It could take al-.":
        "Isim yang cocok untuk siapa pun dari jenisnya dan tidak mengkhususkan siapa pun: rajul, “seorang laki-laki”. Isim ini dapat menerima al-.",
    "the definite":
        "makrifat",
    "A noun that points to one thing in particular: a pronoun, a proper name, a demonstrative, a noun with al-, or a noun annexed to one of these.":
        "Isim yang menunjuk pada satu hal tertentu: kata ganti, nama diri, kata tunjuk, isim yang memakai al-, atau isim yang disandarkan pada salah satu dari jenis tersebut.",
    "the proper name":
        "nama diri",
    "The name of one person, place or thing: Zayd, Makka. A kunya such as Abū Lahab is one too.":
        "Nama seseorang, tempat, atau benda: Zayd, Makka. Kunya seperti Abū Lahab juga termasuk.",
    "the demonstrative":
        "isim isyarah",
    "Ibn Ājurrūm's name for the words that point: hādhā, hādhihi, hāʾulāʾi, “this, these”.":
        "Nama Ibn Ājurrūm untuk kata-kata yang menunjuk: hādhā, hādhihi, hāʾulāʾi, “ini, mereka ini”.",
    "the relative noun":
        "isim maushul",
    "Alladhī, allatī, mā, man: “who, which”. Ibn Hishām counts it among the definite.":
        "Alladhī, allatī, mā, man: “siapa, yang”. Ibn Hishām menggolongkannya sebagai makrifat.",
    "Compounds: words that belong together":
        "Gabungan kata: kata-kata yang saling berkaitan",
    "Tell a complete sentence from a phrase, and name the three phrases two nouns can make.":
        "Bedakan kalimat lengkap dari frasa, dan sebutkan tiga frasa yang dapat dibentuk oleh dua isim.",
    "How is each highlighted word joined to the word before it?":
        "Bagaimana setiap kata yang disorot dihubungkan dengan kata sebelumnya?",
    "Complete and incomplete":
        "Sempurna dan tidak sempurna",
    "Words joined together make a [[murakkab|compound]]. When the compound gives a complete sense it is [[kalam|speech]], a sentence. Ibn Hishām says the least it can be made of is two nouns, zaydun qāʾimun, “Zayd is standing”, or a verb and a noun, qāma zaydun, “Zayd stood”. A compound that leaves the sense open, such as “the house of Zayd”, is incomplete: a phrase. This lesson is about the phrases.":
        "Kata-kata yang dirangkai menjadi [[murakkab|susunan kata]]. Jika susunan kata itu menyampaikan makna yang utuh, itulah [[kalam|tuturan]], yaitu kalimat. Ibn Hishām menjelaskan bahwa bentuk paling sederhana terdiri dari dua isim, zaydun qāʾimun, “Zayd berdiri”, atau dari sebuah fiil dan sebuah isim, qāma zaydun, “Zayd telah berdiri”. Susunan kata yang maknanya belum lengkap, seperti “rumah Zayd”, disebut frasa. Pelajaran ini membahas frasa.",
    "Allāhu l-ṣamadu: two nouns, and a complete sense.":
        "Allāhu l-ṣamadu: dua isim, dan makna yang sempurna.",
    "Tabbat yadā abī lahabin: a verb and its doer.":
        "Tabbat yadā abī lahabin: sebuah fiil dan pelakunya.",
    "Annexation: “the … of …”":
        "Idhafah: “... dari ...”",
    "In [[idafa|annexation]] a noun is followed by a noun in khafḍ that completes it: ghulāmu zaydin, “Zayd's boy”. Ibn Hishām gives the meanings it carries: li-, “belonging to”, as in Zayd's boy; min, “made of”, as in khātamu ḥadīdin, “a ring of iron”; and fī, “in”, as in makru l-layli, “scheming by night”.":
        "Dalam [[idafa|idhafah]], sebuah isim diikuti isim dalam keadaan khafḍ yang melengkapinya: ghulāmu zaydin, “anak laki-laki Zayd”. Ibn Hishām menjelaskan makna yang dikandungnya: li-, “milik”, seperti pada anak laki-laki Zayd; min, “terbuat dari”, seperti pada khātamu ḥadīdin, “cincin dari besi”; dan fī, “di”, seperti pada makru l-layli, “bersekongkol pada malam hari”.",
    "Yawmi l-dīni, “the Day of Judgement”: al-dīni completes yawmi, and is in khafḍ.":
        "Yawmi l-dīni, “Hari Pembalasan”: al-dīni melengkapi yawmi, dan dalam keadaan khafḍ.",
    "The first noun loses al- and tanwīn":
        "Isim pertama kehilangan al- dan tanwīn",
    "Rabbi l-ʿālamīna: rabbi is bare, and al-ʿālamīna after it is in khafḍ.":
        "Rabbi l-ʿālamīna: rabbi tanpa al- dan tanwīn, dan al-ʿālamīna sesudahnya dalam keadaan khafḍ.",
    "Abī lahabin: abī has no tanwīn, lahabin does. Only the last noun of an annexation can take it.":
        "Abī lahabin: abī tidak memakai tanwīn, sedangkan lahabin memakainya. Hanya isim terakhir dalam idhafah yang dapat memakai tanwīn.",
    "The adjective: a noun and its description":
        "Sifat: isim dan deskripsinya",
    "In the [[naat|adjectival]] compound the second word describes the first, and follows it in its state and in being definite or indefinite. Lesson 9 is about it.":
        "Dalam susunan [[naat|naʿt]], kata kedua menerangkan kata pertama dan mengikutinya dalam keadaannya serta dalam makrifat atau nakirahnya. Pelajaran 9 membahasnya.",
    "Al-ṣirāṭa l-mustaqīma, “the straight path”: both definite, both in naṣb.":
        "Al-ṣirāṭa l-mustaqīma, “jalan yang lurus”: keduanya makrifat, keduanya dalam naṣb.",
    "Nāran ḥāmiyatan, “a blazing fire”: both indefinite.":
        "Nāran ḥāmiyatan, “api yang berkobar”: keduanya nakirah.",
    "The joined: two words and a particle":
        "Yang digabungkan: dua kata dan satu huruf",
    "In the [[atf|joined]] compound a particle, most often wa-, “and”, joins a word to the one before, and it takes the same state. Lesson 8 is about it.":
        "Dalam susunan [[atf|ʿaṭf]], sebuah huruf, paling sering wa-, “dan”, menghubungkan sebuah kata dengan kata sebelumnya, dan kata itu mengambil keadaan yang sama. Pelajaran 8 membahasnya.",
    "Al-shamsu wa-l-qamaru, “the sun and the moon”: both in rafʿ.":
        "Al-shamsu wa-l-qamaru, “matahari dan bulan”: keduanya dalam keadaan rafʿ.",
    "Al-raḥīmi after al-raḥmāni: both have al-, so naʿt.":
        "Al-raḥīmi setelah al-raḥmāni: keduanya memakai al-, jadi naʿt.",
    "Al-dīni after the bare yawmi: iḍāfa.":
        "Al-dīni sesudah yawmi yang tanpa al- dan tanwīn: iḍāfa.",
    "annexation":
        "idhafah",
    "A noun completed by the noun in khafḍ after it, “the … of …”: ghulāmu zaydin, “Zayd's boy”. The first noun takes neither al- nor tanwīn.":
        "Isim yang disempurnakan oleh isim dalam keadaan khafḍ setelahnya, “... milik ...”: ghulāmu zaydin, “anak laki-laki Zayd”. Isim pertama tidak menerima al- maupun tanwīn.",
    "the adjective":
        "sifat",
    "A word describing the noun before it, following it in state and in being definite or indefinite: al-ṣirāṭa l-mustaqīma.":
        "Kata yang menerangkan isim sebelumnya, mengikutinya dalam keadaan serta dalam hal makrifat atau nakirah: al-ṣirāṭa l-mustaqīma.",
    "joining":
        "penggabungan",
    "A word joined to the one before it by a particle such as wa-, taking the same state: al-shamsu wa-l-qamaru.":
        "Kata yang dihubungkan dengan kata sebelumnya oleh huruf seperti wa-, dengan keadaan yang sama: al-shamsu wa-l-qamaru.",
    "Joining words: ʿaṭf":
        "Penggabungan kata: ʿaṭf",
    "Find the word a joined word follows, and give it the same state.":
        "Temukan kata yang diikuti oleh kata yang dihubungkan, lalu berikan keadaan yang sama kepadanya.",
    "Which state is each highlighted joined word in? Look at the word it is joined to.":
        "Apa keadaan setiap kata yang dihubungkan yang disorot? Perhatikan kata tempat ia dihubungkan.",
    "Ten particles that join":
        "Sepuluh huruf yang menghubungkan",
    "[[atf|ʿAṭf]] joins a word to the one before it with a particle. Ibn Ājurrūm counts ten: wa-, fa-, thumma, aw, am, immā, bal, lā, lākin, and ḥattā in some places. The word before the particle is the [[matuf_alayh|one joined to]]; the word after it is the [[matuf|joined]] word.":
        "[[atf|ʿAṭf]] menghubungkan sebuah kata dengan kata sebelumnya melalui huruf. Ibn Ājurrūm menghitung sepuluh: wa-, fa-, thumma, aw, am, immā, bal, lā, lākin, dan ḥattā di beberapa tempat. Kata sebelum huruf itu adalah [[matuf_alayh|kata tempat ia dihubungkan]]; kata sesudahnya adalah kata [[matuf|yang dihubungkan]].",
    "Al-shamsu wa-l-qamaru, “the sun and the moon”: al-qamaru is joined to al-shamsu by wa-.":
        "Al-shamsu wa-l-qamaru, “matahari dan bulan”: al-qamaru dihubungkan dengan al-shamsu oleh wa-.",
    "The joined word takes the same state":
        "Kata yang dihubungkan mengambil keadaan yang sama",
    "Fākihatun wa-nakhlun wa-rummānun, “fruit, and palms, and pomegranates”: rafʿ, all three.":
        "Fākihatun wa-nakhlun wa-rummānun, “buah, pohon kurma, dan buah delima”: rafʿ, ketiganya.",
    "Al-kitāba wa-l-ḥikmata, “the Book and the wisdom”: naṣb, after the naṣb of al-kitāba.":
        "Al-kitāba wa-l-ḥikmata, “Kitab dan hikmah”: naṣb, setelah naṣb al-kitāba.",
    "Dhū l-jalāli wa-l-ikrāmi, “of majesty and honour”: khafḍ, after the khafḍ of al-jalāli.":
        "Dhū l-jalāli wa-l-ikrāmi, “yang memiliki keagungan dan kemuliaan”: dalam keadaan khafḍ, mengikuti khafḍ pada al-jalāli.",
    "Verbs join too":
        "Fiil juga bergabung",
    "The rule ends with jazm, which only a verb has: join to a verb in jazm and you put jazm. Ibn Ājurrūm's example is zaydun lam yaqum wa-lam yaqʿud, “Zayd did not stand and did not sit”.":
        "Kaidahnya berakhir dengan jazm, yang hanya dimiliki fiil: hubungkan dengan fiil dalam keadaan jazm, maka fiil itu menjadi jazm. Contoh dari Ibn Ājurrūm adalah zaydun lam yaqum wa-lam yaqʿud, “Zayd tidak berdiri dan tidak duduk”.",
    "Yartaʿ, “that he may enjoy himself”: in jazm, as the answer to a command.":
        "Yartaʿ, “agar ia dapat bersenang-senang”: dalam jazm, sebagai jawaban atas perintah.",
    "Wa-yalʿab, “and play”: joined to yartaʿ, so in jazm too.":
        "Wa-yalʿab, “dan bermain”: dihubungkan dengan yartaʿ, sehingga juga dalam keadaan jazm.",
    "Wa-, fa- and thumma":
        "Wa-, fa- dan thumma",
    "Thumma amātahu, “then He made him die”: after a life, so thumma.":
        "Thumma amātahu, “kemudian Dia mematikannya”: setelah kehidupan, maka thumma.",
    "Fa-aqbarahu, “and at once put him in a grave”: straight after, so fa-.":
        "Fa-aqbarahu, “dan segera menguburkannya”: langsung setelahnya, jadi fa-.",
    "Aw: one of the two":
        "Aw: salah satu dari dua",
    "Aw, “or”, is for one of two things or more. After a request it offers a choice; after a statement it shows doubt. The word after it still takes the state of the word before.":
        "Aw, “atau”, digunakan untuk salah satu dari dua hal atau lebih. Setelah permintaan, kata ini menawarkan pilihan; setelah pernyataan, kata ini menunjukkan keraguan. Kata setelahnya tetap mengikuti keadaan kata sebelumnya.",
    "the joined word":
        "kata yang dihubungkan",
    "The word after the particle of ʿaṭf: al-qamaru in al-shamsu wa-l-qamaru. It takes the state of the word it is joined to.":
        "Kata setelah huruf ʿaṭf: al-qamaru dalam al-shamsu wa-l-qamaru. Kata tersebut mengikuti keadaan kata yang disambungkannya.",
    "the word joined to":
        "kata tempat ia dihubungkan",
    "The word before the particle of ʿaṭf, whose state the joined word takes: al-shamsu in al-shamsu wa-l-qamaru.":
        "Kata sebelum huruf ʿaṭf, yang keadaannya diikuti oleh kata yang disambungkan: al-shamsu dalam al-shamsu wa-l-qamaru.",
    "Find a noun's adjective, and read its state, its definiteness and its gender from the noun it follows.":
        "Temukan naʿt sebuah isim, lalu baca keadaannya, makrifat atau nakirahnya, dan jenisnya dari isim yang diikutinya.",
    "Which state is each highlighted adjective in? Look at its noun.":
        "Dalam keadaan apa setiap naʿt yang disorot? Perhatikan isimnya.",
    "A follower":
        "Pengikut",
    "Al-ṣirāṭa l-mustaqīma: al-ṣirāṭa is in naṣb, so al-mustaqīma is.":
        "Al-ṣirāṭa l-mustaqīma: al-ṣirāṭa berstatus naṣb, begitu pula al-mustaqīma.",
    "Ka-ʿaṣfin maʾkūlin, “like eaten straw”: both in khafḍ.":
        "Ka-ʿaṣfin maʾkūlin, “seperti jerami yang dimakan”: keduanya dalam keadaan khafḍ.",
    "Three states, one rule":
        "Tiga keadaan, satu kaidah",
    "ʿAynun jāriyatun, “a flowing spring”: rafʿ.":
        "ʿAynun jāriyatun, “mata air yang mengalir”: rafʿ.",
    "Nāran ḥāmiyatan, “a blazing fire”: naṣb.":
        "Nāran ḥāmiyatan, “api yang menyala-nyala”: naṣb.",
    "Jannatin ʿāliyatin, “a lofty garden”: khafḍ.":
        "Jannatin ʿāliyatin, “taman yang tinggi”: khafḍ.",
    "Definite with definite":
        "Makrifat dengan makrifat",
    "A definite noun takes a definite adjective, with al-, and an indefinite noun an indefinite one, usually with tanwīn. That is how lesson 7 told naʿt from iḍāfa: in naʿt both words match.":
        "Isim makrifat menggunakan naʿt yang makrifat, dengan al-, dan isim nakirah menggunakan naʿt yang nakirah, biasanya dengan tanwīn. Begitulah pelajaran 7 membedakan naʿt dari iḍāfa: dalam naʿt, kedua kata cocok.",
    "Allāhi l-raḥmāni: a proper name, and an adjective with al-.":
        "Allāhi l-raḥmāni: nama diri dan naʿt dengan al-.",
    "Jāriyatun: indefinite, after the indefinite ʿaynun.":
        "Jāriyatun: nakirah, setelah ʿaynun yang nakirah.",
    "Gender and number":
        "Jenis kelamin dan bilangan",
    "The last pair looks like an exception, and you will meet it in the practice: a plural of things, not of people, often takes a feminine singular adjective. Neither book states that rule in these pages, so it is noted here, not taught. The state still follows the noun.":
        "Pasangan terakhir tampak seperti pengecualian, dan Anda akan menjumpainya dalam latihan: jamak untuk benda, bukan orang, sering memakai naʿt muannats mufrad. Kedua kitab tidak menyebutkan kaidah itu di halaman-halaman ini, jadi ia dicatat di sini, bukan diajarkan. Keadaannya tetap mengikuti isim.",
    "ʿĀliyatin: feminine, because jannatin is.":
        "ʿĀliyatin: muannats, karena jannatin juga muannats.",
    "Al-mustaqīma: masculine, because al-ṣirāṭa is.":
        "Al-mustaqīma: mudzakkar, karena al-ṣirāṭa juga mudzakkar.",
    "Namāriqu maṣfūfatun, “cushions set in rows”: a plural noun...":
        "Namāriqu maṣfūfatun, “bantal-bantal yang tersusun berbaris”: isim jamak...",
    "...and a feminine adjective, with no plural ending.":
        "...dan naʿt muannats, tanpa akhiran jamak.",
    "What the adjective is for":
        "Untuk apa naʿt digunakan",
    "Al-raḥmāni l-raḥīmi: two adjectives of Allāh, praise.":
        "Al-raḥmāni l-raḥīmi: dua naʿt bagi Allāh, pujian.",
    "the noun described":
        "isim yang disifati",
    "The noun an adjective describes and follows: al-ṣirāṭa in al-ṣirāṭa l-mustaqīma.":
        "Isim yang dijelaskan oleh naʿt dan diikuti olehnya: al-ṣirāṭa dalam al-ṣirāṭa l-mustaqīma.",
    "The nominal sentence: mubtadaʾ and khabar":
        "Jumlah ismiyyah: mubtadaʾ dan khabar",
    "Find the two parts of a nominal sentence, and say why both are in rafʿ.":
        "Temukan dua bagian dalam jumlah ismiyyah dan jelaskan mengapa keduanya dalam keadaan rafʿ.",
    "Which state is each highlighted word in? In a nominal sentence both parts are in rafʿ.":
        "Apa keadaan iʿrāb setiap kata yang disorot? Dalam jumlah ismiyyah, kedua bagiannya berada dalam keadaan rafʿ.",
    "The subject: the mubtadaʾ":
        "Subjek: mubtadaʾ",
    "A nominal sentence opens with a noun, the [[mubtada]], “what is begun with”. Ibn Ājurrūm defines it as a noun in rafʿ that is “bare of spoken governors”: no word before it puts it in its state. Its rafʿ comes from being where the sentence begins.":
        "Jumlah ismiyyah dimulai dengan isim, yaitu [[mubtada]], “sesuatu yang menjadi awal”. Ibn Ājurrūm mendefinisikannya sebagai isim dalam keadaan rafʿ yang “tanpa pengatur yang diucapkan”: tidak ada kata sebelumnya yang menentukan keadaannya. Rafʿ-nya berasal dari posisinya sebagai awal kalimat.",
    "Allāhu: the mubtadaʾ of Allāhu l-ṣamadu.":
        "Allāhu: mubtadaʾ dari Allāhu l-ṣamadu.",
    "The predicate: the khabar":
        "Predikat: khabar",
    "The [[khabar]] is what is said about the mubtadaʾ, and it is in rafʿ too: zaydun qāʾimun, “Zayd is standing”. Arabic needs no word for “is”: the two nouns side by side are already a sentence, as lesson 7 said.":
        "[[khabar]] adalah sesuatu yang dinyatakan tentang mubtadaʾ, dan ia juga dalam keadaan rafʿ: zaydun qāʾimun, “Zayd sedang berdiri”. Bahasa Arab tidak memerlukan kata untuk “adalah”: dua isim yang berdampingan sudah menjadi sebuah kalimat, seperti yang dijelaskan dalam pelajaran 7.",
    "Allāhu l-ṣamadu, “God is the Eternal”: two nouns, both in rafʿ.":
        "Allāhu l-ṣamadu, “Allah Yang Maha Kekal”: dua isim, keduanya dalam keadaan rafʿ.",
    "A pronoun can begin":
        "Sebuah kata ganti dapat mengawali",
    "The mubtadaʾ may be a pronoun: anā, naḥnu, anta, huwa and the rest, as in anā qāʾimun, “I am standing”.":
        "Mubtadaʾ dapat berupa kata ganti: anā, naḥnu, anta, huwa dan yang lainnya, seperti dalam anā qāʾimun, “Saya sedang berdiri”.",
    "Wa-lā anā ʿābidun, “nor am I a worshipper”: anā is the mubtadaʾ.":
        "Wa-lā anā ʿābidun, “dan aku bukan penyembah”: anā adalah mubtadaʾ.",
    "ʿĀbidun: the khabar, in rafʿ.":
        "ʿĀbidun: khabar, dalam keadaan rafʿ.",
    "A khabar that is a phrase":
        "Khabar yang berupa frasa",
    "The khabar need not be a single word. Ibn Ājurrūm lists four others: a particle of khafḍ with its noun, an adverb, a verb with its doer, and a second mubtadaʾ with its own khabar. Ibn Hishām's example of the first is al-ḥamdu li-llāhi: “praise” is the mubtadaʾ, and “belongs to God” the khabar.":
        "Khabar tidak harus berupa satu kata. Ibn Ājurrūm menyebutkan empat bentuk lainnya: huruf khafḍ beserta isim-nya, kata keterangan, fiil beserta pelakunya, dan mubtadaʾ kedua dengan khabar-nya sendiri. Contoh Ibn Hishām untuk bentuk pertama adalah al-ḥamdu li-llāhi: “pujian” adalah mubtadaʾ, dan “milik Allah” adalah khabar.",
    "Al-ḥamdu: the mubtadaʾ, in rafʿ.":
        "Al-ḥamdu: mubtadaʾ, dalam keadaan rafʿ.",
    "Li-llāhi: a particle with its noun, the khabar.":
        "Li-llāhi: sebuah huruf beserta isimnya, khabar.",
    "Wa-l-najmu wa-l-shajaru yasjudāni, “the stars and the trees bow down”: the khabar is a verb with its doer.":
        "Wa-l-najmu wa-l-shajaru yasjudāni, “bintang-bintang dan pepohonan bersujud”: khabar adalah fiil beserta pelakunya.",
    "Qul huwa llāhu aḥad":
        "Qul huwa llāhu aḥad",
    "When the khabar is a whole sentence, it usually holds a pronoun that points back to the mubtadaʾ: zaydun abūhu qāʾimun, “Zayd, his father is standing”. Ibn Hishām names one exception from the Qurʾān: qul huwa llāhu aḥad. Huwa is the mubtadaʾ, the sentence Allāhu aḥad is its khabar, and the khabar needs no pronoun, because it is itself what huwa stands for.":
        "Ketika khabar berupa kalimat utuh, biasanya kalimat itu memuat kata ganti yang merujuk kembali kepada mubtadaʾ: zaydun abūhu qāʾimun, “Zayd, ayahnya sedang berdiri”. Ibn Hishām menyebutkan satu pengecualian dari Al-Qurʾān: qul huwa llāhu aḥad. Huwa adalah mubtadaʾ, kalimat Allāhu aḥad adalah khabar-nya, dan khabar itu tidak memerlukan kata ganti karena kalimat itu sendiri adalah yang diwakili oleh huwa.",
    "Aḥadun: in rafʿ, in the sentence that is the khabar.":
        "Aḥadun: dalam keadaan rafʿ, di dalam kalimat yang menjadi khabar.",
    "When the khabar comes first":
        "Ketika khabar didahulukan",
    "The khabar may come before the mubtadaʾ: fī l-dāri zaydun, “in the house is Zayd”. Then the mubtadaʾ may even be indefinite, since Ibn Hishām allows an indefinite mubtadaʾ when it is general or made specific.":
        "Khabar dapat mendahului mubtadaʾ: fī l-dāri zaydun, “di dalam rumah ada Zayd”. Mubtadaʾ kemudian bahkan boleh berupa nakirah, karena Ibn Hishām membolehkan mubtadaʾ nakirah jika maknanya umum atau dibuat spesifik.",
    "Lakum dīnukum, “to you your religion”: lakum is the khabar, first; dīnukum the mubtadaʾ.":
        "Lakum dīnukum, “bagi kalian agama kalian”: lakum adalah khabar, didahulukan; dīnukum adalah mubtadaʾ.",
    "Fīhā fākihatun, “in it is fruit”: an indefinite mubtadaʾ after its khabar.":
        "Fīhā fākihatun, “di dalamnya terdapat buah”: mubtadaʾ nakirah setelah khabarnya.",
    "the subject":
        "subjek",
    "The noun a nominal sentence begins with, in rafʿ because nothing before it governs it: Allāhu in Allāhu l-ṣamadu.":
        "Isim yang menjadi awal jumlah ismiyyah, dalam keadaan rafʿ karena tidak ada apa pun sebelumnya yang beramal padanya: Allāhu dalam Allāhu l-ṣamadu.",
    "the predicate":
        "khabar",
    "What is said about the mubtadaʾ, also in rafʿ when it is a single noun: al-ṣamadu in Allāhu l-ṣamadu. It may also be a phrase or a sentence.":
        "Apa yang dikatakan tentang mubtadaʾ, juga dalam keadaan rafʿ ketika berupa satu isim: al-ṣamadu dalam Allāhu l-ṣamadu. Khabar juga dapat berupa frasa atau kalimat.",
    "The detached pronouns":
        "Kata ganti terpisah",
    "Name the twelve pronouns that stand on their own, and say whether each is the speaker, the one spoken to, or someone absent.":
        "Sebutkan dua belas kata ganti yang berdiri sendiri, dan nyatakan apakah masing-masing adalah pembicara, orang yang diajak bicara, atau orang yang tidak hadir.",
    "Who does each highlighted pronoun point to: the speaker, the one spoken to, or someone absent?":
        "Setiap kata ganti yang disorot merujuk kepada siapa: pembicara, orang yang diajak bicara, atau seseorang yang tidak hadir?",
    "Three persons":
        "Tiga pihak",
    "Anā, “I”: the speaker.":
        "Anā, “Saya”: orang yang berbicara.",
    "Antum, “you”: those spoken to.":
        "Antum, “kalian”: orang-orang yang diajak bicara.",
    "Huwa, “He”: the one spoken about.":
        "Huwa, “Dia”: orang yang dibicarakan.",
    "The twelve":
        "Dua belas",
    "Naḥnu aʿlamu, “We know best”: naḥnu, the speaker, more than one.":
        "Naḥnu aʿlamu, “Kami paling tahu”: naḥnu, pembicara, lebih dari satu orang.",
    "Fa-idhā hiya thuʿbānun, “and there it was, a serpent”: hiya, the absent and feminine.":
        "Fa-idhā hiya thuʿbānun, “maka tiba-tiba ia seekor ular”: hiya, yang tidak hadir dan muannats.",
    "A pronoun as the mubtadaʾ":
        "Kata ganti sebagai mubtadaʾ",
    "These twelve are the pronouns that begin a nominal sentence: anā qāʾimun, “I am standing”, naḥnu qāʾimūna, “we are standing”. The pronoun is the mubtadaʾ, and the khabar after it is in rafʿ. The pronoun is mabnī, as lesson 2 said, so it shows no sign: the rafʿ is seen on the khabar.":
        "Kedua belas ini adalah kata ganti yang mengawali jumlah ismiyyah: anā qāʾimun, “saya sedang berdiri”, naḥnu qāʾimūna, “kami sedang berdiri”. Kata ganti itu adalah mubtadaʾ, dan khabar setelahnya berstatus rafʿ. Kata ganti itu mabnī, seperti dijelaskan pada pelajaran 2, sehingga tidak menunjukkan tanda apa pun: rafʿ tampak pada khabar.",
    "Innamā anta mudhakkirun, “you are only a reminder”: anta, the mubtadaʾ.":
        "Innamā anta mudhakkirun, “engkau hanyalah pemberi peringatan”: anta adalah mubtadaʾ.",
    "Mudhakkirun: the khabar, in rafʿ.":
        "Mudhakkirun: khabar, dalam keadaan rafʿ.",
    "Wa-anta khayru l-rāḥimīna, “and You are the best of those who have mercy”: anta keeps its -a.":
        "Wa-anta khayru l-rāḥimīna, “dan Engkau sebaik-baik pemberi rahmat”: anta mempertahankan akhiran -a.",
    "Joined or standing alone":
        "Bersambung atau berdiri sendiri",
    "A pronoun that is heard is either [[muttasil]], joined to the word before it, like the -tu of qumtu, “I stood”, the -ka of akramaka, “he honoured you”, and the -hu of ghulāmuhu, “his boy”; or [[munfasil]], standing as a word of its own, like anā and anta. The twelve are all of this second kind. Iyyāya, Ibn Hishām's third example, stands alone too, but it is not among Ibn Ājurrūm's twelve: it is not a pronoun of rafʿ.":
        "Kata ganti yang terdengar ada dua: [[muttasil]], yang bersambung dengan kata sebelumnya, seperti -tu pada qumtu, “aku berdiri”, -ka pada akramaka, “dia memuliakanmu”, dan -hu pada ghulāmuhu, “anak lelakinya”; atau [[munfasil]], yang berdiri sebagai kata tersendiri, seperti anā dan anta. Kedua belas kata ganti itu semuanya termasuk jenis kedua ini. Iyyāya, contoh ketiga Ibn Hishām, juga berdiri sendiri, tetapi tidak termasuk dalam dua belas kata ganti Ibn Ājurrūm: ia bukan kata ganti rafʿ.",
    "Dīnukum, “your religion”: the “you” is -kum, joined to the noun.":
        "Dīnukum, “agama kalian”: “kalian” adalah -kum, yang bersambung dengan isim.",
    "Antum, the same “you”, standing alone.":
        "Antum, “kamu” yang sama, berdiri sendiri.",
    "Iyyāka, “You”: alone, but not one of the twelve.":
        "Iyyāka, “Engkau”: berdiri sendiri, tetapi bukan salah satu dari dua belas.",
    "The pronoun not heard":
        "Kata ganti yang tidak terdengar",
    "Some pronouns are not heard at all. Ibn Hishām calls them [[mustatir]], hidden: the doer of aqūmu, “I stand”, and taqūmu, “you stand”, is understood in the verb and must stay hidden. In zaydun yaqūmu, “Zayd stands”, the “he” of yaqūmu is hidden too, but Ibn Hishām calls that hidden by choice, not of necessity.":
        "Sebagian kata ganti sama sekali tidak terdengar. Ibn Hishām menyebutnya [[mustatir]], tersembunyi: pelaku aqūmu, “saya berdiri”, dan taqūmu, “kamu berdiri”, dipahami dari fiil dan harus tetap tersembunyi. Dalam zaydun yaqūmu, “Zayd berdiri”, kata “dia” pada yaqūmu juga tersembunyi, tetapi Ibn Hishām menyebutnya tersembunyi karena pilihan, bukan karena keharusan.",
    "Lā aʿbudu, “I do not worship”: the “I” is hidden in the verb.":
        "Lā aʿbudu, “saya tidak menyembah”: “saya” tersembunyi dalam fiil.",
    "the speaker":
        "pembicara",
    "The one speaking: anā, “I”, and naḥnu, “we”.":
        "Orang yang berbicara: anā, “saya”, dan naḥnu, “kami”.",
    "the one spoken to":
        "orang yang diajak bicara",
    "The one addressed: anta, anti, antumā, antum, antunna.":
        "Orang yang diajak bicara: anta, anti, antumā, antum, antunna.",
    "the absent":
        "yang tidak hadir",
    "The one spoken about, not present in the talk: huwa, hiya, humā, hum, hunna.":
        "Yang dibicarakan, tetapi tidak hadir dalam pembicaraan: huwa, hiya, humā, hum, hunna.",
    "detached":
        "terpisah",
    "A pronoun that stands as a word of its own: anā, anta, huwa.":
        "Kata ganti yang berdiri sebagai kata tersendiri: anā, anta, huwa.",
    "joined":
        "bersambung",
    "A pronoun joined to the word before it: the -kum of dīnukum.":
        "Kata ganti yang bersambung dengan kata sebelumnya: -kum pada dīnukum.",
    "hidden":
        "tersembunyi",
    "A pronoun understood but not heard: the “I” in aʿbudu, “I worship”.":
        "Kata ganti yang dipahami tetapi tidak terdengar: “saya” dalam aʿbudu, “saya menyembah”.",
    "Iḍāfa: one noun annexed to another":
        "Iḍāfa: satu isim disandarkan kepada isim lainnya",
    "Find the two terms of an iḍāfa, and say why the second is in khafḍ and the first has neither al- nor tanwīn.":
        "Temukan dua unsur iḍāfa, lalu jelaskan mengapa unsur kedua berstatus khafḍ dan unsur pertama tidak memakai al- maupun tanwīn.",
    "Which state is each highlighted word in? Each is one term of an iḍāfa: the second is in khafḍ, the first in the state of its place.":
        "Dalam keadaan apa setiap kata yang disorot? Masing-masing adalah salah satu unsur iḍāfa: unsur kedua dalam keadaan khafḍ, unsur pertama dalam keadaan sesuai dengan kedudukannya.",
    "The second way into khafḍ":
        "Cara kedua untuk khafḍ",
    "Maliki l-nāsi, “King of mankind”: al-nāsi, in khafḍ, is what maliki is annexed to.":
        "Maliki l-nāsi, “Raja manusia”: al-nāsi, dalam keadaan khafḍ, adalah kata yang menjadi tempat maliki disandarkan.",
    "“Of”, “made of”, “in”":
        "“Dari”, “terbuat dari”, “di dalam”",
    "No tanwīn, no nūn, no al-":
        "Tidak ada tanwīn, nūn, maupun al-",
    "The first term gives something up. Iḍāfa, Ibn Hishām says, never goes with tanwīn, nor with the nūn that follows an ending: the -āni of the dual, the -ūna of the plural. Yadāni, “two hands”, annexed becomes yadā. Nor does the first term take al-, apart from a few adjectives he lists.":
        "Unsur pertama melepaskan sesuatu. Menurut Ibn Hishām, iḍāfa tidak pernah menggunakan tanwīn maupun nūn yang mengikuti akhiran: -āni pada mutsanna dan -ūna pada bentuk jamak. Yadāni, “dua tangan”, ketika disandarkan menjadi yadā. Unsur pertama juga tidak memakai al-, kecuali beberapa naʿt yang ia sebutkan.",
    "Tabbat yadā abī lahabin, “perish the hands of Abū Lahab”: yadā, a dual, its nūn gone.":
        "Tabbat yadā abī lahabin, “binasalah kedua tangan Abū Lahab”: yadā, mutsanna, nūn-nya dihilangkan.",
    "Rabbi l-ʿālamīna: rabbi has neither al- nor tanwīn, and is definite through al-ʿālamīna.":
        "Rabbi l-ʿālamīna: rabbi tidak memiliki al- maupun tanwīn, dan berstatus makrifat melalui al-ʿālamīna.",
    "A chain":
        "Sebuah rangkaian",
    "The second term can itself be annexed. In māliki yawmi l-dīni, “Master of the Day of Judgement”, māliki is annexed to yawmi, and yawmi to al-dīni. Every term after the first is in khafḍ.":
        "Unsur kedua itu sendiri dapat disandarkan. Dalam māliki yawmi l-dīni, “Penguasa Hari Pembalasan”, māliki disandarkan kepada yawmi, dan yawmi kepada al-dīni. Setiap unsur setelah yang pertama dalam keadaan khafḍ.",
    "Yawmi: in khafḍ, and annexed in its turn.":
        "Yawmi: dalam keadaan khafḍ, dan disandarkan pada gilirannya.",
    "Al-dīni: the last term, in khafḍ.":
        "Al-dīni: unsur terakhir, dalam keadaan khafḍ.",
    "The first term keeps its own state":
        "Unsur pertama mempertahankan keadaannya sendiri",
    "Only the second term is put in khafḍ by the iḍāfa. The first is in whatever state its place in the sentence gives it: rafʿ as a mubtadaʾ, naṣb after a verb, khafḍ after a particle.":
        "Hanya unsur kedua yang menjadi khafḍ karena iḍāfa. Unsur pertama berada dalam keadaan yang diberikan oleh kedudukannya dalam kalimat: rafʿ sebagai mubtadaʾ, naṣb setelah fiil, khafḍ setelah huruf.",
    "Laylatu l-qadri khayrun, “the Night of Decree is better”: laylatu, the mubtadaʾ, in rafʿ.":
        "Laylatu l-qadri khayrun, “Lailatulqadar lebih baik”: laylatu, mubtadaʾ, dalam keadaan rafʿ.",
    "Man yaʿmal mithqāla dharratin, “whoever does an atom's weight”: mithqāla, in naṣb after the verb.":
        "Man yaʿmal mithqāla dharratin, “siapa pun yang melakukan seberat zarah”: mithqāla, dalam keadaan naṣb setelah fiil.",
    "Bi-aṣḥābi l-fīli: aṣḥābi, in khafḍ after bi-.":
        "Bi-aṣḥābi l-fīli: aṣḥābi, dalam keadaan khafḍ setelah bi-.",
    "Of meaning, and of form":
        "Dari segi makna dan bentuk",
    "Ḥammālata l-ḥaṭabi, “carrier of the firewood”: the second term in khafḍ all the same.":
        "Ḥammālata l-ḥaṭabi, “pembawa kayu bakar”: unsur kedua tetap dalam keadaan khafḍ.",
    "the annexed":
        "yang disandarkan",
    "The first term of an iḍāfa: ghulāmu in ghulāmu zaydin. It drops its tanwīn, its nūn and al-, and takes the state of its place in the sentence.":
        "Unsur pertama dalam iḍāfa: ghulāmu dalam ghulāmu zaydin. Unsur ini menghilangkan tanwīn, nūn, dan al-, serta mengambil keadaan sesuai kedudukannya dalam kalimat.",
    "what it is annexed to":
        "sesuatu yang disandarkan kepadanya",
    "The second term of an iḍāfa, always in khafḍ: zaydin in ghulāmu zaydin.":
        "Unsur kedua dalam iḍāfa, selalu dalam keadaan khafḍ: zaydin dalam ghulāmu zaydin.",
    "Joined pronouns in khafḍ":
        "Kata ganti yang bersambung dalam keadaan khafḍ",
    "Find a pronoun joined to a noun or a particle, say whose it is, and say why it is in khafḍ.":
        "Temukan kata ganti yang bersambung dengan isim atau huruf, sebutkan milik siapa kata ganti itu, dan jelaskan mengapa kedudukannya khafḍ.",
    "Who does each highlighted joined pronoun point to: the speaker, the one spoken to, or someone absent?":
        "Kepada siapa setiap kata ganti bersambung yang disorot merujuk: orang yang berbicara, orang yang diajak bicara, atau orang yang tidak hadir?",
    "Three joined pronouns, three states":
        "Tiga kata ganti yang bersambung, tiga keadaan",
    "Anʿamta, “You blessed”: the -ta is the doer.":
        "Anʿamta, “Engkau beri nikmat”: -ta adalah pelaku.",
    "Fa-ummuhu, “his mother”: -hu, what ummu is annexed to.":
        "Fa-ummuhu, “ibunya”: -hu, yang menjadi tempat ummu disandarkan.",
    "After a noun":
        "Setelah isim",
    "A pronoun joined to a noun is what the noun is annexed to. In dīnukum, “your religion”, dīnu is the [[mudaf]] and -kum the [[mudaf_ilayh]], in khafḍ, so dīnu has no tanwīn, as lesson 12 said. It is definite too: a noun annexed to a pronoun, Ibn Hishām says, is definite as a proper name is.":
        "Kata ganti yang bersambung dengan isim adalah tempat isim itu disandarkan. Dalam dīnukum, “agama kalian”, dīnu adalah [[mudaf]] dan -kum adalah [[mudaf_ilayh]], dalam keadaan khafḍ, sehingga dīnu tidak memakai tanwīn, seperti disebutkan dalam pelajaran 12. Isim itu juga makrifat: menurut Ibn Hishām, isim yang disandarkan kepada kata ganti adalah makrifat sebagaimana nama diri.",
    "Dīnukum: -kum, in khafḍ.":
        "Dīnukum: -kum, dalam keadaan khafḍ.",
    "Īlāfihim, “their custom”: -him, in khafḍ.":
        "Īlāfihim, “kebiasaan mereka”: -him, dalam khafḍ.",
    "After a particle":
        "Setelah huruf",
    "The particles of khafḍ take a pronoun as they take a noun: lakum, “to you”, ʿalayhim, “upon them”, minhu, fīhā. The pronoun is mabnī, so nothing on it changes: it stands where a noun in khafḍ would stand.":
        "Huruf khafḍ menerima kata ganti sebagaimana menerima isim: lakum, “kepada kalian”, ʿalayhim, “di atas mereka”, minhu, fīhā. Kata ganti itu mabnī, jadi tidak ada yang berubah padanya: kata ganti menempati posisi isim dalam keadaan khafḍ.",
    "Lakum: -kum after la-.":
        "Lakum: -kum setelah la-.",
    "ʿAlayhim, “upon them”: -him after ʿalā.":
        "ʿAlayhim, “atas mereka”: -him setelah ʿalā.",
    "Rabbihim, “their Lord”: -him after the i of rabbi.":
        "Rabbihim, “Tuhan mereka”: -him setelah i pada rabbi.",
    "Jīdihā, “her neck”: -hā.":
        "Jīdihā, “lehernya”: -hā.",
    "Ilaynā, “to Us”: -nā.":
        "Ilaynā, “kepada Kami”: -nā.",
    "The same pronoun after a verb":
        "Kata ganti yang sama setelah fiil",
    "The same -nā, -ka and -hu come after verbs too, and there they are not in khafḍ: in ihdinā, “guide us”, -nā is the one guided, like the kāf of akramaka. The practice below asks only the pronouns in khafḍ, after a noun or a particle.":
        "-nā, -ka, dan -hu yang sama juga datang setelah fiil, dan dalam posisi itu bukan dalam khafḍ: dalam ihdinā, “tunjukilah kami”, -nā adalah pihak yang diberi petunjuk, seperti kāf pada akramaka. Latihan di bawah ini hanya menanyakan kata ganti dalam khafḍ, setelah isim atau huruf.",
    "Ihdinā: -nā after a verb.":
        "Ihdinā: -nā setelah fiil.",
    "Calling: the vocative":
        "Panggilan: munādā",
    "Find the noun called with yā, say which of the five kinds it is, and say whether it is built on ḍamma or in naṣb.":
        "Temukan isim yang dipanggil dengan yā, sebutkan termasuk jenis yang mana dari lima jenis, dan sebutkan apakah mabnī dengan ḍamma atau dalam keadaan naṣb.",
    "Is each highlighted noun, called with yā, built on ḍamma or in naṣb?":
        "Apakah setiap isim yang dipanggil dengan yā dan disorot itu mabnī atas ḍamma atau dalam keadaan naṣb?",
    "The one called":
        "Yang dipanggil",
    "The [[munada]] is the noun called with yā, “O”. Ibn Hishām counts it among the objects, the nouns in naṣb, and it is in naṣb in three of its five kinds. In the other two it is built on ḍamma.":
        "[[munada]] adalah isim yang dipanggil dengan yā, “Wahai”. Ibn Hishām memasukkannya ke dalam golongan mafʿūl, yaitu isim-isim dalam keadaan naṣb, dan munādā dalam keadaan naṣb pada tiga dari lima jenisnya. Pada dua jenis lainnya, ia mabnī atas ḍamma.",
    "Yā qawmi, “O my people”: called with yā.":
        "Yā qawmi, “Wahai kaumku”: dipanggil dengan yā.",
    "Five kinds":
        "Lima jenis",
    "Nūdiya yā mūsā, “he was called: O Mūsā”: a proper name on its own.":
        "Nūdiya yā mūsā, “dia dipanggil: Wahai Mūsā”: sebuah nama diri yang berdiri sendiri.",
    "Built on ḍamma":
        "Mabnī atas ḍamma",
    "The first two are built on ḍamma, with no tanwīn: yā zaydu, yā rajulu. Built, not declined: like the mabnī words of lesson 2, the ending stays. Ibn Hishām puts it more widely: such a noun is built on whatever shows its rafʿ, so a dual is yā zaydāni and a plural yā zaydūna.":
        "Dua yang pertama mabnī atas ḍamma, tanpa tanwīn: yā zaydu, yā rajulu. Mabnī, bukan muʿrab: seperti kata-kata mabnī pada pelajaran 2, akhirnya tetap. Ibn Hishām menyatakannya lebih luas: isim seperti itu mabnī atas tanda rafʿ-nya, sehingga mutsanna menjadi yā zaydāni dan jamak menjadi yā zaydūna.",
    "Yā ayyuhā l-nāsu, “O people”, is the commonest call in the Qurʾān, but neither book treats ayyuhā on these pages, so the practice leaves it out.":
        "Yā ayyuhā l-nāsu, “Wahai manusia”, adalah seruan yang paling umum dalam Al-Qurʾān, tetapi kedua buku tidak membahas ayyuhā pada halaman-halaman ini, sehingga latihan ini tidak menyertakannya.",
    "Yā ādamu: a proper name, ḍamma, no tanwīn.":
        "Yā ādamu: nama diri, ḍamma, tanpa tanwīn.",
    "Yā nāru kūnī bardan, “O fire, be cool”: one fire, the one in front of the speaker, so ḍamma.":
        "Yā nāru kūnī bardan, “Wahai api, jadilah dingin”: satu api, yaitu api yang berada di depan pembicara, maka ḍamma.",
    "The other three: naṣb":
        "Tiga yang lainnya: naṣb",
    "The rest are in naṣb: an annexed noun, yā ahla l-kitābi, “O People of the Book”; a noun like an annexed one, yā ṭāliʿan jabalan; and an indefinite meant for no one, as when a blind man calls out yā rajulan khudh bi-yadī, “someone, take my hand!”":
        "Selebihnya termasuk naṣb: isim yang diidhafahkan, yā ahla l-kitābi, “Wahai Ahli Kitab”; isim yang seperti isim mudhaf, yā ṭāliʿan jabalan; dan nakirah yang ditujukan kepada siapa saja, seperti ketika seorang tunanetra berseru yā rajulan khudh bi-yadī, “Wahai seseorang, tuntunlah tanganku!”",
    "Yā banī isrāʾīla, “O Children of Israel”: annexed, so naṣb.":
        "Yā banī isrāʾīla, “Wahai Bani Israel”: disandarkan, sehingga naṣb.",
    "Yā ḥasratan ʿalā l-ʿibādi, “alas for the servants”: naṣb, with tanwīn.":
        "Yā ḥasratan ʿalā l-ʿibādi, “alangkah malangnya para hamba”: naṣb, dengan tanwīn.",
    "Yā qawmi, yā abati":
        "Yā qawmi, yā abati",
    "A noun annexed to “my” is in naṣb too, and in calling its -ī is often dropped, leaving a kasra: yā qawmi, “O my people”. Ibn Hishām lists the ways one may say yā ghulāmī, “O my boy”, and adds yā abati, “O my father”, said with fatḥa or with kasra.":
        "Isim yang disandarkan kepada “-ku” juga dalam keadaan naṣb, dan akhiran -ī-nya sering dihilangkan ketika dipanggil, sehingga tersisa kasra: yā qawmi, “Wahai kaumku”. Ibn Hishām menyebutkan cara-cara untuk mengucapkan yā ghulāmī, “Wahai anakku”, dan menambahkan yā abati, “Wahai ayahku”, yang diucapkan dengan fatḥa atau kasra.",
    "Yā qawmi: annexed to an -ī the text does not write, so naṣb, though it ends in kasra.":
        "Yā qawmi: disandarkan pada -ī yang tidak ditulis dalam teks, sehingga berstatus naṣb, meskipun berakhir dengan kasra.",
    "the one called":
        "yang dipanggil",
    "The noun called with yā, “O”: built on ḍamma when it is a proper name or one particular thing, in naṣb otherwise.":
        "Isim yang dipanggil dengan yā, “Wahai”: mabnī atas ḍamma jika berupa nama diri atau sesuatu yang tertentu, dan dalam keadaan naṣb selain itu.",
    "A particle and its noun":
        "Huruf dan isimnya",
    "Find a noun in khafḍ and say which of the three things put it there: a particle, iḍāfa, or the word it follows.":
        "Temukan isim dalam keadaan khafḍ dan sebutkan mana dari tiga hal yang menyebabkannya: huruf, iḍāfa, atau kata yang diikutinya.",
    "Each highlighted noun is in khafḍ. What put it there: a particle, iḍāfa, or the word it follows?":
        "Setiap isim yang disorot berada dalam keadaan khafḍ. Apa yang menyebabkannya demikian: huruf, iḍāfa, atau kata yang diikutinya?",
    "Three ways into khafḍ":
        "Tiga sebab khafḍ",
    "Bismi: in khafḍ after bi-.":
        "Bismi: dalam keadaan khafḍ setelah bi-.",
    "Llāhi: in khafḍ, ismi annexed to it.":
        "Llāhi: dalam keadaan khafḍ, ismi disandarkan kepadanya.",
    "Al-raḥmāni: in khafḍ, an adjective following llāhi.":
        "Al-raḥmāni: dalam keadaan khafḍ, naʿt yang mengikuti llāhi.",
    "The particles":
        "Huruf",
    "Fī laylati l-qadri, “in the Night of Decree”: laylati after fī, and al-qadri annexed to.":
        "Fī laylati l-qadri, “pada Malam Ketetapan”: laylati setelah fī, dan al-qadri, tempat laylati disandarkan.",
    "Laylati: in khafḍ after fī.":
        "Laylati: dalam keadaan khafḍ setelah fī.",
    "Ilā l-ibili, “at the camels”: after ilā.":
        "Ilā l-ibili, “kepada unta-unta”: setelah ilā.",
    "Shared particles, and particles for nouns only":
        "Huruf musytarak, dan huruf khusus untuk isim",
    "ʿAlayhim, “upon them”: ʿalā is shared, so it takes a pronoun.":
        "ʿAlayhim, “atas mereka”: ʿalā musytarak, jadi ia menerima kata ganti.",
    "Wa-l-ʿaṣri, “By the time”: the wāw of oath, with a noun.":
        "Wa-l-ʿaṣri, “Demi masa”: wāw sumpah, yang diikuti isim.",
    "The phrase at work":
        "Fungsi frasa ini",
    "A particle and its noun together make a phrase that does a noun's work in the sentence. Lesson 10 showed one as a khabar: in lakum dīnukum, “to you your religion”, lakum is the khabar, put first.":
        "Huruf dan isim-nya bersama-sama membentuk frasa yang berfungsi sebagai isim dalam kalimat. Pelajaran 10 menunjukkan salah satunya sebagai khabar: dalam lakum dīnukum, “bagimu agamamu”, lakum adalah khabar yang didahulukan.",
    "Lakum: la- with its pronoun, the khabar.":
        "Lakum: la- beserta kata gantinya, khabar.",
    "Li-llāhi, in al-ḥamdu li-llāhi: the khabar of al-ḥamdu.":
        "Li-llāhi, dalam al-ḥamdu li-llāhi: khabar dari al-ḥamdu.",
    "Pointing words: this and that":
        "Kata tunjuk: ini dan itu",
    "Find a demonstrative, say what it points at, and say whether it is for something near or far.":
        "Temukan isim isyarah, sebutkan apa yang ditunjuknya, dan katakan apakah itu untuk sesuatu yang dekat atau jauh.",
    "Does each highlighted word point at something near or something far?":
        "Apakah setiap kata yang disorot menunjuk pada sesuatu yang dekat atau jauh?",
    "A word that points":
        "Kata yang menunjukkan",
    "Among the definite, lesson 6 met the [[mubham]], the word that points: hādhā, hādhihi, hāʾulāʾi, “this, these”. It is definite because it points at one thing in front of the speaker, and like the pronoun it is mabnī.":
        "Di antara isim makrifat, pelajaran 6 membahas [[mubham]], kata yang menunjuk: hādhā, hādhihi, hāʾulāʾi, “ini, mereka ini”. Isim ini makrifat karena menunjuk pada sesuatu yang berada di hadapan pembicara, dan seperti kata ganti, isim ini mabnī.",
    "Rabba hādhā l-bayti, “the Lord of this House”: hādhā, mabnī.":
        "Rabba hādhā l-bayti, “Tuhan rumah ini”: hādhā, mabnī.",
    "Hādhihi l-shajarata, “this tree”: hādhihi, for one feminine.":
        "Hādhihi l-shajarata, “pohon ini”: hādhihi, untuk satu muannats.",
    "Ibnatayya hātayni, “these two daughters of mine”: hātayni, for two, with the yāʾ.":
        "Ibnatayya hātayni, “kedua putriku ini”: hātayni, untuk dua, dengan yāʾ.",
    "Near and far":
        "Dekat dan jauh",
    "For something far, a kāf is added: dhāka, or with a lām before the kāf, dhālika. The feminine is tilka, the plural ulāʾika. Ibn Hishām adds that the lām never comes in the dual. So a [[mubham]] with a kāf points far, and one without points near.":
        "Untuk sesuatu yang jauh, ditambahkan kāf: dhāka, atau dengan lām sebelum kāf, dhālika. Bentuk muannatsnya adalah tilka, bentuk jamaknya ulāʾika. Ibn Hishām menambahkan bahwa lām tidak pernah digunakan pada mutsanna. Jadi, [[mubham]] dengan kāf menunjukkan sesuatu yang jauh, sedangkan tanpa kāf menunjukkan sesuatu yang dekat.",
    "Dhālika: the lām and the kāf, so far.":
        "Dhālika: ada lām dan kāf, maka jauh.",
    "Ulāʾika, “those”: far, for many.":
        "Ulāʾika, “mereka itu”: jauh, untuk jumlah banyak.",
    "Wa-mā tilka bi-yamīnika, “what is that in your right hand”: tilka, far and feminine.":
        "Wa-mā tilka bi-yamīnika, “apakah itu yang di tangan kananmu”: tilka, jauh dan muannats.",
    "The hā of attention":
        "Hā untuk menarik perhatian",
    "The hā- in front of hādhā, hādhihi and hāʾulāʾi is hā al-tanbīh, “the hā that calls attention”. Where it stands, Ibn Hishām says, the lām of the far form does not: one says hādhā and dhālika, but not hā-dhālika.":
        "Hā di depan hādhā, hādhihi, dan hāʾulāʾi adalah hā al-tanbīh, “hā yang menarik perhatian”. Menurut Ibn Hishām, jika hā itu digunakan, lām pada bentuk jauh tidak digunakan: yang diucapkan adalah hādhā dan dhālika, bukan hā-dhālika.",
    "Inna hādhā la-fī l-ṣuḥufi l-ūlā, “this is in the former scriptures”: hādhā, near.":
        "Inna hādhā la-fī l-ṣuḥufi l-ūlā, “ini terdapat dalam kitab-kitab terdahulu”: hādhā, dekat.",
    "Wa-hādhā l-baladi l-amīni, “and this safe land”.":
        "Wa-hādhā l-baladi l-amīni, “dan negeri yang aman ini”.",
    "Asking: question words":
        "Bertanya: kata tanya",
    "Find the word that asks, and say whether it is a particle, like hal, or a noun, like man and kam.":
        "Temukan kata yang digunakan untuk bertanya, lalu tentukan apakah kata itu huruf, seperti hal, atau isim, seperti man dan kam.",
    "Is each highlighted word of asking a noun or a particle?":
        "Apakah setiap kata tanya yang disorot merupakan isim atau huruf?",
    "Asking with a particle":
        "Bertanya dengan huruf",
    "A question can open with a particle. Hal, “is it that…?”, is Ibn Hishām's own example of one: it takes none of the signs of the noun or of the verb. The a- of asking, joined to the front of a word, is a particle too.":
        "Sebuah pertanyaan dapat diawali dengan huruf. Hal, “apakah…?”, adalah contoh huruf yang diberikan sendiri oleh Ibn Hishām: hal tidak menerima satu pun tanda isim maupun fiil. A- untuk bertanya, yang dilekatkan di depan kata, juga merupakan huruf.",
    "Hal atāka ḥadīthu l-ghāshiyati, “has the story of the Overwhelming come to you?”: hal, a particle.":
        "Hal atāka ḥadīthu l-ghāshiyati, “apakah kisah tentang Al-Ghasyiyah telah sampai kepadamu?”: hal, huruf.",
    "A-lam nashraḥ laka ṣadraka, “did We not open your breast for you?”: the a-, a particle.":
        "A-lam nashraḥ laka ṣadraka, “bukankah Kami telah melapangkan dadamu?”: a-, sebuah huruf.",
    "Man and kam: nouns that keep their sukūn":
        "Man dan kam: isim yang tetap dengan sukūn",
    "Other words of asking are nouns. Ibn Hishām names man, “who?”, and kam, “how many?”, among the mabnī nouns: they keep their sukūn, which he calls the root of all building. A noun, so it can do a noun's work in its sentence.":
        "Kata-kata tanya lainnya adalah isim. Ibn Hishām memasukkan man, “siapa?”, dan kam, “berapa?”, ke dalam isim mabnī: keduanya mempertahankan sukūn, yang ia sebut dasar segala binaan. Karena isim, ia dapat menjalankan fungsi isim dalam kalimatnya.",
    "Kam labithtum fī l-arḍi ʿadada sinīna, “how many years did you remain on the earth?”: kam, a noun.":
        "Kam labithtum fī l-arḍi ʿadada sinīna, “berapa tahun kalian tinggal di bumi?”: kam, isim.",
    "Mā, and mādhā":
        "Mā dan mādhā",
    "Mā l-qāriʿatu, “what is the Striking?”: mā, a noun.":
        "Mā l-qāriʿatu, “apakah yang Menghentak?”: mā, sebuah isim.",
    "Mādhā arāda llāhu, “what did God mean?”: mā with dhā after it.":
        "Mādhā arāda llāhu, “apa yang Allah maksudkan?”: mā yang diikuti dhā.",
    "What kam counts":
        "Apa yang dihitung oleh kam",
    "The noun that says what kam is counting comes after it in naṣb: kam ʿabdan malakta, “how many slaves did you own?”. When a particle of khafḍ comes before kam, Ibn Hishām allows that noun khafḍ as well as naṣb.":
        "Isim yang menjelaskan apa yang dihitung oleh kam terletak setelahnya dalam keadaan naṣb: kam ʿabdan malakta, “berapa banyak budak yang kamu miliki?”. Ketika huruf khafḍ mendahului kam, Ibn Hishām membolehkan isim tersebut dalam keadaan khafḍ maupun naṣb.",
    "ʿAdada sinīna: what kam counts, in naṣb.":
        "ʿAdada sinīna: yang dihitung oleh kam, dalam keadaan naṣb.",
    "Ayy takes endings":
        "Ayy menerima akhiran",
    "Ayy, “which?”, shows it is a noun in the plainest way lesson 1 taught: it takes khafḍ after a particle, and rafʿ or naṣb elsewhere, as its place requires.":
        "Ayy, “yang mana?”, menunjukkan bahwa kata tersebut adalah isim dengan cara paling sederhana seperti yang diajarkan pada pelajaran 1: kata itu menerima khafḍ setelah huruf, dan rafʿ atau naṣb di tempat lain, sesuai dengan posisinya.",
    "Min ayyi shayʾin khalaqahu, “from what thing did He create him?”: ayyi, a noun.":
        "Min ayyi shayʾin khalaqahu, “dari benda apa Dia menciptakannya?”: ayyi adalah isim.",
    "Ayyi: after the particle min, so in khafḍ.":
        "Ayyi: setelah huruf min, sehingga dalam keadaan khafḍ.",
    "Relative nouns: alladhī, man and mā":
        "Isim maushul: alladhī, man, dan mā",
    "Find a relative noun and its ṣila, and say whether it has a form of its own for one gender and number, or is shared by all.":
        "Temukan isim maushul dan ṣila-nya, lalu jelaskan apakah ia memiliki bentuk tersendiri untuk satu gender dan jumlah, atau musytarak untuk semuanya.",
    "Does each highlighted relative noun have a form of its own, or is it shared by every gender and number?":
        "Apakah setiap isim maushul yang disorot memiliki bentuk tersendiri, ataukah bentuknya sama untuk semua gender dan jumlah?",
    "A form for each":
        "Satu bentuk untuk masing-masing",
    "Ṣirāṭa lladhīna, “the path of those who”: alladhīna, for men.":
        "Ṣirāṭa lladhīna, “jalan orang-orang yang”: alladhīna, untuk laki-laki.",
    "Allatī lam yukhlaq mithluhā, “the like of which was never created”: allatī, for one feminine.":
        "Allatī lam yukhlaq mithluhā, “yang sepertinya tidak pernah diciptakan”: allatī, untuk satu muannats.",
    "Man and mā, shared by all":
        "Man dan mā, musytarak untuk semuanya",
    "Wa-mina l-nāsi man yaqūlu, “and among the people is one who says”: man.":
        "Wa-mina l-nāsi man yaqūlu, “dan di antara manusia ada yang berkata”: man.",
    "Lā aʿbudu mā taʿbudūna, “I do not worship what you worship”: mā.":
        "Lā aʿbudu mā taʿbudūna, “Aku tidak menyembah apa yang kalian sembah”: mā.",
    "The ṣila and its pronoun":
        "Ṣila dan kata gantinya",
    "A relative noun is not complete alone. A [[sila]] follows it: a sentence that tells something and holds a pronoun matching the relative, called the [[aid]], “the one that returns”. In alladhīna anʿamta ʿalayhim, “those whom You blessed”, anʿamta ʿalayhim is the ṣila, and the -him returns to alladhīna.":
        "Isim maushul tidak sempurna jika berdiri sendiri. Setelahnya ada [[sila]]: kalimat yang menyampaikan informasi dan mengandung kata ganti yang sesuai dengan isim maushul, disebut [[aid]], “yang kembali”. Dalam alladhīna anʿamta ʿalayhim, “orang-orang yang Engkau beri nikmat”, anʿamta ʿalayhim adalah ṣila, dan -him merujuk kembali kepada alladhīna.",
    "ʿAlayhim: -him, the ʿāʾid.":
        "ʿAlayhim: -him, ʿāʾid.",
    "When the pronoun is dropped":
        "Ketika kata ganti dihilangkan",
    "The ʿāʾid may be left unsaid, and Ibn Hishām's examples come from the Qurʾān. In fa-qḍi mā anta qāḍin, “so decree whatever you will decree”, the ṣila anta qāḍin has no pronoun for mā: it is understood.":
        "ʿĀʾid boleh tidak disebutkan, dan contoh-contoh Ibn Hishām berasal dari Qurʾān. Dalam fa-qḍi mā anta qāḍin, “maka tetapkanlah apa pun yang akan kamu tetapkan”, ṣila anta qāḍin tidak memiliki kata ganti untuk mā: kata ganti itu dipahami.",
    "Mā anta qāḍin: mā, its ʿāʾid unsaid.":
        "Mā anta qāḍin: mā, ʿāʾid-nya tidak disebutkan.",
    "A phrase as the ṣila":
        "Frasa sebagai ṣila",
    "The ṣila may also be an adverb, or a particle with its noun, as long as it is complete: man fī l-samāwāti, “whoever is in the heavens”.":
        "Ṣila juga bisa berupa adverbia, atau huruf beserta isimnya, asalkan lengkap: man fī l-samāwāti, “siapa pun yang berada di langit”.",
    "In kullu man fī l-samāwāti wa-l-arḍi, “there is none in the heavens and the earth”: man, its ṣila fī l-samāwāti.":
        "Pada kullu man fī l-samāwāti wa-l-arḍi, “tidak ada seorang pun di langit dan di bumi”: man, ṣila-nya adalah fī l-samāwāti.",
    "the relative clause":
        "klausa relatif",
    "The sentence or phrase after a relative noun that completes it: anʿamta ʿalayhim after alladhīna.":
        "Kalimat atau frasa setelah isim maushul yang melengkapinya: anʿamta ʿalayhim setelah alladhīna.",
    "the returning pronoun":
        "kata ganti yang kembali",
    "The pronoun in the ṣila that points back to the relative noun: the -him of ʿalayhim. It may be left unsaid.":
        "Kata ganti dalam ṣila yang merujuk kembali pada isim maushul: -him pada ʿalayhim. Kata ganti ini boleh tidak disebutkan.",
    "It comes after a particle of khafḍ.":
        "Isim ini datang setelah huruf khafḍ.",
    "Lam, before it, is a particle of jazm.":
        "Lam yang datang sebelumnya adalah huruf jazm.",
    "In {name}, but its sign cannot be heard: it is there by assumption.":
        "Dalam {name}, tetapi tandanya tidak dapat didengar: tanda itu ada secara perkiraan.",
    "In {name}: its sign is the wāw, a letter, not a vowel.":
        "Dalam {name}: tandanya adalah wāw, sebuah huruf, bukan harakat.",
    "In {name}: a dual, whose sign is the alif.":
        "Dalam {name}: mutsanna, dengan tandanya berupa alif.",
    "In {name}: its sign is the yāʾ, a letter, not a vowel.":
        "Dalam {name}: tandanya adalah yāʾ, sebuah huruf, bukan harakat.",
    "In {name}: its sign is the nūn after its subject pronoun.":
        "Dalam {name}: tandanya adalah nūn setelah kata ganti pelakunya.",
    "In {name}: its sign is a letter dropped from its end.":
        "Dalam {name}: tandanya adalah satu huruf yang dihilangkan dari akhir kata tersebut.",
    "In {name}: its sign is sukūn, no vowel at all.":
        "Dalam {name}: tandanya adalah sukūn, tanpa harakat sama sekali.",
    "Its ending is kasra, yet it is in naṣb: a sound feminine plural shows naṣb by kasra.":
        "Akhirannya kasrah, tetapi ia dalam keadaan naṣb: jamak muannats salim menunjukkan naṣb dengan kasrah.",
    "Its ending is fatḥa, yet it is in khafḍ: a noun that takes no tanwīn shows khafḍ by fatḥa.":
        "Akhir katanya berharakat fatḥah, tetapi dalam keadaan khafḍ: isim yang tidak menerima tanwīn menunjukkan khafḍ dengan fatḥah.",
    "Its ending is {sign}: {name}.":
        "Akhirannya adalah {sign}: {name}.",
    "Masculine: no sign of the feminine, and the masculine needs none.":
        "Mudzakkar: tidak ada tanda muannats, dan mudzakkar tidak memerlukannya.",
    "Feminine, with the tāʾ at its end.":
        "Muannats, dengan tāʾ di akhirnya.",
    "Feminine: a plural in -āt.":
        "Muannats: bentuk jamak berakhiran -āt.",
    "Feminine: a dual of a feminine word.":
        "Muannats: bentuk mutsanna dari kata yang muannats.",
    "Feminine, with no sign at all: a feminine learned with the word.":
        "Muannats, tanpa tanda sama sekali: muannats yang dihafal bersama katanya.",
    "Singular: one.":
        "Mufrad: satu.",
    "Dual: two. Its sign is the alif in rafʿ and the yāʾ in naṣb and khafḍ.":
        "Mutsanna: dua. Tandanya adalah alif pada rafʿ dan yāʾ pada naṣb dan khafḍ.",
    "Plural: a sound masculine plural, -ūna in rafʿ and -īna in naṣb and khafḍ.":
        "Jamak: mudzakkar salim, -ūna dalam rafʿ dan -īna dalam naṣb dan khafḍ.",
    "Plural: a sound feminine plural in -āt.":
        "Jamak: muannats salim dengan akhiran -āt.",
    "Plural: a broken plural, its inside changed rather than an ending added.":
        "Jamak: jamak taksir, bagian dalamnya berubah, bukan dengan menambahkan akhiran.",
    "Definite: a pronoun, the first of the five kinds of definite.":
        "Makrifat: kata ganti, jenis pertama dari lima jenis makrifat.",
    "Definite: a proper name.":
        "Makrifat: nama diri.",
    "Definite: a demonstrative.":
        "Makrifat: kata tunjuk.",
    "Definite: a relative noun, which Ibn Hishām counts among the definite.":
        "Makrifat: isim maushul, yang dihitung oleh Ibn Hishām sebagai bagian dari isim makrifat.",
    "Definite: it has al-.":
        "Makrifat: isim ini memiliki al-.",
    "Definite: it is annexed to a definite word, a pronoun joined to it or the word after it, and takes its definiteness.":
        "Makrifat: ia disandarkan kepada kata yang makrifat, yaitu kata ganti yang bersambung dengannya atau kata setelahnya, dan mengambil kemakrifatannya.",
    "Indefinite: it is annexed to an indefinite word, and stays indefinite.":
        "Nakirah: kata ini diidhafahkan kepada kata nakirah dan tetap nakirah.",
    "Indefinite: it has tanwīn, and no al-.":
        "Nakirah: memiliki tanwīn dan tidak memiliki al-.",
    "Indefinite: it has no al-, and its nūn shows it is not annexed.":
        "Nakirah: tidak memiliki al-, dan nūn-nya menunjukkan bahwa isim tersebut tidak diidhafahkan.",
    "An adjective takes the state of the noun it describes.":
        "Naʿt mengikuti keadaan isim yang diterangkannya.",
    "Joined by a particle of ʿaṭf, it takes the state of the word it is joined to.":
        "Dihubungkan oleh huruf ʿaṭf, kata itu mengikuti keadaan kata yang dihubungkannya.",
    "The second term of an iḍāfa is always in khafḍ.":
        "Unsur kedua dari sebuah iḍāfa selalu dalam keadaan khafḍ.",
    "The first term of an iḍāfa: its state comes from its place in the sentence.":
        "Unsur pertama dalam iḍāfa: keadaannya ditentukan oleh posisinya dalam kalimat.",
    "The speaker":
        "Pembicara",
    "The one spoken to":
        "Orang yang diajak bicara",
    "Someone absent":
        "Orang yang tidak hadir",
    "I":
        "saya",
    "we":
        "kami",
    "you, one man":
        "kamu, seorang laki-laki",
    "you, one woman":
        "kamu, seorang perempuan",
    "you two":
        "kalian berdua",
    "you, men":
        "kalian, laki-laki",
    "you, women":
        "kalian, perempuan",
    "he":
        "dia, laki-laki",
    "she":
        "dia, perempuan",
    "they two":
        "mereka berdua",
    "they, men":
        "mereka, laki-laki",
    "they, women":
        "mereka, perempuan",
    "my, me":
        "milikku, aku",
    "our, us":
        "milik kami, kami",
    "your, one man":
        "milikmu, seorang laki-laki",
    "your, one woman":
        "milikmu, seorang perempuan",
    "your, two":
        "milik kalian berdua",
    "your, men":
        "milik kalian, laki-laki",
    "your, women":
        "milik kalian, perempuan",
    "his, him":
        "miliknya, dia, laki-laki",
    "her":
        "miliknya, dia, perempuan",
    "their, two":
        "milik mereka berdua",
    "their, them, men":
        "milik mereka, mereka, laki-laki",
    "their, them, women":
        "milik mereka, mereka, perempuan",
    "In khafḍ: the noun before it is annexed to it.":
        "Dalam khafḍ: isim sebelumnya disandarkan kepadanya.",
    "In khafḍ: a particle of khafḍ governs it.":
        "Dalam khafḍ: ia diatur oleh huruf khafḍ.",
    "Built on ḍamma: a proper name, called on its own.":
        "Mabnī atas ḍamma: nama diri, dipanggil secara tersendiri.",
    "Built on ḍamma: one particular thing called, with no tanwīn.":
        "Mabnī atas ḍamma: satu hal tertentu yang dipanggil, tanpa tanwīn.",
    "Naṣb: it is annexed, to the word after it or to a pronoun.":
        "Naṣb: disandarkan pada kata setelahnya atau pada kata ganti.",
    "Naṣb, with tanwīn: not annexed, but not one particular thing either.":
        "Naṣb, dengan tanwīn: tidak diidhafahkan, tetapi juga bukan sesuatu yang tertentu.",
    "By a particle: a particle of khafḍ comes before it.":
        "Karena huruf: huruf khafḍ mendahuluinya.",
    "By iḍāfa: the noun before it is annexed to it.":
        "Karena iḍāfa: isim sebelumnya disandarkan kepadanya.",
    "Following: it takes the khafḍ of the word it follows, as an adjective or joined by wa-.":
        "Mengikuti: ia mengambil khafḍ kata yang diikutinya, sebagai naʿt atau disambung dengan wa-.",
    "Pointing at one, feminine.":
        "Menunjuk pada satu, muannats.",
    "Pointing at two.":
        "Menunjuk pada dua.",
    "Pointing at many.":
        "Menunjuk pada banyak.",
    "Pointing at one, masculine.":
        "Menunjuk pada satu, mudzakkar.",
    "Far: it has the kāf.":
        "Jauh: ia memiliki kāf.",
    "Near: no kāf.":
        "Dekat: tidak ada kāf.",
    "A particle: hal is Ibn Hishām’s own example of one, taking no sign of the noun or the verb.":
        "Huruf: hal adalah contoh huruf dari Ibn Hishām sendiri, yang tidak menerima tanda isim maupun fiil.",
    "A particle: the a- of asking, joined to the front of the word.":
        "Huruf: a- untuk bertanya, yang digabungkan di depan kata.",
    "A noun: man, “who?”, mabnī, keeping its sukūn.":
        "Isim: man, “siapa?”, mabnī, tetap dengan sukūn.",
    "A noun: kam, “how many?”, mabnī, keeping its sukūn.":
        "Isim: kam, “berapa?”, mabnī, tetap dengan sukūn.",
    "A noun: mā, “what?”, the partner of man in asking.":
        "Isim: mā, “apa?”, pasangan dari man dalam pertanyaan.",
    "A noun: mā, “what?”, with dhā after it.":
        "Isim: mā, “apa?”, yang diikuti dhā.",
    "A noun: ayy, “which?”: it takes the noun’s endings.":
        "Isim: ayy, “yang mana?”: kata ini menerima akhiran isim.",
    "Shared: the same word for one or many, masculine or feminine.":
        "Dipakai bersama: kata yang sama untuk satu atau banyak, mudzakkar atau muannats.",
    "Its own form: this one is for one feminine.":
        "Bentuknya sendiri: yang ini untuk satu isim muannats.",
    "Its own form: this one is for one masculine.":
        "Bentuknya sendiri: yang ini untuk satu mudzakkar.",
    "Its own form: this one is for women.":
        "Bentuknya sendiri: yang ini untuk perempuan.",
    "Its own form: this one is for men.":
        "Bentuknya sendiri: yang ini untuk laki-laki.",
    "Its own form: this one is for two.":
        "Bentuknya sendiri: yang ini untuk dua.",
    "Iḍāfa: a noun in khafḍ after a noun with neither al- nor tanwīn, “the … of …”.":
        "Iḍāfa: isim dalam keadaan khafḍ setelah isim tanpa al- maupun tanwīn, “... milik ...”.",
    "Naʿt: an adjective after its noun, in the same state.":
        "Naʿt: sifat setelah isimnya, dalam keadaan yang sama.",
    "ʿAṭf: joined to the word before by a particle, in the same state.":
        "ʿAṭf: dihubungkan dengan kata sebelumnya melalui huruf, dalam keadaan yang sama.",
    "The article al-: itself a particle. It marks the word it joins as a noun.":
        "Artikel al-: merupakan huruf. Artikel ini menandai kata yang disertainya sebagai isim.",
    "A particle of khafḍ: the noun after it is in khafḍ.":
        "Huruf khafḍ: isim setelahnya dalam keadaan khafḍ.",
    "Wa-, “and”: a particle. It joins words and takes no sign of its own.":
        "Wa-, “dan”: huruf. Wa- menghubungkan kata-kata dan tidak memiliki tanda sendiri.",
    "Lā, “not”: a particle of negation.":
        "Lā, “tidak”: huruf nafi.",
    "A particle: it takes neither the noun’s signs nor the verb’s.":
        "Huruf: tidak menerima tanda-tanda isim maupun fiil.",
    "A command. Ibn Ājurrūm’s four signs do not cover the command; it is a verb by its meaning.":
        "Sebuah perintah. Empat tanda Ibn Ājurrūm tidak mencakup perintah; perintah adalah fiil berdasarkan maknanya.",
    "A past verb: it would take qad, as in qad anʿama.":
        "Fiil lampau: dapat menerima qad, seperti dalam qad anʿama.",
    "A present verb: it would take sa- or qad.":
        "Fiil mudhari: fiil ini dapat diberi sa- atau qad.",
    "A pronoun, and pronouns are nouns.":
        "Kata ganti, dan kata ganti adalah isim.",
    "A relative noun, “those who”: a noun.":
        "Isim maushul, “orang-orang yang”: isim.",
    "A noun: it has taken the article al-.":
        "Isim: ia telah menerima artikel al-.",
    "A noun: it comes after a particle of khafḍ.":
        "Isim: ia datang setelah huruf khafḍ.",
    "A noun: its ending is khafḍ, the genitive -i.":
        "Isim: akhirnya adalah khafḍ, genitif -i.",
    "A noun: none of the four signs shows here, but it would take al-.":
        "Isim: tidak satu pun dari empat tanda terlihat di sini, tetapi isim ini bisa menerima al-.",
    "Kayfa, matā, ayna, ayyāna: nouns as well":
        "Kayfa, matā, ayna, ayyāna: isim juga",
    "Annā, “how?, from where?”, also asks; Mughnī names it only in another scholar's view, so the practice still leaves it out.":
        "Annā, “bagaimana?, dari mana?”, juga digunakan untuk bertanya; Mughnī menyebutnya hanya dalam pandangan ulama lain, jadi latihan ini tetap tidak memasukkannya.",
    "Kayfa takfurūna bi-llāhi, “how can you disbelieve in God?”: kayfa, a noun.":
        "Kayfa takfurūna bi-llāhi, “bagaimana kalian bisa tidak beriman kepada Allah?”: kayfa, isim.",
    "Matā naṣru llāhi, “when is God's help?”: matā, a noun.":
        "Matā naṣru llāhi, “kapan pertolongan Allah?”: matā, isim.",
    "Fa-ayna tadhhabūna, “so where are you going?”: ayna, a noun.":
        "Fa-ayna tadhhabūna, “maka ke mana kalian pergi?”: ayna, isim.",
    "Yasʾalūna ayyāna yawmu l-dīni, “they ask, when is the Day of Judgement?”: ayyāna, a noun.":
        "Yasʾalūna ayyāna yawmu l-dīni, “mereka bertanya, kapankah Hari Pembalasan?”: ayyāna, isim.",
    "The Vocative":
        "Nida (panggilan)",
    "A noun: kayfa, “how?”. Mughnī al-Labīb: a particle of khafḍ can come before it.":
        "Isim: kayfa, “bagaimana?”. Mughnī al-Labīb: huruf khafḍ dapat mendahuluinya.",
    "A noun: matā, “when?”. Mughnī al-Labīb calls it a noun of asking.":
        "Isim: matā, “kapan?”. Mughnī al-Labīb menyebutnya isim istifham.",
    "A noun: ayna, “where?”. Mughnī al-Labīb counts it among the nouns of asking.":
        "Isim: ayna, “di mana?”. Mughnī al-Labīb menggolongkannya sebagai salah satu isim istifham.",
    "A noun: ayyāna, “when?”. Mughnī al-Labīb counts it among the nouns of asking.":
        "Isim: ayyāna, “kapan?”. Mughnī al-Labīb menggolongkannya sebagai salah satu isim istifham.",
    "Roots and patterns":
        "Akar dan wazan",
    "Weigh a word against f-ʿ-l, and tell the three patterns of the bare three-letter past verb apart: faʿala, faʿila and faʿula.":
        "Timbanglah sebuah kata dengan f-ʿ-l, lalu bedakan tiga wazan fiil lampau tiga huruf tanpa tambahan: faʿala, faʿila, dan faʿula.",
    "Is each highlighted past verb on faʿala, faʿila or faʿula?":
        "Apakah setiap fiil lampau yang disorot berwazan faʿala, faʿila, atau faʿula?",
    "One word, many words":
        "Satu kata, banyak kata",
    "Al-ʿālamīna, “the worlds”: ʿ-l-m.":
        "Al-ʿālamīna, “alam-alam”: ʿ-l-m.",
    "ʿAllama bi-l-qalami, “He taught by the pen”: ʿ-l-m.":
        "ʿAllama bi-l-qalami, “Dia mengajar dengan pena”: ʿ-l-m.",
    "Mā lam yaʿlam, “what he did not know”: ʿ-l-m.":
        "Mā lam yaʿlam, “apa yang tidak dia ketahui”: ʿ-l-m.",
    "The scale: fāʾ, ʿayn, lām":
        "Timbangan: fāʾ, ʿayn, lām",
    "A word is weighed on a [[wazn|scale]] made of the letters of faʿala, “he did”. Its first root letter is set against the fāʾ, the second against the ʿayn, the third against the lām. Mālik is on the pattern fāʿil: m stands where f stands, l where ʿ stands, k where l stands. A four-letter root repeats the lām: daḥraja, “he rolled”, is faʿlala.":
        "Sebuah kata ditimbang pada [[wazn|timbangan]] yang tersusun dari huruf-huruf faʿala, “dia melakukan”. Huruf akar pertamanya dipadankan dengan fāʾ, yang kedua dengan ʿayn, dan yang ketiga dengan lām. Mālik mengikuti wazan fāʿil: m menempati posisi f, l posisi ʿ, dan k posisi l. Akar yang terdiri dari empat huruf mengulang lām: daḥraja, “dia menggelindingkan”, berwazan faʿlala.",
    "Māliki yawmi l-dīni, “Master of the Day of Judgement”: mālik, on fāʿil.":
        "Māliki yawmi l-dīni, “Penguasa Hari Pembalasan”: mālik, mengikuti wazan fāʿil.",
    "Kayfa faʿala rabbuka, “how your Lord dealt”: faʿala, the scale itself.":
        "Kayfa faʿala rabbuka, “bagaimana Tuhanmu bertindak”: faʿala, timbangan itu sendiri.",
    "Added letters weigh themselves":
        "Huruf tambahan ditimbang dengan dirinya sendiri",
    "Wa-rabbuka l-akramu, “and your Lord is the Most Generous”: akram, on afʿal.":
        "Wa-rabbuka l-akramu, “dan Tuhanmu adalah Yang Maha Pemurah”: akram, mengikuti wazan afʿal.",
    "Ghayri l-maghḍūbi ʿalayhim, “not of those who are angered against”: maghḍūb, on mafʿūl.":
        "Ghayri l-maghḍūbi ʿalayhim, “bukan termasuk orang-orang yang dimurkai”: maghḍūb, berwazan mafʿūl.",
    "Three patterns for the three-letter past":
        "Tiga wazan untuk fiil lampau tiga huruf",
    "A verb whose root has a weak or a doubled letter, like qāla, ramā or radda, does not show the vowel on its ʿayn. Those come in their own lessons, so the practice leaves them out, along with the passive.":
        "Fiil yang akarnya memiliki huruf lemah atau huruf rangkap, seperti qāla, ramā atau radda, tidak menampakkan harakat pada ʿayn-nya. Fiil-fiil tersebut dibahas dalam pelajaran tersendiri, jadi latihan ini tidak menyertakannya, begitu pula bentuk pasif.",
    "Faʿala, “he did”: fatḥa on the ʿayn.":
        "Faʿala, “dia melakukan”: fatḥa pada ʿayn.",
    "bare form":
        "mujarrad, bentuk tanpa tambahan",
    "A verb made of its root letters alone, with nothing added: faʿala, faʿila, faʿula. A verb with letters added is mazīd.":
        "Fiil yang hanya terdiri dari huruf-huruf akar katanya, tanpa tambahan apa pun: faʿala, faʿila, faʿula. Fiil yang memiliki huruf tambahan disebut mazīd.",
    "Faʿala: fatḥa on the middle root letter.":
        "Faʿala: fatḥa pada huruf akar tengah.",
    "Faʿila: kasra on the middle root letter.":
        "Faʿila: kasrah pada huruf akar tengah.",
    "Faʿula: ḍamma on the middle root letter.":
        "Faʿula: ḍamma pada huruf akar tengah.",
    "Al-ḥamdu, naʿbudu, ihdinā: which of these is a noun, and which a verb? Every later question of grammar, why an ending changes, how a sentence is built, starts from sorting each word into one of three kinds, and al-Fātiḥa, which you already know by heart, is enough to learn it on.":
        "Al-ḥamdu, naʿbudu, ihdinā: manakah yang isim, dan manakah yang fiil? Setiap pertanyaan nahwu berikutnya, mengapa akhiran berubah, bagaimana kalimat dibangun, berawal dari memilah setiap kata ke dalam salah satu dari tiga jenis, dan al-Fātiḥa, yang sudah Anda hafal, cukup untuk mempelajarinya.",
    "How to sort a word":
        "Cara memilah kata",
    "Split the written word first: a bi-, wa- or li- on the front, a pronoun like -nā or -him on the end. Each piece is a word of its own.":
        "Pisahkan kata tertulis terlebih dahulu: bi-, wa- atau li- di awal, kata ganti seperti -nā atau -him di akhir. Setiap bagian adalah kata tersendiri.",
    "Is it a noun? Look for al-, tanwīn, a khafḍ ending, or a particle of khafḍ or of oath just before it. A pronoun is a noun too.":
        "Apakah itu isim? Cari al-, tanwīn, akhiran khafḍ, atau huruf khafḍ atau huruf sumpah tepat sebelumnya. Kata ganti juga termasuk isim.",
    "Is it a verb? Ask whether it could take qad, sa- or sawfa, or end in a -t with no vowel. A command is a verb, though it takes none of them.":
        "Apakah itu fiil? Tanyakan apakah kata itu dapat menerima qad, sa- atau sawfa, atau berakhiran -t tanpa harakat. Kata perintah adalah fiil, meskipun tidak menerima satu pun dari tanda itu.",
    "Neither? Then it is a particle.":
        "Bukan keduanya? Kalau begitu, itu huruf.",
    "Speech leaves a complete sense; a single word on its own usually does not.":
        "Ucapan menyampaikan makna yang utuh; satu kata saja biasanya tidak.",
    "Every word is a noun, a verb or a particle, and there is no fourth kind.":
        "Setiap kata adalah isim, fiil, atau huruf, dan tidak ada jenis keempat.",
    "The noun and the verb each have signs; a particle is what has neither.":
        "Isim dan fiil masing-masing memiliki tanda; huruf adalah yang tidak memiliki keduanya.",
    "Count as the grammarians do: one written word can hold two or three words.":
        "Hitunglah seperti para ahli nahwu: satu kata tertulis dapat memuat dua atau tiga kata.",
    "In grammar, [[kalam]], speech, means words that leave the listener with a complete sense. Ibn Ājurrūm sets four conditions on it. It is an [[lafz|utterance]], made of sounds with letters. It is [[murakkab|composed]] of more than one word. It is [[mufid]]: it leaves a complete sense. And it is so [[wad|by convention]], the way the language was set.":
        "Dalam nahwu, [[kalam]], yaitu ucapan, berarti kata-kata yang memberi pendengar makna yang utuh. Ibn Ājurrūm menetapkan empat syarat baginya. Ia berupa [[lafz|lafaz]], yaitu bunyi yang terdiri dari huruf. Ia [[murakkab|tersusun]] dari lebih dari satu kata. Ia [[mufid]]: memberikan makna yang utuh. Dan ia demikian [[wad|menurut ketetapan]], yaitu cara bahasa itu ditetapkan.",
    "Speech is built from words, and a single word, a [[kalima]], is usually not yet speech: on its own it leaves no complete sense, unless the rest is understood. Ibn Hishām defines it simply as “a single utterance”.":
        "Ucapan tersusun dari kata-kata, dan satu kata, yaitu [[kalima]], biasanya belum menjadi ucapan: jika berdiri sendiri, ia tidak memberikan makna yang utuh, kecuali bagian lainnya dipahami. Ibn Hishām mendefinisikannya secara sederhana sebagai “satu lafaz”.",
    "Every word is one of three kinds: an [[ism]], a noun; a [[fil]], a verb; or a [[harf]], a particle “that comes for a meaning”. There is no fourth kind, so whatever word you meet in the Qurʾān or in al-Shāfiʿī's Risāla, you only ever have three answers to choose from. The next steps show how to tell them apart.":
        "Setiap kata termasuk salah satu dari tiga jenis: [[ism]], isim; [[fil]], fiil; atau [[harf]], huruf “yang datang untuk suatu makna”. Tidak ada jenis keempat, jadi kata apa pun yang Anda jumpai dalam Al-Qurʾān atau dalam Risāla al-Shāfiʿī, pilihan jawabannya selalu hanya tiga. Langkah-langkah berikutnya menunjukkan cara membedakan ketiganya.",
    "Al-ṣirāṭa, “the path”: a noun.":
        "Al-ṣirāṭa, “jalan”: isim.",
    "Nastaʿīnu, “we ask for help”: a verb.":
        "Nastaʿīnu, “kami memohon pertolongan”: fiil.",
    "Lā, “not”: a particle.":
        "Lā, “tidak”: huruf.",
    "A particle of khafḍ marks the word after it as a noun. Ibn Ājurrūm names nine: min, ilā, ʿan, ʿalā, fī, rubba, bi-, ka- and li-. Three of them, bi-, ka- and li-, are a single letter written onto the front of the next word, so look for them inside a written word, not only before it.":
        "Huruf khafḍ menandai kata sesudahnya sebagai isim. Ibn Ājurrūm menyebutkan sembilan: min, ilā, ʿan, ʿalā, fī, rubba, bi-, ka- dan li-. Tiga di antaranya, bi-, ka- dan li-, berupa satu huruf yang ditulis menyatu di depan kata berikutnya, jadi carilah ketiganya di dalam kata tertulis, bukan hanya sebelum kata tersebut.",
    "The particles of oath are wa-, bi- and ta-, as in wa-llāhi, “by God”; ta- comes only before Allāh, as in ta-llāhi. A word after any of them is a noun for that reason alone.":
        "Huruf sumpah adalah wa-, bi-, dan ta-, seperti pada wa-llāhi, “demi Allah”; ta- hanya digunakan sebelum Allāh, seperti pada ta-llāhi. Kata yang muncul setelah salah satu dari huruf tersebut adalah isim semata-mata karena alasan itu.",
    "Wa-l-ʿaṣri, “by the time”: after the wa- of oath, so ʿaṣr is a noun.":
        "Wa-l-ʿaṣri, “demi masa”: setelah wa- sumpah, jadi ʿaṣr adalah isim.",
    "A trap: the tāʾ of anʿamta is not the verb's sign. It carries a vowel and is the subject, “you”: a pronoun, and a word of its own. The sign is a tāʾ with no vowel, as in qālat, “she said”. Ibn Hishām even counts a tāʾ like anʿamta's, as in ḍarabtu, “I struck”, among the signs of the noun.":
        "Jebakan: tāʾ pada anʿamta bukan tanda fiil. Tāʾ itu berharakat dan merupakan subjek, “Engkau”: kata ganti, dan kata tersendiri. Tandanya adalah tāʾ tanpa harakat, seperti pada qālat, “dia (perempuan) berkata”. Ibn Hishām bahkan menghitung tāʾ seperti pada anʿamta, misalnya ḍarabtu, “aku memukul”, di antara tanda-tanda isim.",
    "If you speak Malay or Indonesian, you already know the root ʿ-l-m: ilmu, alim, ulama and maklumat all come from it. Arabic builds its words this way, a root poured into a pattern. Learn to see the two apart and a new word often arrives with its meaning half known; it is also how Arabic dictionaries, and the Roots part of this site, are ordered.":
        "Jika Anda berbahasa Indonesia atau Melayu, Anda sudah mengenal akar ʿ-l-m: ilmu, alim, ulama, dan maklumat semuanya berasal darinya. Bahasa Arab membangun kata-katanya dengan cara ini: akar yang dituangkan ke dalam wazan. Begitu Anda bisa membedakan keduanya, kata baru sering datang dengan maknanya sudah setengah diketahui; begitu pula kamus-kamus bahasa Arab, dan bagian Akar kata di situs ini, disusun.",
    "How to weigh a past verb":
        "Cara menimbang fiil lampau",
    "Take off what is not the verb: a fa- or wa- in front, and an ending for the doer behind, such as -at, -tu, -ū or -nā.":
        "Hilangkan bagian yang bukan fiil: fa- atau wa- di depannya, dan akhiran pelaku di belakangnya, seperti -at, -tu, -ū, atau -nā.",
    "Find the three root letters and set them against f, ʿ and l.":
        "Temukan tiga huruf akar dan padankan dengan f, ʿ, dan l.",
    "Read the vowel on the middle one, the letter at the ʿayn: fatḥa is faʿala, kasra is faʿila, ḍamma is faʿula.":
        "Baca harakat pada huruf tengah, yaitu huruf di posisi ʿayn: fatḥa berarti faʿala, kasra berarti faʿila, ḍamma berarti faʿula.",
    "If the middle letter is a long ā, or the last two are one doubled letter, the vowel cannot be seen: such verbs wait for their own lesson.":
        "Jika huruf tengahnya berupa ā panjang, atau dua huruf terakhirnya merupakan satu huruf bertasydid, harakatnya tidak dapat terlihat: fiil seperti ini menunggu pelajarannya sendiri.",
    "Many words grow from one root, usually of three letters, that stays through all of them.":
        "Banyak kata terbentuk dari satu akar, biasanya terdiri dari tiga huruf, yang tetap ada pada semuanya.",
    "A pattern weighs a word against f-ʿ-l; a letter that is not of the root stands in it as it is.":
        "Wazan menimbang kata dengan f-ʿ-l; huruf yang bukan bagian dari akar tetap berada di dalamnya apa adanya.",
    "The bare past verb is faʿala, faʿila or faʿula, and only the vowel on the middle root letter tells which.":
        "Fiil lampau mujarrad, tanpa tambahan, adalah faʿala, faʿila atau faʿula, dan hanya harakat pada huruf akar tengah yang menentukan yang mana.",
    "[[sarf]] is the study of how one word becomes many. Al-Jurjānī defines it at the opening of his book: you turn a single word so that different words, with different meanings, are born from it. What stays through all of them is the [[asl|root]], usually three letters. ʿ-l-m runs through al-ʿālamīna, “the worlds”, ʿallama, “He taught”, and yaʿlam, “he knows”: the vowels and added letters change, the three letters stay in order.":
        "[[sarf]] adalah ilmu tentang bagaimana satu kata menjadi banyak. Al-Jurjānī mendefinisikannya di awal bukunya: satu kata diubah sehingga lahir darinya kata-kata berbeda dengan makna yang berbeda pula. Yang tetap ada dalam semuanya adalah [[asl|akar]], biasanya terdiri dari tiga huruf. ʿ-l-m terdapat dalam al-ʿālamīna, “alam-alam”, ʿallama, “Dia mengajar”, dan yaʿlam, “dia mengetahui”: harakat dan huruf tambahan berubah, tiga huruf itu tetap dan berurutan.",
    "A letter that is not of the root goes into the pattern just as it is. Al-Jurjānī weighs ḍaraba as faʿala, and akhraja, “he brought out”, as afʿala: the root is kh-r-j, and the alif in front is added, so it stays an alif on the scale. In the same way al-akram, “the most generous”, is afʿal, its alif added; and maghḍūb, “angered”, is mafʿūl, its m and its ū added around gh-ḍ-b.":
        "Huruf yang bukan bagian dari akar masuk ke dalam wazan apa adanya. Al-Jurjānī menimbang ḍaraba sebagai faʿala, dan akhraja, “dia mengeluarkan”, sebagai afʿala: akarnya kh-r-j, dan alif di depannya adalah tambahan, maka ia tetap alif pada timbangan. Demikian pula al-akram, “yang paling murah hati”, adalah afʿal, dengan alif tambahan; dan maghḍūb, “yang dimurkai”, adalah mafʿūl, dengan m dan ū ditambahkan di sekitar gh-ḍ-b.",
    "The bare three-letter past verb, the [[mujarrad]], comes on one of three patterns, and a single vowel tells them apart: the vowel on the ʿayn, the middle root letter. Faʿala has fatḥa there, faʿila kasra, faʿula ḍamma. Our unvowelled copy of al-Jurjānī shows why the vowel is everything: his list reads فعل، وفعل، وفعل, three words that look the same. An ending for the doer (-at, -tu, -ū) comes after the pattern and does not change it.":
        "Fiil lampau tiga huruf tanpa tambahan, [[mujarrad]], datang dalam salah satu dari tiga wazan, dan satu harakat membedakannya: harakat pada ʿayn, huruf tengah akar kata. Faʿala berharakat fatḥa di sana, faʿila kasra, faʿula ḍamma. Salinan al-Jurjānī kami yang tanpa harakat menunjukkan mengapa harakat itu menentukan segalanya: daftarnya berbunyi فعل، وفعل، وفعل, tiga kata yang tampak sama. Akhiran pelaku (-at, -tu, -ū) datang setelah wazan dan tidak mengubahnya.",
    "Fa-idhā bariqa l-baṣaru, “when the sight is dazzled”: the root is b-r-q, and the r, at the ʿayn, has kasra, so bariqa is faʿila.":
        "Fa-idhā bariqa l-baṣaru, “ketika penglihatan silau”: akarnya b-r-q, dan huruf r, pada posisi ʿayn, berharakat kasra, maka bariqa berwazan faʿila.",
    "Kabura maqtan ʿinda llāhi, “it is greatly hateful to God”: the root is k-b-r, and the b, at the ʿayn, has ḍamma, so kabura is faʿula.":
        "Kabura maqtan ʿinda llāhi, “sangat dibenci oleh Allah”: akarnya k-b-r, dan huruf b, pada posisi ʿayn, berharakat ḍamma, maka kabura berwazan faʿula.",
    "Allāh is Allāhi in al-Fātiḥa and Allāhu in al-Ikhlāṣ. The word did not change; what came before it did. Reading Arabic means reading that last vowel as news about the word's place in the sentence, and this lesson names the four things it can say.":
        "Allāh menjadi Allāhi dalam al-Fātiḥa dan Allāhu dalam al-Ikhlāṣ. Kata itu tidak berubah; yang berubah adalah kata sebelumnya. Membaca bahasa Arab berarti membaca harakat terakhir itu sebagai keterangan tentang kedudukan kata tersebut dalam kalimat, dan pelajaran ini menyebutkan empat hal yang dapat dinyatakannya.",
    "How to name a word's state":
        "Cara menyebut keadaan sebuah kata",
    "Find the end of the word itself, before any pronoun joined to it.":
        "Temukan akhir kata itu sendiri, sebelum kata ganti yang bersambung dengannya.",
    "Is that ending fixed, as on a pronoun, a relative noun or a command? Then there is no state to name.":
        "Apakah akhiran itu tetap, seperti pada kata ganti, isim maushul, atau kata perintah? Kalau begitu, tidak ada keadaan yang perlu disebutkan.",
    "Read the last vowel: -u is rafʿ, -a is naṣb, -i is khafḍ, and no vowel on a present verb is jazm.":
        "Baca harakat terakhir: -u adalah rafʿ, -a adalah naṣb, -i adalah khafḍ, dan tanpa harakat pada fiil sekarang adalah jazm.",
    "Tanwīn doubles the vowel and reads the same: -un rafʿ, -an naṣb, -in khafḍ.":
        "Tanwīn menggandakan bunyi harakat dan dibaca dengan cara yang sama: -un rafʿ, -an naṣb, -in khafḍ.",
    "Iʿrāb is the change at the end of a word, caused by what governs it.":
        "Iʿrāb adalah perubahan pada akhir kata yang disebabkan oleh unsur yang mengaturnya.",
    "There are four states: rafʿ, naṣb, khafḍ and jazm. A noun never takes jazm, and a verb never takes khafḍ.":
        "Ada empat keadaan: rafʿ, naṣb, khafḍ, dan jazm. Isim tidak pernah mengalami jazm, dan fiil tidak pernah mengalami khafḍ.",
    "A mabnī word keeps one ending wherever it stands, so it shows no state.":
        "Kata mabnī mempertahankan satu akhiran di mana pun posisinya, sehingga tidak menunjukkan keadaan.",
    "[[irab]] is the change at the ends of words, caused by the different [[amil|governors]] that come onto them; Ibn Ājurrūm adds “audibly or by assumption”. So a word's last vowel is not part of its spelling, learned once: it answers to what governs the word. By assumption means the change is there even where it cannot be heard, as on a word ending in a long -ā.":
        "[[irab]] adalah perubahan di akhir kata, yang disebabkan oleh [[amil|ʿāmil]] berbeda yang masuk kepadanya; Ibn Ājurrūm menambahkan “secara lafaz atau secara taqdir”. Jadi harakat terakhir sebuah kata bukan bagian dari ejaannya yang dihafal sekali: ia mengikuti apa yang memengaruhi kata itu. Secara taqdir berarti perubahan itu ada walaupun tidak terdengar, seperti pada kata yang berakhir dengan -ā panjang.",
    "Not every word's ending can change. Ibn Hishām divides words in two: a [[murab]] word's ending changes with what governs it. A [[mabni]] word keeps one ending wherever it stands, like hāʾulāʾi, “these”, always with -i. Pronouns and relative nouns are mabnī, and among verbs only the present verb has iʿrāb.":
        "Tidak setiap akhir kata dapat berubah. Ibn Hishām membagi kata menjadi dua: akhir kata [[murab]] berubah sesuai apa yang memengaruhinya. Kata [[mabni]] tetap pada satu akhir di mana pun letaknya, seperti hāʾulāʾi, “ini”, selalu dengan -i. Kata ganti dan isim maushul adalah mabnī, dan di antara fiil hanya fiil sekarang yang memiliki iʿrāb.",
    "Al-ʿālamīna ends in -a, yet it is in khafḍ; al-ṣāliḥāti ends in -i, yet it is in naṣb. Read only the last vowel and you will be wrong about words like these. This lesson gives each state its full set of signs, letters as well as vowels.":
        "Al-ʿālamīna berakhiran -a, tetapi berada dalam khafḍ; al-ṣāliḥāti berakhiran -i, tetapi berada dalam naṣb. Jika hanya membaca harakat terakhir, Anda akan keliru memahami kata-kata seperti ini. Pelajaran ini memberikan rangkaian tanda yang lengkap untuk setiap keadaan, baik berupa huruf maupun harakat.",
    "How to read the sign":
        "Cara membaca tanda",
    "Name how the word is built: singular or broken plural, dual, sound masculine plural, sound feminine plural, one of the five nouns, or one of the five verbs.":
        "Sebutkan bentuk kata itu: mufrad atau jamak taksir, mutsanna, jamak mudzakkar salim, jamak muannats salim, salah satu isim yang lima, atau salah satu dari lima fiil.",
    "Singular and broken plural: ḍamma, fatḥa, kasra. A sound feminine plural is the same, except that its naṣb is kasra too.":
        "Mufrad dan jamak taksir: ḍamma, fatḥa, kasra. Jamak muannats salim sama, kecuali naṣb-nya juga kasra.",
    "Dual: alif in rafʿ, yāʾ in naṣb and khafḍ. Sound masculine plural: wāw in rafʿ, yāʾ in naṣb and khafḍ. The five nouns: wāw in rafʿ, alif in naṣb, yāʾ in khafḍ.":
        "Mutsanna: alif pada rafʿ, yāʾ pada naṣb dan khafḍ. Jamak mudzakkar salim: wāw pada rafʿ, yāʾ pada naṣb dan khafḍ. Isim yang lima: wāw pada rafʿ, alif pada naṣb, yāʾ pada khafḍ.",
    "The five verbs: the nūn shows rafʿ, and losing it shows naṣb or jazm.":
        "Lima fiil: huruf nūn menunjukkan rafʿ, dan hilangnya menunjukkan naṣb atau jazm.",
    "If the ending cannot carry its vowel, as with a final alif or an unwritten “my”, the state is there by assumption.":
        "Jika akhir kata tidak dapat memikul harakatnya, seperti alif di akhir atau “-ku” yang tidak tertulis, keadaannya tetap ada secara taqdir.",
    "A state is shown by a vowel or by a letter, depending on how the word is built.":
        "Suatu keadaan ditunjukkan oleh harakat atau huruf, bergantung pada susunan katanya.",
    "Wāw, alif and nūn can show rafʿ; yāʾ can show naṣb and khafḍ; kasra shows naṣb on a sound feminine plural.":
        "Wāw, alif, dan nūn dapat menunjukkan rafʿ; yāʾ dapat menunjukkan naṣb dan khafḍ; kasra menunjukkan naṣb pada jamak muannats salim.",
    "Where the ending cannot carry its vowel, the state is still there, by assumption.":
        "Ketika akhir kata tidak dapat memikul harakatnya, keadaannya tetap ada, secara taqdir.",
    "Lam yalid: lam puts the verb in jazm, and its last letter, the d, is sound, so the sign is sukūn.":
        "Lam yalid: lam menjadikan fiil itu jazm, dan huruf terakhirnya, d, adalah huruf sahih, sehingga tandanya sukūn.",
    "Tabbat yadā: why does the verb end in -t when no woman is in the sentence? Because yad, “hand”, is feminine, and a verb and an adjective follow the gender of their noun. Seeing gender is how you see which words in an āya belong together.":
        "Tabbat yadā: mengapa fiil berakhiran -t padahal tidak ada perempuan dalam kalimat itu? Karena yad, “tangan”, adalah muannats, dan fiil serta naʿt mengikuti gender isimnya. Dengan melihat gender, Anda melihat kata-kata mana dalam satu āya yang saling berkaitan.",
    "How to decide gender":
        "Cara menentukan gender",
    "Look at the end of the noun: a tāʾ, an added -āt, or the alif of the feminine usually marks a feminine.":
        "Perhatikan akhir isim: tāʾ, tambahan -āt, atau alif taʾnīth biasanya menandai muannats.",
    "No sign? Look around it: a verb with the -t before it, or a feminine adjective after it, shows a feminine.":
        "Tidak ada tanda? Perhatikan sekelilingnya: fiil sebelumnya yang berakhiran -t, atau naʿt muannats sesudahnya, menunjukkan muannats.",
    "Some feminines, like nār, carry no sign at all; they are learned with the word.":
        "Sebagian muannats, seperti nār, sama sekali tidak bertanda; yang demikian dipelajari bersama katanya.",
    "A name with a tāʾ may still be a man's, like Ṭalḥa: the sign marks the word, not the person.":
        "Nama yang berakhiran tāʾ tetap bisa merupakan nama laki-laki, seperti Ṭalḥa: tanda itu menandai kata, bukan orangnya.",
    "Every noun is masculine or feminine, and only the feminine usually carries a sign.":
        "Setiap isim bersifat mudzakkar atau muannats, dan biasanya hanya muannats yang memiliki tanda.",
    "Some feminines carry no sign, and some words with a sign name men.":
        "Sebagian muannats tidak bertanda, dan sebagian kata yang bertanda adalah nama laki-laki.",
    "A verb usually takes the -t for a feminine doer, and may leave it with a figurative one.":
        "Fiil biasanya menggunakan -t untuk pelaku muannats, dan boleh tidak menggunakannya untuk pelaku majazi.",
    "An adjective follows its noun's gender.":
        "Naʿt mengikuti gender isimnya.",
    "Every noun is [[mudhakkar|masculine]] or [[muannath|feminine]]. The masculine has no sign of its own. The feminine usually has one, most often a tāʾ added at the end: al-Jurjānī counts it among the added letters, in the plural, as in ḍāribāt, and in the singular.":
        "Setiap isim adalah [[mudhakkar|mudzakkar]] atau [[muannath|muannats]]. Mudzakkar tidak punya tanda sendiri. Muannats biasanya bertanda, paling sering tāʾ yang ditambahkan di akhir: al-Jurjānī menghitungnya di antara huruf tambahan, dalam jamak, seperti ḍāribāt, dan dalam mufrad.",
    "A sign belongs to the word, not to what it names. Among the names Ibn Hishām lists, Fāṭima and Ṭalḥa end in tāʾ; Zaynab has no sign; Salmā and Ṣaḥrāʾ end in the [[alif_tanith|alif of the feminine]], short or long. Ṭalḥa is a man's name, and Zaynab a woman's: so the sign marks the word, and some feminines carry none. Those are learned with the word.":
        "Tanda adalah milik kata, bukan milik apa yang dinamainya. Di antara nama yang disebutkan Ibn Hishām, Fāṭima dan Ṭalḥa berakhir dengan tāʾ; Zaynab tidak bertanda; Salmā dan Ṣaḥrāʾ berakhir dengan [[alif_tanith|alif taʾnīth]], pendek atau panjang. Ṭalḥa adalah nama laki-laki, dan Zaynab nama perempuan: jadi tanda itu menandai kata, dan ada muannats yang tidak bertanda. Yang demikian dipelajari bersama katanya.",
    "Ḥammālata has the tāʾ and is feminine. But al-Jurjānī gives Ḥamza and Ṭalḥa, men's names, among the words that take it: the tāʾ alone does not make a woman.":
        "Ḥammālata memiliki tāʾ dan bersifat muannats. Namun, al-Jurjānī menyebut Ḥamza dan Ṭalḥa, nama laki-laki, sebagai kata-kata yang menggunakannya: tāʾ saja tidak menjadikan seseorang perempuan.",
    "Yadā, “the two hands”: yad is feminine with no sign, and its dual keeps that gender.":
        "Yadā, “dua tangan”: yad adalah muannats tanpa tanda, dan bentuk mutsanna-nya tetap pada gender itu.",
    "Arabic has a form for exactly two, yadā, “two hands”, and three ways of making a plural. Each changes how the word shows its state, so knowing a noun's number is half of reading its ending.":
        "Bahasa Arab memiliki bentuk khusus untuk jumlah tepat dua, yadā, “dua tangan”, dan tiga cara membentuk jamak. Masing-masing mengubah cara kata menunjukkan keadaannya, sehingga mengetahui jumlah isim adalah separuh dari memahami akhirannya.",
    "How to tell the number":
        "Cara menentukan jumlah",
    "Ends in -āni or -ayni, or in -ā or -ay when annexed? A dual.":
        "Berakhiran -āni atau -ayni, atau -ā atau -ay ketika di-idhafah-kan? Mutsanna.",
    "Ends in -ūna or -īna, with the singular whole inside? A sound masculine plural.":
        "Berakhiran -ūna atau -īna, dengan bentuk tunggalnya secara utuh di dalamnya? Jamak mudzakkar salim.",
    "Has -āt added to its singular, as ṣāliḥa becomes ṣāliḥāt? A sound feminine plural.":
        "Apakah -āt ditambahkan pada bentuk tunggalnya, seperti ṣāliḥa menjadi ṣāliḥāt? Muannats salim.",
    "Means many but has no plural ending, its inside changed? A broken plural: set it beside its singular.":
        "Artinya banyak, tetapi tidak memiliki akhiran jamak; bentuk dalamnya berubah? Jamak taksir: sandingkan dengan bentuk tunggalnya.",
    "None of these? Singular.":
        "Tidak satu pun dari ini? Tunggal.",
    "A noun is singular, dual or plural, and the dual is its own form.":
        "Isim itu mufrad, mutsanna, atau jamak, dan mutsanna punya bentuk tersendiri.",
    "The dual and the sound masculine plural add endings whose letters show the state.":
        "Mutsanna dan jamak mudzakkar salim menambahkan akhiran yang hurufnya menunjukkan keadaan.",
    "The sound feminine plural adds -āt; the broken plural changes the inside and is learned with each word.":
        "Jamak muannats salim menambahkan -āt; jamak taksir mengubah bagian dalam kata dan dipelajari bersama setiap kata.",
    "A noun is [[mufrad|singular]], [[muthanna|dual]] or plural. Arabic counts two apart from many, so “two hands” is its own form. Number matters for reading because it decides how a noun shows its state: Ibn Ājurrūm sorts words into those that show it by vowels and those that show it by letters, and the dual and the sound masculine plural are among the second.":
        "Isim itu [[mufrad|mufrad]] (tunggal), [[muthanna|mutsanna]] (dua), atau jamak. Bahasa Arab menghitung dua terpisah dari banyak, sehingga “dua tangan” punya bentuknya sendiri. Bilangan penting untuk membaca karena ia menentukan cara isim menunjukkan keadaannya: Ibn Ājurrūm membagi kata menjadi yang menunjukkannya dengan harakat dan yang menunjukkannya dengan huruf, dan mutsanna serta jamak mudzakkar salim termasuk kelompok kedua.",
    "When a dual is annexed to the noun after it, its nūn goes: yadāni, “two hands”, becomes yadā abī lahab, “the two hands of Abū Lahab”. Ibn Hishām gives the rule: annexation never comes together with tanwīn, or with a nūn that follows the sign of iʿrāb.":
        "Ketika mutsanna disandarkan pada isim sesudahnya, nūn-nya gugur: yadāni, “dua tangan”, menjadi yadā abī lahab, “kedua tangan Abū Lahab”. Ibn Hishām memberi kaidahnya: idhafah tidak pernah berkumpul dengan tanwīn, atau dengan nūn yang datang sesudah tanda iʿrāb.",
    "Aqṭāri, “the regions”: its singular is quṭr, and the plural rebuilds it with an a- in front and an ā inside. In khafḍ by kasra.":
        "Aqṭāri, “penjuru-penjuru”: mufradnya quṭr, dan jamaknya membangunnya kembali dengan a- di depan dan ā di dalam. Dalam khafḍ dengan kasra.",
    "Namāriqu, “cushions”: its singular is numruqa. Nothing is added at the end; the inside is remade.":
        "Namāriqu, “bantal-bantal sandaran”: mufradnya numruqa. Tidak ada yang ditambahkan di akhir; bagian dalamnya dibentuk ulang.",
    "Ḥablun is “a rope”, any rope; al-ḥaṭabi is “the firewood”, one in particular. English shows this with “a” and “the”; Arabic shows it on the noun itself, and an adjective must match it, so you need it wherever a noun is described.":
        "Ḥablun berarti “sebuah tali”, tali apa saja; al-ḥaṭabi berarti “kayu bakar itu”, yang tertentu. Bahasa Indonesia tidak punya kata sandang seperti itu; bahasa Arab menunjukkannya pada isim itu sendiri, dan naʿt harus menyesuaikannya, jadi Anda memerlukannya setiap kali sebuah isim disifati.",
    "How to decide":
        "Cara menentukan",
    "Al- on the front? Definite.":
        "Al- di depan? Makrifat.",
    "A pronoun, a proper name, a pointing word like hādhā, or a relative like alladhī? Definite.":
        "Kata ganti, nama diri, kata tunjuk seperti hādhā, atau isim maushul seperti alladhī? Makrifat.",
    "Annexed to the word after it? It takes that word's definiteness.":
        "Disandarkan kepada kata setelahnya? Isim itu mengikuti ketakrifan kata tersebut.",
    "Otherwise, could it take al-? Then it is indefinite, and tanwīn is usually the clue.":
        "Jika tidak, bisakah ia memakai al-? Maka isim itu nakirah, dan tanwīn biasanya menjadi petunjuk.",
    "An indefinite noun fits any one of its kind; a definite noun points to one in particular.":
        "Isim nakirah cocok untuk mana saja dari jenisnya; isim makrifat menunjuk satu yang tertentu.",
    "The definite are the pronoun, the proper name, the pointing word, the noun with al-, the relative noun, and a noun annexed to any of them.":
        "Isim makrifat adalah kata ganti, nama diri, kata tunjuk, isim dengan al-, isim maushul, dan isim yang disandarkan kepada salah satunya.",
    "Tanwīn usually marks an indefinite noun, and al- never goes with it.":
        "Tanwīn biasanya menandai isim nakirah, dan al- tidak pernah digunakan bersamanya.",
    "Aḥadun, “one”: it could take al-, as al-aḥad, so by the test it is indefinite.":
        "Aḥadun, “satu”: kata ini dapat menerima al-, seperti pada al-aḥad, sehingga menurut kriteria tersebut kata ini nakirah.",
    "A sixth kind: the relative":
        "Jenis keenam: isim maushul",
    "The [[mawsul|relative noun]] is definite too: alladhī, allatī, “who, which”, and their duals and plurals. Ibn Ājurrūm lists five kinds of definite; Ibn Hishām counts this as a sixth.":
        "[[mawsul|isim maushul]] juga makrifat: alladhī, allatī, “yang”, serta bentuk mutsanna dan jamaknya. Ibn Ājurrūm menyebutkan lima jenis isim makrifat; Ibn Hishām menghitungnya sebagai jenis keenam.",
    "Not every annexation makes definite. The ordinary kind, Ibn Hishām says, gives definiteness or narrows the meaning. But when a describing word, such as a participle, is annexed to the word it governs, the annexation is only verbal: it lightens the phrase and makes nothing definite. The practice leaves such words out.":
        "Tidak setiap idhafah menjadikan makrifat. Jenis yang biasa, kata Ibn Hishām, memberi makrifat atau mempersempit makna. Tetapi ketika kata sifat, seperti isim fāʿil, disandarkan kepada kata yang diamalkannya, idhafah itu hanya pada lafaz: ia meringankan ungkapan dan tidak menjadikan apa pun makrifat. Latihan ini tidak memasukkan kata-kata seperti itu.",
    "A [[muannath_haqiqi|real feminine]] is a female being; a [[muannath_majazi|figurative feminine]] is feminine only in the language, as al-shams, “the sun”, is. With a figurative feminine the verb may take the -t or leave it; Ibn Hishām's example is the first āya below. A broken plural may take it too, even a plural of men.":
        "[[muannath_haqiqi|Muannats hakiki]] adalah makhluk betina; [[muannath_majazi|muannats majazi]] muannats hanya dalam bahasa, seperti al-shams, “matahari”. Pada muannats majazi, fiil boleh menerima -t atau meninggalkannya; contoh Ibn Hishām adalah āya pertama di bawah. Jamak taksir juga boleh menerimanya, meskipun jamak laki-laki.",
    "Yawmi l-dīni and al-raḥmāni l-raḥīmi look alike: two nouns side by side, the second in khafḍ. Yet one is “the Day of Judgement” and the other “the Merciful, the Compassionate”. How two words are joined tells you which one owns, which one describes, and which is simply added.":
        "Yawmi l-dīni dan al-raḥmāni l-raḥīmi tampak serupa: dua isim berdampingan, isim kedua dalam keadaan khafḍ. Namun, yang satu berarti “Hari Pembalasan”, sedangkan yang lain berarti “Yang Maha Pengasih, Yang Maha Penyayang”. Cara dua kata dirangkai menunjukkan mana yang memiliki, mana yang menerangkan, dan mana yang sekadar ditambahkan.",
    "How to tell the three apart":
        "Cara membedakan ketiganya",
    "Look between the two words: a particle such as wa- or fa-? Then it is ʿaṭf, and the second takes the state of the first.":
        "Lihat di antara kedua kata: apakah ada huruf seperti wa- atau fa-? Jika demikian, itu adalah ʿaṭf, dan isim kedua mengikuti keadaan isim pertama.",
    "Is the first noun bare, with no al- and no tanwīn, and the second in khafḍ? Then it is iḍāfa: “the … of …”.":
        "Apakah isim pertama tanpa al- dan tanpa tanwīn, sedangkan isim kedua dalam keadaan khafḍ? Jika demikian, itu adalah iḍāfa: “... dari ...”.",
    "Does the second describe the first, matching it in state and in al-? Then it is naʿt.":
        "Apakah yang kedua menerangkan yang pertama, sesuai dengannya dalam hal keadaan dan al-? Maka itu adalah naʿt.",
    "Words that give a complete sense make speech; words that leave it open make a phrase.":
        "Kata-kata yang memberikan makna lengkap membentuk kalam; kata-kata yang maknanya belum lengkap membentuk frasa.",
    "Iḍāfa is a bare first noun, then a noun in khafḍ that completes it.":
        "Iḍāfa adalah isim pertama tanpa al- dan tanpa tanwīn, lalu isim dalam khafḍ yang melengkapinya.",
    "Naʿt is a describing word that matches its noun; ʿaṭf has a particle between and the same state.":
        "Naʿt adalah kata yang menjelaskan dan sesuai dengan isimnya; ʿaṭf memiliki huruf di antaranya dan keadaan yang sama.",
    "Aṣḥābi l-fīli, “the people of the elephant”: aṣḥābi is bare, and al-fīli, in khafḍ, completes it.":
        "Aṣḥābi l-fīli, “pasukan bergajah”: aṣḥābi tanpa al- dan tanpa tanwīn, dan al-fīli, dalam khafḍ, melengkapinya.",
    "The first noun of an annexation has neither al- nor tanwīn: rabbi, not al-rabbi and not rabbun. That bare first noun is how you know what follows is annexed. Ibn Hishām gives the rule: annexation never comes together with tanwīn, with a nūn after the sign of iʿrāb, or with al-, except in a few phrases.":
        "Isim pertama dalam idhafah tidak memakai al- maupun tanwīn: rabbi, bukan al-rabbi dan bukan rabbun. Isim pertama yang tanpa itu menandakan bahwa kata sesudahnya disandarkan kepadanya. Ibn Hishām menjelaskan kaidahnya: idhafah tidak pernah bersamaan dengan tanwīn, dengan nūn setelah tanda iʿrāb, atau dengan al-, kecuali dalam beberapa frasa.",
    "Trying it on al-Fātiḥa":
        "Mencobanya pada al-Fātiḥa",
    "Run the test on al-Fātiḥa. Al-raḥmāni l-raḥīmi: both have al-, nothing stands between them, and the second describes the first, so it is naʿt. Yawmi l-dīni: yawmi has neither al- nor tanwīn, and al-dīni after it is in khafḍ, so it is iḍāfa. Sort the rest in the practice.":
        "Terapkan pengujian pada al-Fātiḥa. Al-raḥmāni l-raḥīmi: keduanya memiliki al-, tidak ada apa pun di antara keduanya, dan yang kedua menerangkan yang pertama, jadi ini adalah naʿt. Yawmi l-dīni: yawmi tidak memiliki al- maupun tanwīn, dan al-dīni setelahnya berstatus khafḍ, jadi ini adalah iḍāfa. Kelompokkan sisanya dalam latihan.",
    "Fākihatun wa-nakhlun wa-rummānun, “fruit, and palms, and pomegranates”: read the state of the first word and you have the state of all three. ʿAṭf is the rule that lets one reading carry down a whole list, and its particles tell you how the items stand to each other.":
        "Fākihatun wa-nakhlun wa-rummānun, “buah-buahan, kurma, dan delima”: baca keadaan kata pertama, maka Anda tahu keadaan ketiganya. ʿAṭf adalah kaidah yang membuat satu bacaan berlaku untuk seluruh daftar, dan huruf-hurufnya memberi tahu hubungan antarbagiannya.",
    "How to read a joined word":
        "Cara membaca kata yang dihubungkan",
    "Find the particle: wa-, fa-, thumma, aw, or another of the ten.":
        "Temukan huruf: wa-, fa-, thumma, aw, atau salah satu dari sepuluh lainnya.",
    "Find the word it is joined to: the one before it doing the same job in the sentence.":
        "Temukan kata yang disambungkan dengannya: kata sebelumnya yang menjalankan fungsi yang sama dalam kalimat.",
    "Give the joined word that word's state: rafʿ, naṣb or khafḍ, or jazm for a verb.":
        "Berikan kata yang dihubungkan itu keadaan kata tersebut: rafʿ, naṣb atau khafḍ, atau jazm untuk fiil.",
    "Read the particle for its meaning: wa- adds, fa- follows at once, thumma follows after a time, aw gives one of two.":
        "Bacalah makna huruf: wa- menambahkan, fa- menunjukkan urutan langsung, thumma menunjukkan urutan setelah jeda, aw memberikan salah satu dari dua pilihan.",
    "ʿAṭf joins a word to the one before it with one of ten particles.":
        "ʿAṭf menghubungkan sebuah kata dengan kata sebelumnya menggunakan salah satu dari sepuluh huruf.",
    "The joined word takes the same state, and a verb in jazm joins the same way.":
        "Kata yang dihubungkan memiliki keadaan yang sama, dan fiil dalam keadaan jazm dihubungkan dengan cara yang sama.",
    "Wa- adds, fa- follows at once, thumma follows after a time, and aw gives one of two.":
        "Wa- menambahkan, fa- mengikuti seketika, thumma mengikuti setelah beberapa waktu, dan aw memberikan salah satu dari dua pilihan.",
    "A joined word takes the state of the word it is joined to: rafʿ after rafʿ, naṣb after naṣb, khafḍ after khafḍ. Ibn Ājurrūm's rule is that short, and it means that once you know the state of the first word, you know the state of everything joined to it.":
        "Kata yang dihubungkan mengikuti keadaan kata yang dihubungkannya: rafʿ setelah rafʿ, naṣb setelah naṣb, khafḍ setelah khafḍ. Kaidah Ibn Ājurrūm sesingkat itu, dan artinya, begitu Anda tahu keadaan kata pertama, Anda tahu keadaan semua yang dihubungkan kepadanya.",
    "Each particle also adds a meaning of its own. Wa- simply puts things together, in no particular order. Fa- puts them in order, one straight after the other. Thumma puts them in order with time between. This is how Ibn Hishām tells the three apart.":
        "Setiap huruf juga menambahkan makna tersendiri. Wa- hanya menggabungkan beberapa hal tanpa urutan tertentu. Fa- mengurutkannya secara berurutan, satu demi satu. Thumma mengurutkannya dengan jeda waktu di antaranya. Begitulah Ibn Hishām membedakan ketiganya.",
    "Laʿallahu yatadhakkaru aw yakhshā, “that he may take heed or fear”: aw gives one of the two, and yakhshā takes the state of yatadhakkaru.":
        "Laʿallahu yatadhakkaru aw yakhshā, “agar ia mengambil pelajaran atau merasa takut”: aw menunjukkan salah satu dari keduanya, dan yakhshā mengambil keadaan yatadhakkaru.",
    "Al-ṣirāṭa l-mustaqīma, “the straight path”: the adjective comes after its noun, the reverse of English, and copies its ending. Once you see that, the adjective is the easiest word in an āya to read, because its noun has already told you everything about it.":
        "Al-ṣirāṭa l-mustaqīma, “jalan yang lurus”: naʿt datang sesudah isimnya, sama seperti dalam bahasa Indonesia, dan menyalin akhirannya. Begitu Anda melihat itu, naʿt menjadi kata yang paling mudah dibaca dalam sebuah āya, karena isimnya sudah memberi tahu segalanya tentang dia.",
    "How to read an adjective":
        "Cara membaca naʿt",
    "Find the noun it describes, usually the noun just before it.":
        "Temukan isim yang diterangkannya, biasanya isim yang tepat sebelumnya.",
    "Copy the noun's state: rafʿ, naṣb or khafḍ.":
        "Salin keadaan isim: rafʿ, naṣb atau khafḍ.",
    "Copy its definiteness: al- after al-, tanwīn after tanwīn.":
        "Ikuti makrifat atau nakirahnya: al- sesudah al-, tanwīn sesudah tanwīn.",
    "Copy its gender and number, but expect a plural of things to take a feminine singular.":
        "Salin gender dan jumlahnya, tetapi jamak benda sering memakai muannats tunggal.",
    "An adjective comes after its noun and follows it.":
        "Naʿt datang setelah isim-nya dan mengikuti isim tersebut.",
    "It takes the noun's state and whether it is definite.":
        "Ia mengikuti keadaan isim dan makrifat atau nakirahnya.",
    "When it describes the noun itself, it takes the noun's gender and number too.":
        "Ketika ia menjelaskan isim itu sendiri, ia juga mengikuti gender dan jumlah isim tersebut.",
    "An [[naat|adjective]] follows the noun it describes, the [[manut]]: in rafʿ, naṣb and khafḍ, and in being definite or indefinite. Whatever the noun is, the adjective is too. Ibn Ājurrūm defines it by exactly that: a follower.":
        "[[naat|Sifat]] mengikuti isim yang diterangkannya, yaitu [[manut]]: dalam rafʿ, naṣb, dan khafḍ, serta dalam makrifat atau nakirah. Apa pun keadaan isimnya, sifatnya pun demikian. Ibn Ājurrūm mendefinisikannya tepat dengan itu: pengikut.",
    "Only the noun's state changes, and the adjective changes with it. Ibn Ājurrūm shows one adjective in all three: qāma zaydun l-ʿāqilu, “the wise Zayd stood”; raʾaytu zaydan l-ʿāqila, “I saw the wise Zayd”; marartu bi-zaydin l-ʿāqili, “I passed by the wise Zayd”.":
        "Hanya keadaan isim yang berubah, dan naʿt mengikutinya. Ibn Ājurrūm menampilkan satu naʿt dalam ketiga-tiganya: qāma zaydun l-ʿāqilu, “Zayd yang bijaksana berdiri”; raʾaytu zaydan l-ʿāqila, “Saya melihat Zayd yang bijaksana”; marartu bi-zaydin l-ʿāqili, “Saya melewati Zayd yang bijaksana”.",
    "When the adjective describes its noun itself, it also follows it in gender, and in being singular, dual or plural. Ibn Hishām puts this as a condition, that the adjective “carries a hidden pronoun”: an unseen pronoun pointing back to the noun before it. An adjective that is about its own noun follows it in everything.":
        "Ketika naʿt menerangkan isimnya sendiri, ia juga mengikutinya dalam gender, dan dalam mufrad, mutsanna, atau jamak. Ibn Hishām menyebutnya sebagai syarat, yaitu naʿt itu “mengandung kata ganti tersembunyi”: kata ganti yang tidak tampak, yang merujuk kembali kepada isim sebelumnya. Naʿt yang menerangkan isimnya sendiri mengikutinya dalam segala hal.",
    "An adjective can do several jobs: narrow the noun, make it clear, praise, blame, ask mercy for it, or stress it. Ibn Hishām lists them, and a noun may take more than one adjective.":
        "Naʿt dapat memiliki beberapa fungsi: membatasi isim, memperjelasnya, memujinya, mencelanya, memohonkan rahmat baginya, atau menegaskannya. Ibn Hishām menyebutkan fungsi-fungsi tersebut, dan sebuah isim dapat memiliki lebih dari satu naʿt.",
    "Al-raḥīmi: a second adjective of the same noun, in khafḍ like the first.":
        "Al-raḥīmi: naʿt kedua dari isim yang sama, dalam keadaan khafḍ seperti yang pertama.",
    "Allāhu l-ṣamadu has no verb and no word for “is”, yet it is a full sentence: “God is the Eternal”. Many of the Qurʾān's statements are built this way, and reading them means finding the two halves: what is spoken of, and what is said about it.":
        "Allāhu l-ṣamadu tidak memiliki fiil dan tidak ada kata untuk “adalah”, tetapi tetap kalimat yang lengkap: “Allah adalah Yang Maha Kekal”. Banyak pernyataan Al-Qurʾān tersusun seperti ini, dan membacanya berarti menemukan dua bagiannya: apa yang dibicarakan, dan apa yang dikatakan tentangnya.",
    "How to find the two parts":
        "Cara menemukan dua bagian",
    "Does the sentence open with a noun or a pronoun, not a verb? Then it is nominal, and that word is usually the mubtadaʾ.":
        "Apakah kalimat diawali isim atau kata ganti, bukan fiil? Kalau begitu, itu jumlah ismiyyah, dan kata itu biasanya mubtadaʾ.",
    "Find what is said about it, the khabar: one word, a particle with its noun, a verb with its doer, or a whole sentence.":
        "Temukan apa yang dikatakan tentangnya, khabar: satu kata, huruf beserta isimnya, fiil beserta pelakunya, atau satu kalimat lengkap.",
    "If a particle with its noun comes first, as lakum does, look for the mubtadaʾ after it.":
        "Jika sebuah huruf beserta isimnya berada di awal, seperti lakum, carilah mubtadaʾ setelahnya.",
    "Both parts are in rafʿ. Where one is a pronoun, which is mabnī, look for the rafʿ on the other.":
        "Kedua bagian dalam keadaan rafʿ. Jika salah satunya kata ganti, yang mabnī, carilah rafʿ pada bagian lainnya.",
    "A nominal sentence is a mubtadaʾ and a khabar, with no word for “is”.":
        "Jumlah ismiyyah terdiri dari mubtadaʾ dan khabar, tanpa kata yang berarti “adalah”.",
    "Both are in rafʿ.":
        "Keduanya dalam keadaan rafʿ.",
    "The khabar may be a phrase or a sentence, and it may come first.":
        "Khabar dapat berupa frasa atau kalimat, dan dapat muncul lebih dahulu.",
    "Al-ṣamadu: the khabar, what is said about Allāh, in rafʿ.":
        "Al-ṣamadu: khabar, yaitu yang dikatakan tentang Allāh, dalam keadaan rafʿ.",
    "Huwa: the mubtadaʾ. It is mabnī, so its rafʿ cannot be seen.":
        "Huwa: mubtadaʾ. Ia mabnī, sehingga rafʿ-nya tidak dapat terlihat.",
    "Anā, antum, huwa: “I”, “you”, “He”. Al-Kāfirūn turns on exactly these, who worships and who is spoken to. The pronouns that stand on their own are short, common, and never change their ending, so learning them once pays off on every page.":
        "Anā, antum, huwa: “saya”, “kalian”, “Dia”. Surah al-Kāfirūn berpusat tepat pada kata-kata ini: siapa yang menyembah dan siapa yang diajak bicara. Kata ganti yang berdiri sendiri itu pendek, sering muncul, dan akhirannya tidak pernah berubah, jadi mempelajarinya sekali bermanfaat di setiap halaman.",
    "How to name a pronoun's person":
        "Cara menentukan siapa yang ditunjuk kata ganti",
    "Anā or naḥnu? The speaker.":
        "Anā atau naḥnu? Pembicara.",
    "Does it begin with ant-, as anta, anti, antumā, antum, antunna? The one spoken to.":
        "Apakah dimulai dengan ant-, seperti anta, anti, antumā, antum, antunna? Yang diajak bicara.",
    "Huwa, hiya, humā, hum or hunna? Someone absent.":
        "Huwa, hiya, humā, hum atau hunna? Seseorang yang tidak hadir.",
    "Joined to a word, like -kum, or hidden in a verb? It is still a pronoun, but not one of these twelve.":
        "Menyatu pada suatu kata, seperti -kum, atau tersembunyi dalam fiil? Itu tetap kata ganti, tetapi bukan salah satu dari dua belas ini.",
    "A pronoun points to the speaker, the one spoken to, or someone absent.":
        "Kata ganti merujuk pada pembicara, orang yang diajak bicara, atau orang yang tidak hadir.",
    "Twelve stand on their own: two for the speaker, five for the one spoken to, five for the absent.":
        "Dua belas berdiri sendiri: dua untuk pembicara, lima untuk lawan bicara, lima untuk orang yang tidak hadir.",
    "They are mabnī; as a mubtadaʾ, they leave the rafʿ to be seen on the khabar.":
        "Semuanya mabnī; sebagai mubtadaʾ, rafʿ-nya terlihat pada khabar.",
    "A [[damir]], a pronoun, points to one of three: a [[mutakallim]], the speaker; a [[mukhatab]], the one spoken to; or a [[ghaib]], someone absent: the one spoken about. That is Ibn Hishām's definition, and every pronoun is one of the three.":
        "[[damir]], sebuah kata ganti, merujuk pada salah satu dari tiga hal: [[mutakallim]], orang yang berbicara; [[mukhatab]], orang yang diajak bicara; atau [[ghaib]], seseorang yang tidak hadir, yaitu orang yang dibicarakan. Itulah definisi Ibn Hishām, dan setiap kata ganti termasuk salah satu dari ketiganya.",
    "Twelve pronouns stand on their own. Two belong to the speaker: anā, “I”, and naḥnu, “we”. Five to the one spoken to: anta to a man, anti to a woman, antumā to two, antum to men, antunna to women. Five to the absent: huwa, “he”; hiya, “she”; humā, “they two”; hum and hunna, “they”, men and women. Ibn Ājurrūm's list writes anta and anti alike: only the vowel, unwritten, tells them apart.":
        "Dua belas kata ganti berdiri sendiri. Dua untuk pembicara: anā, “saya”, dan naḥnu, “kami”. Lima untuk orang yang diajak bicara: anta untuk laki-laki, anti untuk perempuan, antumā untuk dua orang, antum untuk laki-laki, antunna untuk perempuan. Lima untuk orang yang tidak hadir: huwa, “dia” (laki-laki); hiya, “dia” (perempuan); humā, “mereka berdua”; hum dan hunna, “mereka”, laki-laki dan perempuan. Daftar Ibn Ājurrūm menulis anta dan anti dengan cara yang sama: hanya harakatnya, yang tidak ditulis, yang membedakan keduanya.",
    "Bismi llāhi, rabbi l-ʿālamīna, māliki yawmi l-dīni: al-Fātiḥa is built of iḍāfas. It is how Arabic says “of”, and once you can see the bare first noun and the khafḍ after it, whole chains of “the … of the … of …” fall into place.":
        "Bismi llāhi, rabbi l-ʿālamīna, māliki yawmi l-dīni: al-Fātiḥa tersusun dari iḍāfa. Inilah cara bahasa Arab mengatakan “… dari …”, dan begitu Anda bisa melihat isim pertama yang tanpa al- dan tanpa tanwīn serta khafḍ sesudahnya, rangkaian “… dari … dari …” menjadi jelas.",
    "How to read an iḍāfa":
        "Cara membaca iḍāfa",
    "Find a noun with no al- and no tanwīn, or a dual or plural that has lost its nūn.":
        "Temukan isim tanpa al- dan tanpa tanwīn, atau mutsanna atau jamak yang nūn-nya telah dihilangkan.",
    "The noun right after it is what it is annexed to: it is in khafḍ.":
        "Isim yang langsung mengikutinya adalah yang disandarkan kepadanya: isim tersebut dalam keadaan khafḍ.",
    "If that noun is bare too, the chain goes on; every term after the first is in khafḍ.":
        "Jika isim itu juga tanpa al- dan tanpa tanwīn, rangkaiannya berlanjut; setiap unsur sesudah yang pertama dalam keadaan khafḍ.",
    "Give the first term the state of its own place in the sentence.":
        "Berikan unsur pertama keadaan sesuai posisinya sendiri dalam kalimat.",
    "In iḍāfa a noun is annexed to the noun after it, and that noun is in khafḍ.":
        "Dalam iḍāfa, isim disandarkan kepada isim setelahnya, dan isim tersebut dalam keadaan khafḍ.",
    "The first term gives up al-, tanwīn, and the nūn of a dual or plural.":
        "Unsur pertama menghilangkan al-, tanwīn, dan nūn mutsanna atau jamak.",
    "The first term keeps the state its place gives it; the iḍāfa decides only the second.":
        "Unsur pertama mempertahankan keadaan yang ditentukan oleh posisinya; iḍāfa hanya menentukan unsur kedua.",
    "In [[idafa]], a noun is annexed to the noun after it, and that second noun goes into khafḍ. In ghulāmu zaydin, “Zayd's boy”, the first noun, the [[mudaf]], is annexed to the second, the [[mudaf_ilayh]]. Ibn Ājurrūm names it as one of three things that put a noun in khafḍ, with a particle and with following a word in khafḍ. Lesson 7 met iḍāfa as a compound; this is its rule.":
        "Dalam [[idafa]], sebuah isim disandarkan kepada isim setelahnya, dan isim kedua itu menjadi khafḍ. Dalam ghulāmu zaydin, “anak laki-laki Zayd”, isim pertama, [[mudaf]], disandarkan kepada isim kedua, [[mudaf_ilayh]]. Ibn Ājurrūm menyebutnya sebagai salah satu dari tiga hal yang menjadikan isim berada dalam khafḍ, bersama huruf dan mengikuti kata yang berada dalam khafḍ. Pelajaran 7 memperkenalkan iḍāfa sebagai sebuah gabungan; inilah kaidahnya.",
    "An iḍāfa stands for an unspoken particle, and that particle gives it its meaning. Ghulāmu zaydin is a boy belonging to Zayd, the sense of li-; thawbu khazzin is a garment made of silk, the sense of min. Ibn Ājurrūm gives these two; Ibn Hishām adds a third, the sense of fī, “in”: makru l-layli, “scheming in the night”.":
        "Iḍāfa mewakili huruf yang tidak diucapkan, dan huruf itu memberinya makna. Ghulāmu zaydin berarti anak laki-laki milik Zayd, dengan makna li-; thawbu khazzin berarti pakaian yang terbuat dari sutra, dengan makna min. Ibn Ājurrūm menyebutkan dua contoh ini; Ibn Hishām menambahkan contoh ketiga, dengan makna fī, “di dalam”: makru l-layli, “tipu daya di malam hari”.",
    "Aṣḥābi l-fīli, “the companions of the elephant”: aṣḥābi is bare, and al-fīli is in khafḍ.":
        "Aṣḥābi l-fīli, “pasukan bergajah”: aṣḥābi tanpa al- dan tanpa tanwīn, dan al-fīli dalam keadaan khafḍ.",
    "Mithqāla dharratin, “the weight of an atom”: mithqāla has no tanwīn, and dharratin, in khafḍ, completes it.":
        "Mithqāla dharratin, “seberat zarah”: mithqāla tidak memiliki tanwīn, dan dharratin, dalam keadaan khafḍ, melengkapinya.",
    "Everything above is iḍāfa “of meaning”, maʿnawiyya, because it makes the first term definite or specific. When an adjective is annexed to what it governs, as bālighu l-kaʿbati, “reaching the Kaʿba”, Ibn Hishām calls the iḍāfa lafẓiyya, “of form”: it is only for lightness, and does not make the adjective definite, as lesson 6 said.":
        "Semua yang di atas adalah iḍāfa “secara makna”, maʿnawiyya, karena menjadikan unsur pertama makrifat atau khusus. Ketika naʿt disandarkan kepada kata yang diamalkannya, seperti bālighu l-kaʿbati, “sampai ke Kaʿbah”, Ibn Hishām menyebut iḍāfa itu lafẓiyya, “secara lafaz”: hanya untuk meringankan, dan tidak menjadikan naʿt itu makrifat, sebagaimana kata pelajaran 6.",
    "Dīnukum, rabbihim, ʿalayhim: “your religion”, “their Lord”, “upon them”. Arabic says “my”, “your” and “their” with a small pronoun joined to the end of a word, and that ending says who is meant. Misread it and you change whose Lord, whose religion.":
        "Dīnukum, rabbihim, ʿalayhim: “agama kalian”, “Tuhan mereka”, “atas mereka”. Bahasa Arab mengatakan “-ku”, “-mu” dan “mereka” dengan kata ganti kecil yang disambung di akhir kata, dan akhiran itulah yang menunjukkan siapa yang dimaksud. Salah membacanya, dan Anda mengubah Tuhan siapa, agama siapa.",
    "How to read a joined pronoun":
        "Cara membaca kata ganti yang bersambung",
    "Split it off the end of the word: -ī, -nā, -ka, -ki, -kum, -hu, -hā, -hum and the rest.":
        "Pisahkan dari akhir kata: -ī, -nā, -ka, -ki, -kum, -hu, -hā, -hum dan seterusnya.",
    "Name its person: -ī and -nā the speaker, a k- form the one spoken to, an h- form someone absent.":
        "Tentukan siapa yang ditunjuknya: -ī dan -nā pembicara, bentuk k- lawan bicara, bentuk h- orang yang tidak hadir.",
    "After a noun, or a particle of khafḍ, it is in khafḍ; after a verb it is not.":
        "Setelah isim atau huruf khafḍ, ia berstatus khafḍ; setelah fiil, ia tidak demikian.",
    "After an i or a y, read -hi for -hu and -him for -hum.":
        "Setelah i atau y, baca -hi untuk -hu dan -him untuk -hum.",
    "A joined pronoun on a noun is what the noun is annexed to, so it is in khafḍ.":
        "Kata ganti yang bersambung pada isim adalah tempat isim itu disandarkan, sehingga kata ganti itu dalam keadaan khafḍ.",
    "After a particle of khafḍ it stands where a noun in khafḍ would stand.":
        "Setelah huruf khafḍ, ia menempati posisi yang ditempati isim dalam keadaan khafḍ.",
    "The speaker's have -ī or -nā, the one spoken to's a k, the absent's an h.":
        "Kata ganti pembicara berupa -ī atau -nā, kata ganti lawan bicara memakai k, kata ganti orang yang tidak hadir memakai h.",
    "A [[muttasil]] pronoun, one joined to the word before it, can stand in any of the three states, and Ibn Hishām's three examples show them all. The tāʾ of qumtu, “I stood”, is the doer, in rafʿ; the kāf of akramaka, “he honoured you”, is the one honoured, in naṣb; the hāʾ of ghulāmuhu, “his boy”, is what ghulāmu is annexed to, in khafḍ. This lesson is the third.":
        "Kata ganti [[muttasil]], yang bersambung dengan kata sebelumnya, dapat menempati salah satu dari tiga keadaan, dan ketiga contoh Ibn Hishām menunjukkan semuanya. Tāʾ pada qumtu, “aku berdiri”, adalah pelaku, dalam keadaan rafʿ; kāf pada akramaka, “dia menghormatimu”, adalah orang yang dihormati, dalam keadaan naṣb; hāʾ pada ghulāmuhu, “anak lelakinya”, adalah kata yang menjadi tempat ghulāmu disandarkan, dalam keadaan khafḍ. Pelajaran ini adalah pelajaran ketiga.",
    "The forms, by person":
        "Bentuknya, menurut orangnya",
    "Here are the joined pronouns of khafḍ as the Qurʾān writes them, by person. The speaker: -ī, “my”, and -nā, “our”. The one spoken to: -ka and -ki, “your”, to a man and to a woman; -kumā, to two; -kum and -kunna, to men and to women. The absent: -hu, “his”; -hā, “her”; -humā, of two; -hum and -hunna, of men and of women. After i or y, -hu, -hum and -hunna are said -hi, -him and -hinna: bihi, ʿalayhim. The books give the rule, not this table; the table is ours.":
        "Inilah kata ganti bersambung untuk khafḍ sebagaimana ditulis dalam Al-Qurʾān, menurut siapa yang ditunjuk. Pembicara: -ī, “-ku”, dan -nā, “kami”. Lawan bicara: -ka dan -ki, “-mu”, untuk laki-laki dan perempuan; -kumā, untuk dua orang; -kum dan -kunna, untuk laki-laki dan perempuan. Yang tidak hadir: -hu, “-nya” (laki-laki); -hā, “-nya” (perempuan); -humā, untuk dua orang; -hum dan -hunna, untuk laki-laki dan perempuan. Setelah i atau y, -hu, -hum dan -hunna dilafalkan -hi, -him dan -hinna: bihi, ʿalayhim. Kitab-kitab memberi kaidahnya, bukan tabel ini; tabel ini susunan kami.",
    "Yā qawmi, yā ādamu, yā banī isrāʾīla: the Qurʾān calls out to its listeners again and again. Calling a noun changes its ending in a way no other rule does, and just two outcomes cover every case.":
        "Yā qawmi, yā ādamu, yā banī isrāʾīla: Al-Qurʾān menyeru para pendengarnya berulang kali. Menyeru sebuah isim mengubah akhiran isim dengan cara yang tidak dilakukan kaidah lain, dan hanya dua hasil yang mencakup semua kasus.",
    "How to read a called noun":
        "Cara membaca isim yang dipanggil",
    "Find the noun right after yā.":
        "Temukan isim tepat setelah yā.",
    "Is it annexed, completed by the word after it, or an indefinite meant for no one? Then it is in naṣb.":
        "Apakah ia diidhafahkan, dilengkapi oleh kata sesudahnya, atau nakirah yang tidak ditujukan kepada siapa pun? Maka ia dalam keadaan naṣb.",
    "Is it a proper name on its own, or an indefinite meant for the one in front of you? Then it is built on ḍamma, with no tanwīn.":
        "Apakah itu nama diri yang berdiri sendiri, atau nakirah yang ditujukan kepada orang di hadapan Anda? Maka ia mabnī atas ḍamma, tanpa tanwīn.",
    "A kasra at the end, as in yā qawmi, is usually a dropped “my”: annexed, so in naṣb.":
        "Kasrah di akhir, seperti pada yā qawmi, biasanya merupakan bentuk “-ku” yang dihilangkan: diidhafahkan, sehingga berstatus naṣb.",
    "The noun called with yā is the munādā.":
        "Isim yang dipanggil dengan yā disebut munādā.",
    "A name on its own, or one particular person addressed, is built on ḍamma.":
        "Nama yang berdiri sendiri, atau seseorang tertentu yang diseru, mabnī atas ḍamma.",
    "An annexed noun, a noun like one, or no one in particular is in naṣb.":
        "Isim yang diidhafahkan, isim yang serupa dengannya, atau yang tidak ditujukan kepada siapa pun, dalam keadaan naṣb.",
    "Whatever is called comes out one of two ways: built on ḍamma, or in naṣb. Which one depends on its kind, and Ibn Ājurrūm sorts the munādā into five: a proper name on its own, yā zaydu; an indefinite noun meant for one particular thing, yā rajulu said to a man in front of you; an indefinite meant for no one in particular; an annexed noun, yā ʿabda llāhi; and a noun like an annexed one, completed by the word after it, yā ṭāliʿan jabalan, “O you climbing a mountain”.":
        "Apa pun yang diseru keluar dalam salah satu dari dua bentuk: mabnī atas ḍamma, atau dalam keadaan naṣb. Yang mana bergantung pada jenisnya, dan Ibn Ājurrūm membagi munādā menjadi lima: nama diri yang berdiri sendiri, yā zaydu; isim nakirah yang ditujukan kepada satu yang tertentu, yā rajulu yang diucapkan kepada seorang laki-laki di hadapan Anda; isim nakirah yang tidak ditujukan kepada siapa pun; isim yang disandarkan, yā ʿabda llāhi; dan isim yang serupa dengan yang disandarkan, yang dilengkapi oleh kata sesudahnya, yā ṭāliʿan jabalan, “Wahai orang yang mendaki gunung”.",
    "Yā abati, “O my father”: annexed to “my”, so in naṣb, said here with kasra.":
        "Yā abati, “Wahai ayahku”: diidhafahkan kepada “-ku”, sehingga dalam keadaan naṣb, diucapkan di sini dengan kasra.",
    "Bismi llāhi l-raḥmāni l-raḥīmi: three nouns in khafḍ in a row, each for a different reason. Khafḍ endings are everywhere in the Qurʾān, and knowing what caused each one tells you how that word hangs on the word before it.":
        "Bismi llāhi l-raḥmāni l-raḥīmi: tiga isim berstatus khafḍ berurutan, masing-masing karena alasan yang berbeda. Akhiran khafḍ terdapat di seluruh Al-Qurʾān, dan mengetahui penyebab masing-masing akhiran memberi tahu bagaimana kata itu bergantung pada kata sebelumnya.",
    "How to say what put a noun in khafḍ":
        "Cara menentukan apa yang menjadikan isim khafḍ",
    "Is there a particle of khafḍ right before it, or joined to its front? Then the particle.":
        "Apakah ada huruf khafḍ tepat sebelumnya, atau menyatu di depannya? Maka hurufnya.",
    "Is the word before it a bare noun, with no al- and no tanwīn, that it completes? Then iḍāfa.":
        "Apakah kata sebelumnya adalah isim tanpa al- dan tanpa tanwīn yang dilengkapinya? Maka itu iḍāfa.",
    "Does it describe a word in khafḍ before it, or is it joined to one by wa-? Then it follows that word.":
        "Apakah ia menjelaskan kata dalam keadaan khafḍ yang mendahuluinya, ataukah ia dihubungkan dengan salah satunya menggunakan wa-? Maka, ia mengikuti kata tersebut.",
    "A noun is in khafḍ after a particle, by iḍāfa, or by following a word in khafḍ.":
        "Isim berkedudukan khafḍ setelah huruf, melalui iḍāfa, atau dengan mengikuti kata yang berkedudukan khafḍ.",
    "Most particles of khafḍ take a pronoun too; a few take only a noun.":
        "Sebagian besar huruf khafḍ juga dapat diikuti kata ganti; beberapa hanya dapat diikuti isim.",
    "A particle with its noun works as one unit, and can be the khabar.":
        "Sebuah huruf bersama isimnya berfungsi sebagai satu kesatuan dan dapat menjadi khabar.",
    "A noun is in khafḍ for one of three reasons: after a particle, as the ism of bismi; by iḍāfa, as llāhi in bismi llāhi; or by following a word in khafḍ, as al-raḥmāni follows llāhi. Ibn Ājurrūm names these three. Lessons 8, 9 and 12 taught the last two. This lesson is the first, and its practice asks all three.":
        "Isim berada dalam keadaan khafḍ karena salah satu dari tiga sebab: setelah huruf, seperti isim pada bismi; karena iḍāfa, seperti llāhi dalam bismi llāhi; atau karena mengikuti kata yang berkeadaan khafḍ, seperti al-raḥmāni yang mengikuti llāhi. Ibn Ājurrūm menyebutkan ketiganya. Pelajaran 8, 9, dan 12 membahas dua sebab terakhir. Pelajaran ini membahas sebab pertama, dan latihannya mencakup ketiganya.",
    "The particles of khafḍ are the ones lesson 1 met, with a few more: min, ilā, ʿan, ʿalā, fī, rubba, bi-, ka- and li-; the particles of oath wa-, bi- and ta-; the wāw that stands for rubba; and mudh and mundhu, “since”. Ibn Ājurrūm lists them all here. The particle with its noun is called al-jārr wa-l-majrūr, “what puts in khafḍ and what is put in it”.":
        "Huruf khafḍ adalah huruf yang ditemui pada pelajaran 1, ditambah beberapa lagi: min, ilā, ʿan, ʿalā, fī, rubba, bi-, ka- dan li-; huruf sumpah wa-, bi- dan ta-; wāw yang mewakili rubba; serta mudh dan mundhu, “sejak”. Ibn Ājurrūm menyebutkan semuanya di sini. Huruf beserta isimnya disebut al-jārr wa-l-majrūr, “yang menyebabkan khafḍ dan yang dikenai khafḍ”.",
    "Most particles of khafḍ take a noun or a pronoun alike, so min gives minhu and ʿalā gives ʿalayhim. A few take only a noun that is seen, never a pronoun: rubba, mudh, mundhu, ka-, ḥattā, and the wāw and tāʾ of oath. That is how Ibn Hishām sorts them.":
        "Sebagian besar huruf khafḍ masuk pada isim maupun kata ganti, sehingga min menjadi minhu dan ʿalā menjadi ʿalayhim. Beberapa hanya masuk pada isim yang tampak, tidak pernah pada kata ganti: rubba, mudh, mundhu, ka-, ḥattā, serta wāw dan tāʾ sumpah. Begitulah Ibn Hishām mengelompokkannya.",
    "Dhālika l-kitābu, “that Book”, opens al-Baqara; wa-hādhā l-baladi l-amīni, “and this safe land”, is sworn by in al-Tīn. Near and far are built into the word itself, and a small kāf at its end is all that tells them apart.":
        "Dhālika l-kitābu, “Kitab itu”, membuka surah al-Baqara; wa-hādhā l-baladi l-amīni, “dan negeri yang aman ini”, dijadikan sumpah dalam surah al-Tīn. Dekat dan jauh sudah ada dalam kata itu sendiri, dan satu kāf kecil di akhirnya itulah yang membedakan keduanya.",
    "How to read a pointing word":
        "Cara membaca kata tunjuk",
    "Set aside a hā- at the front: it only calls attention.":
        "Abaikan hā- di bagian depan: itu hanya untuk menarik perhatian.",
    "Look at the end: a kāf, often with a lām before it, points far; no kāf points near.":
        "Perhatikan bagian akhirnya: kāf, yang sering didahului lām, menunjukkan jarak jauh; tanpa kāf menunjukkan jarak dekat.",
    "Read the middle for what it points at: dhā one masculine, dhih or tī one feminine, -āni or -ayni two, ulāʾ many.":
        "Bacalah bagian tengah untuk mengetahui apa yang dirujuknya: dhā untuk satu mudzakkar, dhih atau tī untuk satu muannats, -āni atau -ayni untuk dua, ulāʾ untuk banyak.",
    "A pointing word is definite and mabnī.":
        "Kata tunjuk adalah makrifat dan mabnī.",
    "Its form changes for one, two or many, and for masculine and feminine.":
        "Bentuknya berubah untuk satu, dua, atau banyak, serta untuk mudzakkar dan muannats.",
    "A kāf at the end points far; without it, near.":
        "Kāf di akhir menunjukkan jarak jauh; tanpanya, jarak dekat.",
    "Dhālika l-kitābu, “that Book”: a pointing word, definite, before a noun with al-.":
        "Dhālika l-kitābu, “Kitab itu”: kata tunjuk, makrifat, sebelum isim yang memakai al-.",
    "The pointing word changes with what it points at. For one masculine thing it is dhā. For one feminine, Ibn Hishām lists five forms, dhī, dhih, tī, tih and tā; hādhihi in 2:35 is built on dhih. For two it is dhāni and tāni, with an alif in rafʿ and a yāʾ in khafḍ and naṣb, as the dual of lesson 5. For many, masculine or feminine, it is ulāʾi.":
        "Kata tunjuk berubah sesuai dengan yang ditunjuknya. Untuk satu benda mudzakkar, bentuknya adalah dhā. Untuk satu benda muannats, Ibn Hishām mencatat lima bentuk: dhī, dhih, tī, tih, dan tā; hādhihi dalam 2:35 dibentuk dari dhih. Untuk dua benda, bentuknya adalah dhāni dan tāni, dengan alif pada rafʿ dan yāʾ pada khafḍ dan naṣb, seperti bentuk mutsanna pada pelajaran 5. Untuk banyak benda, baik mudzakkar maupun muannats, bentuknya adalah ulāʾi.",
    "Hal atāka ḥadīthu l-ghāshiyati, “Has the story of the Overwhelming come to you?” The Qurʾān often asks, and the question word decides what follows: a particle like hal only asks, while a noun like man or kam also takes a place in the sentence.":
        "Hal atāka ḥadīthu l-ghāshiyati, “Sudahkah sampai kepadamu berita tentang al-Ghāshiya?” Al-Qurʾān sering bertanya, dan kata tanya menentukan apa yang mengikutinya: huruf seperti hal hanya bertanya, sedangkan isim seperti man atau kam juga menempati suatu kedudukan dalam kalimat.",
    "How to class a question word":
        "Cara menggolongkan kata tanya",
    "Hal, or an a- joined to the front? A particle: it only asks.":
        "Hal, atau a- yang menyatu di depan? Huruf: hanya bertanya.",
    "Man, mā, mādhā, kam, ayy, kayfa, matā, ayna or ayyāna? A noun.":
        "Man, mā, mādhā, kam, ayy, kayfa, matā, ayna atau ayyāna? Isim.",
    "To check a noun, look for the noun's signs: ayy takes khafḍ after min, and kayfa can follow ʿalā.":
        "Untuk memeriksa isim, carilah tanda-tandanya: ayy menerima khafḍ setelah min, dan kayfa dapat mengikuti ʿalā.",
    "A question opens with a particle, hal or a-, or with a noun.":
        "Sebuah pertanyaan diawali dengan huruf, hal atau a-, atau dengan isim.",
    "Man, mā, kam and ayy are nouns, and so, in Mughnī, are kayfa, matā, ayna and ayyāna.":
        "Man, mā, kam, dan ayy adalah isim; demikian pula kayfa, matā, ayna, dan ayyāna dalam Mughnī.",
    "After kam, the thing counted comes in naṣb.":
        "Setelah kam, sesuatu yang dihitung datang dalam keadaan naṣb.",
    "Mā, “what?”, is the partner of man: Ibn Hishām pairs them as “the two of asking”, and notes that dhā after either of them can be a relative noun: mādhā, “what is it that…?”. Lesson 18 takes up the relatives.":
        "Mā, “apa?”, adalah pasangan man: Ibn Hishām memasangkan keduanya sebagai “dua kata tanya”, dan mencatat bahwa dhā setelah salah satunya dapat menjadi isim maushul: mādhā, “apa yang…?”. Pelajaran 18 membahas isim maushul.",
    "Kayfa, “how?”, is a noun too, because a particle of khafḍ can come before it, as in ʿalā kayfa tabīʿu. Qaṭr al-Nadā does not say so; Ibn Hishām's longer book, Mughnī al-Labīb, does. In the same book he calls matā, “when?”, a noun of asking, and counts ayna, “where?”, and ayyāna, “when?”, among the nouns of asking.":
        "Kayfa, “bagaimana?”, juga isim, karena huruf khafḍ dapat mendahuluinya, seperti dalam ʿalā kayfa tabīʿu. Qaṭr al-Nadā tidak menyebutkannya; kitab Ibn Hishām yang lebih panjang, Mughnī al-Labīb, menyebutkannya. Dalam kitab yang sama, ia menyebut matā, “kapan?”, sebagai isim istifham, dan memasukkan ayna, “di mana?”, serta ayyāna, “kapan?”, ke dalam isim istifham.",
    "Alladhīna anʿamta ʿalayhim, “those whom You have blessed”: al-Fātiḥa asks for the path of people named only by a relative noun and the sentence after it. Relatives are how the Qurʾān describes people by what they do, and each one leans on a sentence to finish it.":
        "Alladhīna anʿamta ʿalayhim, “orang-orang yang telah Engkau beri nikmat”: al-Fātiḥa memohon jalan orang-orang yang disebut hanya dengan isim maushul dan kalimat sesudahnya. Isim maushul adalah cara Al-Qurʾān menggambarkan orang melalui perbuatan mereka, dan masing-masing bergantung pada sebuah kalimat untuk melengkapinya.",
    "How to read a relative noun":
        "Cara membaca isim maushul",
    "Find the relative: alladhī and its family, or man and mā.":
        "Temukan isim maushul: alladhī dan kelompoknya, atau man dan mā.",
    "Read the sentence after it, the ṣila: the relative is not complete without it.":
        "Bacalah kalimat setelahnya, yaitu ṣila: isim maushul tidak lengkap tanpanya.",
    "Look in the ṣila for the pronoun that points back, the ʿāʾid; it may be left unsaid.":
        "Carilah di dalam ṣila kata ganti yang merujuk kembali, yaitu ʿāʾid; kata ganti itu bisa tidak disebutkan.",
    "Ask whether the relative has a form for one gender and number, or serves them all.":
        "Tanyakan apakah isim maushul memiliki bentuk untuk satu gender dan jumlah tertentu, atau digunakan untuk semuanya.",
    "A relative noun is definite, and needs a ṣila to complete it.":
        "Isim maushul bersifat makrifat dan memerlukan ṣila untuk melengkapinya.",
    "Alladhī and its family have a form for each gender and number; man and mā serve for all.":
        "Alladhī dan kelompoknya memiliki bentuk untuk setiap gender dan jumlah; man dan mā berlaku untuk semuanya.",
    "The ṣila holds a pronoun pointing back to the relative, though it may be unsaid.":
        "Ṣila mengandung kata ganti yang merujuk kembali kepada isim maushul, meskipun kata ganti itu bisa tidak disebutkan.",
    "The [[mawsul]], the relative noun, has a form for each gender and number: alladhī for one masculine, allatī for one feminine, alladhāni and allatāni for two, with an alif in rafʿ and a yāʾ in khafḍ and naṣb; alladhīna for men, with the yāʾ always, and al-ulā; allāʾī and allātī for women. Ibn Hishām lists them among the definite.":
        "[[mawsul]], isim maushul, memiliki bentuk untuk setiap gender dan jumlah: alladhī untuk satu mudzakkar, allatī untuk satu muannats, alladhāni dan allatāni untuk dua, dengan alif pada rafʿ serta yāʾ pada khafḍ dan naṣb; alladhīna untuk laki-laki, selalu dengan yāʾ, dan al-ulā; allāʾī dan allātī untuk perempuan. Ibn Hishām memasukkannya ke dalam isim makrifat.",
    "Three relatives serve for all of them: man, mā and ayy, “with the sense of all of them”, as Ibn Hishām says. The same word serves for one or many, masculine or feminine. Lesson 17 met mā and man asking; here they join a sentence instead.":
        "Tiga isim maushul berlaku untuk semuanya: man, mā, dan ayy, “dengan makna mencakup semuanya”, sebagaimana dikatakan Ibn Hishām. Kata yang sama digunakan untuk tunggal maupun jamak, mudzakkar maupun muannats. Dalam Pelajaran 17 kita telah menjumpai mā dan man untuk bertanya; di sini keduanya menghubungkan sebuah kalimat.",
    "Anʿamta: the ṣila begins, a verb and its doer telling something about alladhīna.":
        "Anʿamta: ṣila dimulai, berupa fiil dan pelakunya yang menyampaikan sesuatu tentang alladhīna.",
    "The past verb":
        "Fiil lampau",
    "Know a past verb by its meaning and its sign, and read what its end is built on: fatḥa, ḍamma before -ū, or sukūn before a doer's -tu, -ta or -nā.":
        "Kenali fiil lampau dari makna dan tandanya, lalu baca akhirnya mabnī atas apa: fatḥa, ḍamma sebelum -ū, atau sukūn sebelum -tu, -ta, atau -nā pelaku.",
    "What is each highlighted past verb built on: fatḥa, ḍamma or sukūn?":
        "Setiap fiil lampau yang disorot mabnī atas apa: fatḥa, ḍamma, atau sukūn?",
    "Much of the Qurʾān tells what was done, and it tells it with the past verb: khalaqa, “He created”, in the first āyāt revealed, and āmanū wa-ʿamilū l-ṣāliḥāti, “those who believed and did good deeds”, in al-ʿAṣr and many times after. Once you can see a past verb and the doer joined to its end, you can tell who did what in āyāt you already recite.":
        "Banyak bagian Al-Qurʾān menceritakan apa yang telah terjadi, dan menceritakannya dengan fiil lampau: khalaqa, “Dia telah menciptakan”, dalam āyāt yang pertama turun, dan āmanū wa-ʿamilū l-ṣāliḥāti, “orang-orang yang beriman dan beramal saleh”, dalam al-ʿAṣr dan berkali-kali sesudahnya. Begitu Anda bisa melihat fiil lampau dan pelaku yang tersambung di ujungnya, Anda bisa tahu siapa melakukan apa dalam āyāt yang sudah biasa Anda baca.",
    "How to read a past verb's end":
        "Cara membaca akhir fiil lampau",
    "Is it a past verb? It tells of something already done, and it would take a silent -t for a woman.":
        "Apakah ini fiil lampau? Ia menceritakan sesuatu yang sudah dilakukan, dan bisa menerima -t tanpa harakat untuk perempuan.",
    "Take off a fa- or wa- in front. Find the verb's last root letter, before anything joined after it.":
        "Lepaskan fa- atau wa- di depannya. Temukan huruf akar terakhir fiil itu, sebelum apa pun yang tersambung sesudahnya.",
    "Look at what is joined after it. -ū: that letter takes ḍamma. A doer's -tu, -ta, -nā, -tum or -na: sukūn. Anything else, or nothing: fatḥa.":
        "Lihat apa yang tersambung sesudahnya. -ū: huruf itu berharakat ḍamma. -tu, -ta, -nā, -tum, atau -na pelaku: sukūn. Selain itu, atau tidak ada apa-apa: fatḥa.",
    "A pronoun for the one it was done to, like -hu or -hum, does not change it: aṭʿamahum keeps its fatḥa.":
        "Kata ganti untuk yang dikenai perbuatan, seperti -hu atau -hum, tidak mengubahnya: aṭʿamahum tetap dengan fatḥa-nya.",
    "The past verb tells of an event in a time before you speak of it, and it takes a silent -t when its doer is female.":
        "Fiil lampau menceritakan peristiwa pada waktu sebelum Anda menyebutnya, dan ia menerima -t tanpa harakat bila pelakunya perempuan.",
    "It is mabnī, built on fatḥa; before -ū it takes ḍamma, and before a doer's -tu, -ta or -nā it takes sukūn.":
        "Ia mabnī atas fatḥa; sebelum -ū ia berharakat ḍamma, dan sebelum -tu, -ta, atau -nā pelaku ia berharakat sukūn.",
    "Built for its doer, it opens with fatḥa; when the doer is not named, it opens with ḍamma.":
        "Bila dibentuk untuk pelakunya, huruf pertamanya berharakat fatḥa; bila pelakunya tidak disebut, huruf pertamanya berharakat ḍamma.",
    "A verb for a time before now":
        "Fiil untuk waktu sebelum sekarang",
    "A [[fil|verb]] tells of an event and a time. Al-Jurjānī defines the [[madi|past verb]] by its time: it points to a time before the time you tell of it. Khalaqa, “He created”, and faʿala, “He did”, are past. Naʿbudu, “we worship”, is not: it is the present verb, for now and what is to come, and it has its own lesson.":
        "[[fil|Fiil]] menceritakan suatu peristiwa beserta waktunya. Al-Jurjānī mendefinisikan [[madi|fiil lampau]] dari waktunya: ia menunjuk waktu sebelum saat Anda menceritakannya. Khalaqa, “Dia telah menciptakan”, dan faʿala, “Dia telah berbuat”, adalah fiil lampau. Naʿbudu, “kami menyembah”, bukan: itu fiil sekarang, untuk sekarang dan yang akan datang, dan punya pelajaran sendiri.",
    "Khalaqa l-insāna min ʿalaqin, “He created man from a clinging clot”: khalaqa, past.":
        "Khalaqa l-insāna min ʿalaqin, “Dia telah menciptakan manusia dari segumpal darah yang melekat”: khalaqa, fiil lampau.",
    "A-lam tara kayfa faʿala rabbuka, “have you not seen how your Lord dealt”: faʿala, past.":
        "A-lam tara kayfa faʿala rabbuka, “tidakkah engkau melihat bagaimana Tuhanmu telah bertindak”: faʿala, fiil lampau.",
    "Iyyāka naʿbudu, “You alone we worship”: naʿbudu, present, not past.":
        "Iyyāka naʿbudu, “hanya kepada-Mu kami menyembah”: naʿbudu, fiil sekarang, bukan fiil lampau.",
    "Its sign: a silent -t":
        "Tandanya: -t tanpa harakat",
    "Ibn Hishām gives the past verb a sign you met in lesson 1: it takes the -t of the feminine, with no vowel on it, when its doer is female. Tabbat yadā abī lahabin, “perish the hands of Abū Lahab”: yad, “hand”, is feminine, so the verb takes -t. This -t is a sign, not a pronoun; the doer still comes after it.":
        "Ibn Hishām memberi fiil lampau sebuah tanda yang sudah Anda temui di pelajaran 1: ia menerima -t muannats tanpa harakat bila pelakunya perempuan. Tabbat yadā abī lahabin, “binasalah kedua tangan Abū Lahab”: yad, “tangan”, adalah muannats, maka fiilnya menerima -t. -t ini hanya tanda, bukan kata ganti; pelakunya tetap datang sesudahnya.",
    "Tabbat, “perish”: its doer, yadā, “the two hands”, is feminine.":
        "Tabbat, “binasalah”: pelakunya, yadā, “kedua tangan”, adalah muannats.",
    "Fa-ammā man thaqulat mawāzīnuhu, “as for him whose scales are heavy”: thaqulat, its doer mawāzīn, “scales”.":
        "Fa-ammā man thaqulat mawāzīnuhu, “adapun orang yang berat timbangannya”: thaqulat, pelakunya mawāzīn, “timbangan”.",
    "Built on fatḥa":
        "Mabnī atas fatḥa",
    "The past verb is [[mabni]]: its end does not change with the words around it. Al-Jurjānī says it is built on fatḥa, like faʿala, unless the pronoun of a group of men is joined to it. So khalaqa ends in -a, and keeps it when something else is joined after: the -t of a woman in tabbat, or a pronoun for the one it was done to, as in aṭʿamahum, “He fed them”.":
        "Fiil lampau itu [[mabni]]: akhirnya tidak berubah karena kata-kata di sekitarnya. Al-Jurjānī berkata ia mabnī atas fatḥa, seperti faʿala, kecuali bila kata ganti untuk sekelompok laki-laki tersambung padanya. Jadi khalaqa berakhir dengan -a, dan tetap begitu bila ada yang lain tersambung sesudahnya: -t perempuan pada tabbat, atau kata ganti untuk yang dikenai perbuatan, seperti pada aṭʿamahum, “Dia memberi mereka makan”.",
    "Khalaqa, “He created”: fatḥa on the qāf.":
        "Khalaqa, “Dia telah menciptakan”: fatḥa pada qāf.",
    "Tabbat: fatḥa on the bāʾ, then the silent -t.":
        "Tabbat: fatḥa pada bāʾ, lalu -t tanpa harakat.",
    "Alladhī aṭʿamahum min jūʿin, “who fed them against hunger”: -hum is who was fed, and the fatḥa stays.":
        "Alladhī aṭʿamahum min jūʿin, “yang memberi mereka makan saat lapar”: -hum adalah yang diberi makan, dan fatḥa-nya tetap.",
    "Ḍamma before -ū, sukūn before -tu":
        "Ḍamma sebelum -ū, sukūn sebelum -tu",
    "Joined to -ū, the wāw of a group of men, the end takes ḍamma: ḍarabū, “they struck”. Joined to a doer's pronoun that carries a vowel, -tu, -ta, -nā, -tum or -na, it falls silent, with sukūn: ḍarabtu, “I struck”, ḍarabna, “they (women) struck”. Ibn Hishām says the same, and names the second kind the moving pronoun of rafʿ, because the doer is in rafʿ.":
        "Bila tersambung dengan -ū, yaitu wāw sekelompok laki-laki, akhirnya berharakat ḍamma: ḍarabū, “mereka telah memukul”. Bila tersambung dengan kata ganti pelaku yang berharakat, -tu, -ta, -nā, -tum, atau -na, akhirnya mati, dengan sukūn: ḍarabtu, “saya telah memukul”, ḍarabna, “mereka (perempuan) telah memukul”. Ibn Hishām berkata sama, dan menamai jenis kedua itu kata ganti rafʿ yang berharakat, karena pelaku berada dalam keadaan rafʿ.",
    "A verb whose last root letter is wāw or yāʾ, like hadā, “He guided”, ends in a long ā, and its fatḥa cannot be seen. Those verbs have their own lesson, so the practice leaves them out.":
        "Fiil yang huruf akar terakhirnya wāw atau yāʾ, seperti hadā, “Dia telah memberi petunjuk”, berakhir dengan ā panjang, dan fatḥa-nya tidak terlihat. Fiil seperti itu punya pelajaran sendiri, jadi latihan ini tidak memasukkannya.",
    "Illā lladhīna āmanū, “except those who believed”: ḍamma on the nūn, before -ū.":
        "Illā lladhīna āmanū, “kecuali orang-orang yang beriman”: ḍamma pada nūn, sebelum -ū.",
    "Anʿamta ʿalayhim, “You have blessed”: sukūn on the mīm, before -ta, “You”.":
        "Anʿamta ʿalayhim, “Engkau telah beri nikmat”: sukūn pada mīm, sebelum -ta, “Engkau”.",
    "Innā anzalnāhu, “We sent it down”: sukūn on the lām before -nā, “We”; -hu after it is what was sent down.":
        "Innā anzalnāhu, “Kami telah menurunkannya”: sukūn pada lām sebelum -nā, “Kami”; -hu sesudahnya adalah yang diturunkan.",
    "Laqad khalaqnā l-insāna, “We created man”: khalaqnā. Here the books differ. Ibn Ājurrūm says only that the past verb always ends in -a; al-Jurjānī and Ibn Hishām name these two exceptions. The practice follows them, because the Qurʾān's spelling shows the ḍamma and the sukūn.":
        "Laqad khalaqnā l-insāna, “Kami telah menciptakan manusia”: khalaqnā. Di sini kitab-kitab berbeda. Ibn Ājurrūm hanya berkata fiil lampau selalu berakhir dengan -a; al-Jurjānī dan Ibn Hishām menyebut dua pengecualian ini. Latihan ini mengikuti mereka, karena ejaan Al-Qurʾān memperlihatkan ḍamma dan sukūn itu.",
    "Built for its doer":
        "Dibentuk untuk pelakunya",
    "Every verb in this lesson is active: built for its doer, the one who did it. Al-Jurjānī's mark for this is the first letter, open with fatḥa, as in kharaja, “he went out”, and khalaqa. Ibn Ājurrūm describes the other kind, whose doer is not named: its first letter takes ḍamma, as in kutiba, “it was prescribed”. That is the passive, and it has its own lesson.":
        "Setiap fiil dalam pelajaran ini aktif: dibentuk untuk pelakunya, yaitu yang melakukannya. Tandanya menurut al-Jurjānī adalah huruf pertama yang berharakat fatḥa, seperti kharaja, “dia telah keluar”, dan khalaqa. Ibn Ājurrūm menjelaskan jenis yang lain, yang pelakunya tidak disebut: huruf pertamanya berharakat ḍamma, seperti kutiba, “telah diwajibkan”. Itulah fiil pasif, dan ia punya pelajaran sendiri.",
    "Khalaqa: fatḥa on the khāʾ. Who created is known: rabbika, “your Lord”, in the āya before.":
        "Khalaqa: fatḥa pada khāʾ. Yang menciptakan sudah diketahui: rabbika, “Tuhanmu”, pada āya sebelumnya.",
    "Kutiba ʿalaykumu l-ṣiyāmu, “fasting is prescribed for you”: ḍamma on the kāf, and who prescribed it is not said.":
        "Kutiba ʿalaykumu l-ṣiyāmu, “diwajibkan atas kalian berpuasa”: ḍamma pada kāf, dan siapa yang mewajibkannya tidak disebut.",
    "Fatḥa: nothing joined to it changes its end.":
        "Fatḥa: tidak ada yang tersambung padanya yang mengubah akhirnya.",
    "Ḍamma: the -ū of a group of men is joined to it.":
        "Ḍamma: -ū sekelompok laki-laki tersambung padanya.",
    "Sukūn: a doer's pronoun with a vowel, like -tu, -ta or -nā, is joined to it.":
        "Sukūn: kata ganti pelaku yang berharakat, seperti -tu, -ta, atau -nā, tersambung padanya.",
    "The doer of the past verb, and its negation":
        "Pelaku fiil lampau, dan penafiannya",
    "Find the doer of a past verb, whether it is named after the verb, joined to its end or hidden in it; say whose it is; and read a past made negative by mā or by lam.":
        "Temukan pelaku fiil lampau, baik disebut sesudah fiil, tersambung di ujungnya, maupun tersembunyi di dalamnya; sebutkan siapa dia; dan baca fiil lampau yang dinafikan dengan mā atau lam.",
    "Whose is the doer of each highlighted past verb: the speaker, the one spoken to, or someone absent?":
        "Siapa pelaku setiap fiil lampau yang disorot: pembicara, yang diajak bicara, atau yang tidak hadir?",
    "Anʿamta in al-Fātiḥa, ʿabadtum in al-Kāfirūn, aʿṭaynāka in al-Kawthar: in each, who did it is in the last letters of the verb itself. Read them and you know whether God, the Prophet or the listener is meant, before any other word of the āya. And mā aghnā ʿanhu māluhu in al-Masad shows how the same verb is denied.":
        "Anʿamta dalam al-Fātiḥa, ʿabadtum dalam al-Kāfirūn, aʿṭaynāka dalam al-Kawthar: pada masing-masing, siapa yang melakukannya ada di huruf-huruf terakhir fiil itu sendiri. Baca huruf-huruf itu dan Anda tahu apakah yang dimaksud Allah, Nabi, atau pendengar, sebelum kata lain dalam āya itu. Dan mā aghnā ʿanhu māluhu dalam al-Masad menunjukkan bagaimana fiil yang sama dinafikan.",
    "How to find a past verb's doer":
        "Cara menemukan pelaku fiil lampau",
    "Find the past verb, and set aside a fa-, wa- or mā in front of it.":
        "Temukan fiil lampau, dan sisihkan fa-, wa-, atau mā di depannya.",
    "Look at its end. -tu or -nā after a silent letter: the speaker. -ta, -ti, -tumā, -tum or -tunna: the one spoken to.":
        "Lihat ujungnya. -tu atau -nā sesudah huruf yang mati: pembicara. -ta, -ti, -tumā, -tum, atau -tunna: yang diajak bicara.",
    "-ū, -ā or -na: someone absent, joined to the verb.":
        "-ū, -ā, atau -na: yang tidak hadir, tersambung pada fiil.",
    "Nothing joined? Look after the verb for a noun in rafʿ: that is the doer. If there is none, the doer is hidden in the verb, “he” or “she”.":
        "Tidak ada yang tersambung? Cari isim dalam keadaan rafʿ sesudah fiil: itulah pelakunya. Bila tidak ada, pelakunya tersembunyi di dalam fiil, “dia” laki-laki atau perempuan.",
    "The doer is a noun in rafʿ whose verb comes before it, or a pronoun joined to the verb, or a pronoun hidden in it.":
        "Pelaku adalah isim dalam keadaan rafʿ yang fiilnya datang sebelumnya, atau kata ganti yang tersambung pada fiil, atau kata ganti yang tersembunyi di dalamnya.",
    "The joined doers say whose: -tu and -nā the speaker, -ta and its kin the one spoken to, -ū, -ā and -na someone absent.":
        "Pelaku yang tersambung menunjukkan siapa: -tu dan -nā pembicara, -ta dan saudara-saudaranya yang diajak bicara, -ū, -ā, dan -na yang tidak hadir.",
    "Before a named doer the verb stays single. Mā denies the past verb and leaves it as it is; lam puts the present verb in jazm and makes it past.":
        "Sebelum pelaku yang disebut, fiil tetap tunggal. Mā menafikan fiil lampau dan membiarkannya apa adanya; lam menjadikan fiil sekarang jazm dan membuatnya lampau.",
    "The doer":
        "Pelaku",
    "Ibn Ājurrūm defines the [[faail|doer]], the fāʿil: a noun in rafʿ whose verb is mentioned before it. Idhā jāʾa naṣru llāhi, “when the help of God comes”: jāʾa is the verb, naṣru the doer, in rafʿ with ḍamma. The verb comes first; the doer follows.":
        "Ibn Ājurrūm mendefinisikan [[faail|pelaku]], fāʿil: isim dalam keadaan rafʿ yang fiilnya disebut sebelumnya. Idhā jāʾa naṣru llāhi, “apabila telah datang pertolongan Allah”: jāʾa fiilnya, naṣru pelakunya, dalam keadaan rafʿ dengan ḍamma. Fiil datang dulu; pelaku mengikutinya.",
    "Naṣru llāhi, “the help of God”: the doer of jāʾa, in rafʿ.":
        "Naṣru llāhi, “pertolongan Allah”: pelaku jāʾa, dalam keadaan rafʿ.",
    "Kayfa faʿala rabbuka, “how your Lord dealt”: rabbu, the doer of faʿala.":
        "Kayfa faʿala rabbuka, “bagaimana Tuhanmu telah bertindak”: rabbu, pelaku faʿala.",
    "Twelve doers joined to the verb":
        "Dua belas pelaku yang tersambung pada fiil",
    "The doer can also be a pronoun, and then it is part of the verb. Ibn Ājurrūm lists twelve, all on ḍaraba, “he struck”. For the speaker: ḍarabtu, “I”, and ḍarabnā, “we”. For the one spoken to: ḍarabta to a man, ḍarabti to a woman, ḍarabtumā to two, ḍarabtum to men, ḍarabtunna to women. For someone absent: ḍaraba, “he”, ḍarabat, “she”, ḍarabā, “they two”, ḍarabū, “they”, men, and ḍarabna, “they”, women. Unvowelled, the first and third to fifth all look alike, ضربت; only the vowel tells them apart.":
        "Pelaku bisa juga berupa kata ganti, dan ketika itu ia menjadi bagian dari fiil. Ibn Ājurrūm mendaftar dua belas, semuanya pada ḍaraba, “dia telah memukul”. Untuk pembicara: ḍarabtu, “saya”, dan ḍarabnā, “kami”. Untuk yang diajak bicara: ḍarabta kepada seorang laki-laki, ḍarabti kepada seorang perempuan, ḍarabtumā kepada dua orang, ḍarabtum kepada laki-laki, ḍarabtunna kepada perempuan. Untuk yang tidak hadir: ḍaraba, “dia” laki-laki, ḍarabat, “dia” perempuan, ḍarabā, “mereka berdua”, ḍarabū, “mereka”, laki-laki, dan ḍarabna, “mereka”, perempuan. Tanpa harakat, yang pertama dan yang ketiga sampai kelima tampak sama, ضربت; hanya harakatnya yang membedakan.",
    "Yā laytanī qaddamtu, “if only I had sent ahead”: -tu, “I”.":
        "Yā laytanī qaddamtu, “alangkah baiknya sekiranya dahulu saya telah mengirim”: -tu, “saya”.",
    "Laqad khalaqnā l-insāna, “We created man”: -nā, “We”.":
        "Laqad khalaqnā l-insāna, “Kami telah menciptakan manusia”: -nā, “Kami”.",
    "Anʿamta ʿalayhim, “You have blessed”: -ta, “You”.":
        "Anʿamta ʿalayhim, “Engkau telah beri nikmat”: -ta, “Engkau”.",
    "Mā ʿabadtum, “what you worshipped”: -tum, “you”, men.":
        "Mā ʿabadtum, “apa yang kalian sembah”: -tum, “kalian”, laki-laki.",
    "Alladhīna āmanū, “those who believed”: -ū, “they”.":
        "Alladhīna āmanū, “orang-orang yang beriman”: -ū, “mereka”.",
    "The doer you cannot see":
        "Pelaku yang tidak terlihat",
    "In ḍaraba and ḍarabat nothing is written for the doer, yet Ibn Ājurrūm counts them among the twelve: the doer is there, unseen. Ibn Hishām calls such a pronoun [[mustatir]], hidden; his examples are present verbs, aqūmu and taqūmu. In Alladhī khalaqa, “who created”, the doer of khalaqa is hidden in it, “He”. A -t on the verb, as in tabbat, is only the sign of a feminine doer, not the doer.":
        "Pada ḍaraba dan ḍarabat tidak ada yang tertulis untuk pelaku, tetapi Ibn Ājurrūm memasukkannya ke dalam dua belas itu: pelakunya ada, hanya tidak terlihat. Ibn Hishām menyebut kata ganti seperti itu [[mustatir]], tersembunyi; contoh-contohnya fiil sekarang, aqūmu dan taqūmu. Pada Alladhī khalaqa, “yang telah menciptakan”, pelaku khalaqa tersembunyi di dalamnya, “Dia”. -t pada fiil, seperti pada tabbat, hanya tanda pelaku muannats, bukan pelakunya.",
    "Khalaqa l-insāna, “He created man”: the doer is hidden, “He”.":
        "Khalaqa l-insāna, “Dia telah menciptakan manusia”: pelakunya tersembunyi, “Dia”.",
    "Wa-mā kasaba, “and what he earned”: hidden, “he”, Abū Lahab.":
        "Wa-mā kasaba, “dan apa yang dia usahakan”: tersembunyi, “dia”, Abū Lahab.",
    "The verb stays single before its doer":
        "Fiil tetap tunggal sebelum pelakunya",
    "When the doer is named after the verb, the verb takes no sign of two or of many. Ibn Hishām: you say qāma rajulāni, “two men stood”, and qāma rijālun, “men stood”, as you say qāma rajulun. So qad aflaḥa l-muʾminūna, “the believers have succeeded”: many believers, one aflaḥa. The verb still takes the silent -t of lesson 20 for a feminine doer, and with a plural doer Ibn Hishām allows it or not.":
        "Bila pelaku disebut sesudah fiil, fiil tidak menerima tanda dua atau banyak. Kata Ibn Hishām: Anda mengatakan qāma rajulāni, “dua laki-laki berdiri”, dan qāma rijālun, “para laki-laki berdiri”, sebagaimana Anda mengatakan qāma rajulun. Maka qad aflaḥa l-muʾminūna, “sungguh beruntung orang-orang yang beriman”: orang berimannya banyak, aflaḥa-nya satu. Fiil tetap menerima -t tanpa harakat dari pelajaran 20 untuk pelaku muannats, dan untuk pelaku jamak Ibn Hishām membolehkan dipakai atau tidak.",
    "Qad aflaḥa l-muʾminūna: al-muʾminūna, plural, is the doer of a singular aflaḥa.":
        "Qad aflaḥa l-muʾminūna: al-muʾminūna, jamak, adalah pelaku dari aflaḥa yang tunggal.",
    "Qālati l-aʿrābu, “the Bedouin said”: a plural doer, and qālat takes the -t. This is Ibn Hishām's own example.":
        "Qālati l-aʿrābu, “orang-orang Arab Badui berkata”: pelakunya jamak, dan qālat menerima -t. Ini contoh Ibn Hishām sendiri.",
    "Denying the past: mā and lam":
        "Menafikan masa lampau: mā dan lam",
    "There are two ways to say something was not done. Mā before the past verb: mā aghnā ʿanhu māluhu, “his wealth did not avail him”. Ibn Hishām says that mā, before a verb, does not govern it, so the past verb is unchanged. Or [[lam]] before the present verb: it puts the verb in jazm and turns its time to the past. His example is from al-Ikhlāṣ: lam yalid wa-lam yūlad, “He did not beget, nor was He begotten”.":
        "Ada dua cara mengatakan sesuatu tidak dilakukan. Mā sebelum fiil lampau: mā aghnā ʿanhu māluhu, “tidaklah berguna baginya hartanya”. Ibn Hishām berkata mā, bila sebelum fiil, tidak mengubahnya, maka fiil lampau tetap seperti semula. Atau [[lam]] sebelum fiil sekarang: ia menjadikan fiil itu jazm dan mengubah waktunya ke masa lampau. Contohnya dari al-Ikhlāṣ: lam yalid wa-lam yūlad, “Dia tidak beranak dan tidak pula diperanakkan”.",
    "Mā aghnā ʿanhu māluhu: mā denies, and aghnā keeps its form.":
        "Mā aghnā ʿanhu māluhu: mā menafikan, dan aghnā tetap pada bentuknya.",
    "Māluhu, “his wealth”: in rafʿ, the doer of aghnā, with ʿanhu, “him”, between them.":
        "Māluhu, “hartanya”: dalam keadaan rafʿ, pelaku aghnā, dengan ʿanhu, “baginya”, di antara keduanya.",
    "Lam yalid, “He did not beget”: a present verb in jazm after lam, telling of the past.":
        "Lam yalid, “Dia tidak beranak”: fiil sekarang dalam keadaan jazm sesudah lam, menceritakan masa lampau.",
    "the doer":
        "pelaku",
    "The noun in rafʿ whose verb comes before it: naṣru in jāʾa naṣru llāhi. It may be a pronoun joined to the verb, -tu, -nā, -ū, or hidden in it.":
        "Isim dalam keadaan rafʿ yang fiilnya datang sebelumnya: naṣru pada jāʾa naṣru llāhi. Ia bisa berupa kata ganti yang tersambung pada fiil, -tu, -nā, -ū, atau tersembunyi di dalamnya.",
    "not (of the past)":
        "tidak (untuk masa lampau)",
    "A particle that puts the present verb in jazm and turns its time to the past: lam yalid, “He did not beget”.":
        "Huruf yang menjadikan fiil sekarang jazm dan mengubah waktunya ke masa lampau: lam yalid, “Dia tidak beranak”.",
    "Speaker: -tu, “I”, or -nā, “we”, is joined to it.":
        "Pembicara: -tu, “saya”, atau -nā, “kami”, tersambung padanya.",
    "Spoken to: -ta, -ti, -tum, -tumā or -tunna, “you”, is joined to it.":
        "Yang diajak bicara: -ta, -ti, -tum, -tumā, atau -tunna, “engkau” atau “kalian”, tersambung padanya.",
    "Absent: the doer is -ū, -ā or -na, or a noun named after it, or hidden in the verb.":
        "Tidak hadir: pelakunya -ū, -ā, atau -na, atau isim yang disebut sesudahnya, atau tersembunyi di dalam fiil.",
    "The verbal sentence":
        "Jumlah fi'liyyah",
    "Tell a verbal sentence from a nominal one by its first word, and say whether a noun in rafʿ is the doer of a verb or the mubtadaʾ of its sentence.":
        "Bedakan jumlah fi'liyyah dari jumlah ismiyyah lewat kata pertamanya, dan tentukan apakah isim dalam keadaan rafʿ adalah pelaku sebuah fiil atau mubtadaʾ kalimatnya.",
    "Is each highlighted noun in rafʿ the doer of a verb, or the mubtadaʾ of its sentence?":
        "Apakah setiap isim dalam keadaan rafʿ yang disorot itu pelaku sebuah fiil, atau mubtadaʾ kalimatnya?",
    "Idhā jāʾa naṣru llāhi in al-Naṣr opens with its verb; al-raḥmānu, then ʿallama l-qurʾāna, in al-Raḥmān opens with a noun. Both hold a verb and a noun in rafʿ, yet they are two kinds of sentence, and the noun does a different job in each. Seeing which is the first step in reading any āya that has a verb in it.":
        "Idhā jāʾa naṣru llāhi dalam al-Naṣr dimulai dengan fiilnya; al-raḥmānu, lalu ʿallama l-qurʾāna, dalam al-Raḥmān dimulai dengan isim. Keduanya memuat fiil dan isim dalam keadaan rafʿ, tetapi keduanya dua jenis kalimat, dan isimnya punya tugas yang berbeda di masing-masing. Mengenali jenisnya adalah langkah pertama membaca āya apa pun yang ada fiilnya.",
    "How to tell the doer from the mubtadaʾ":
        "Cara membedakan pelaku dari mubtadaʾ",
    "Find the head of the sentence: look past a particle such as qad, lam, fa- or wa- to the first verb or noun.":
        "Temukan awal kalimat: lewati huruf seperti qad, lam, fa-, atau wa- sampai fiil atau isim yang pertama.",
    "A verb at the head: the sentence is verbal. Its doer is the noun in rafʿ after it, or a pronoun joined to it or hidden in it.":
        "Fiil di awal: kalimatnya jumlah fi'liyyah. Pelakunya isim dalam keadaan rafʿ sesudahnya, atau kata ganti yang tersambung padanya atau tersembunyi di dalamnya.",
    "A noun in rafʿ at the head: the sentence is nominal, and that noun is the mubtadaʾ, even if a verb comes after it.":
        "Isim dalam keadaan rafʿ di awal: kalimatnya jumlah ismiyyah, dan isim itu mubtadaʾ, walaupun sesudahnya ada fiil.",
    "A noun in rafʿ further on: read the endings, since a doer can follow the one the verb acts on.":
        "Isim dalam keadaan rafʿ lebih ke belakang: baca harakat akhirnya, karena pelaku bisa datang sesudah yang dikenai fiil.",
    "A sentence is named by its head: verbal if a verb, nominal if a noun. A particle in front does not count.":
        "Kalimat dinamai menurut awalnya: jumlah fi'liyyah bila fiil, jumlah ismiyyah bila isim. Huruf di depannya tidak dihitung.",
    "In a verbal sentence the doer comes after its verb, usually straight after, or is joined to it or hidden in it.":
        "Dalam jumlah fi'liyyah, pelaku datang sesudah fiilnya, biasanya langsung sesudahnya, atau tersambung padanya atau tersembunyi di dalamnya.",
    "A noun in rafʿ at the head is the mubtadaʾ, even when a verb follows: the doer never comes before its verb.":
        "Isim dalam keadaan rafʿ di awal adalah mubtadaʾ, walaupun ada fiil sesudahnya: pelaku tidak pernah datang sebelum fiilnya.",
    "Named by its first word":
        "Dinamai menurut kata pertamanya",
    "Ibn Hishām names a sentence by the word at its head. If it is a verb, the sentence is [[jumla_filiyya|verbal]]: qāma zaydun, “Zayd stood”. If it is a noun, it is [[jumla_ismiyya|nominal]], like zaydun qāʾimun, “Zayd is standing”, the sentence of lesson 10.":
        "Ibn Hishām menamai kalimat menurut kata di awalnya. Bila kata itu fiil, kalimatnya [[jumla_filiyya|jumlah fi'liyyah]]: qāma zaydun, “Zayd telah berdiri”. Bila isim, kalimatnya [[jumla_ismiyya|jumlah ismiyyah]], seperti zaydun qāʾimun, “Zayd sedang berdiri”, kalimat dari pelajaran 10.",
    "Tabbat yadā abī lahabin wa-tabba: its head is the verb tabbat. A verbal sentence.":
        "Tabbat yadā abī lahabin wa-tabba: awalnya fiil tabbat. Jumlah fi'liyyah.",
    "Allāhu l-ṣamadu, “God, the Eternal”: two nouns, no verb. A nominal sentence.":
        "Allāhu l-ṣamadu, “Allah Yang Maha Kekal”: dua isim, tanpa fiil. Jumlah ismiyyah.",
    "The verb, then its doer":
        "Fiil, lalu pelakunya",
    "In a verbal sentence the verb comes first and its doer after it. Ibn Ājurrūm's first example of a named doer is the same qāma zaydun: the verb, then zaydun in rafʿ. When the doer is a pronoun, joined or hidden as in lesson 21, the verb carries its own doer: khalaqa, “He created”.":
        "Dalam jumlah fi'liyyah, fiil datang lebih dulu dan pelakunya sesudahnya. Contoh pertama Ibn Ājurrūm untuk pelaku yang disebut adalah qāma zaydun yang sama: fiil, lalu zaydun dalam keadaan rafʿ. Bila pelakunya kata ganti, tersambung atau tersembunyi seperti di pelajaran 21, fiil itu membawa pelakunya sendiri: khalaqa, “Dia telah menciptakan”.",
    "Idhā jāʾa naṣru llāhi, “when the help of God comes”: jāʾa, then its doer naṣru.":
        "Idhā jāʾa naṣru llāhi, “apabila telah datang pertolongan Allah”: jāʾa, lalu pelakunya naṣru.",
    "Wa-akhrajati l-arḍu athqālahā, “and the earth brings out its burdens”: al-arḍu, the doer of akhrajat.":
        "Wa-akhrajati l-arḍu athqālahā, “dan bumi mengeluarkan beban-beban beratnya”: al-arḍu, pelaku akhrajat.",
    "Wa-jāʾa rabbuka, “and your Lord comes”: rabbu, the doer of jāʾa.":
        "Wa-jāʾa rabbuka, “dan datanglah Tuhanmu”: rabbu, pelaku jāʾa.",
    "A particle in front does not count":
        "Huruf di depan tidak dihitung",
    "Ibn Hishām adds that a particle before the head does not count: qad qāma zaydun, “Zayd has stood”, is still a verbal sentence. Look past qad, lam, fa- or wa- to the first verb or noun.":
        "Ibn Hishām menambahkan bahwa huruf sebelum awal kalimat tidak dihitung: qad qāma zaydun, “Zayd sungguh telah berdiri”, tetap jumlah fi'liyyah. Lewati qad, lam, fa-, atau wa- sampai fiil atau isim yang pertama.",
    "Qad aflaḥa l-muʾminūna: qad is a particle, so the head is aflaḥa, and al-muʾminūna is its doer.":
        "Qad aflaḥa l-muʾminūna: qad adalah huruf, jadi awalnya aflaḥa, dan al-muʾminūna pelakunya.",
    "Wa-qāla l-insānu, “and man says”: past the wa-, the head is qāla; al-insānu is its doer.":
        "Wa-qāla l-insānu, “dan manusia berkata”: sesudah wa-, awalnya qāla; al-insānu pelakunya.",
    "A noun first: the sentence is nominal":
        "Isim lebih dulu: kalimatnya jumlah ismiyyah",
    "Ibn Hishām says the doer's verb never comes after it. So when a noun in rafʿ opens the sentence and a verb follows, the noun is not that verb's doer. In al-raḥmānu ʿallama l-qurʾāna, “the Most Merciful taught the Qurʾān”, al-raḥmānu is the [[mubtada]], as in lesson 10. ʿAllama has its own doer hidden in it, “He”, and the verb with its doer is the khabar.":
        "Ibn Hishām berkata fiil tidak pernah datang sesudah pelakunya. Jadi bila isim dalam keadaan rafʿ membuka kalimat lalu diikuti fiil, isim itu bukan pelaku fiil tersebut. Dalam al-raḥmānu ʿallama l-qurʾāna, “Yang Maha Pengasih telah mengajarkan Al-Qur'an”, al-raḥmānu adalah [[mubtada]], seperti di pelajaran 10. ʿAllama punya pelakunya sendiri yang tersembunyi di dalamnya, “Dia”, dan fiil bersama pelakunya itulah khabarnya.",
    "Al-raḥmānu: it opens the sentence, so it is the mubtadaʾ.":
        "Al-raḥmānu: ia membuka kalimat, jadi ia mubtadaʾ.",
    "ʿAllama l-qurʾāna: its doer is hidden, “He”. Ibn Ājurrūm counts a verb with its doer among the kinds of khabar.":
        "ʿAllama l-qurʾāna: pelakunya tersembunyi, “Dia”. Ibn Ājurrūm memasukkan fiil bersama pelakunya ke dalam jenis-jenis khabar.",
    "Al-raḥmānu ʿalā l-ʿarshi stawā, “the Most Merciful rose over the Throne”: again a noun first, then the verb.":
        "Al-raḥmānu ʿalā l-ʿarshi stawā, “Yang Maha Pengasih bersemayam di atas ʿArsy”: lagi-lagi isim lebih dulu, lalu fiil.",
    "The doer can come later":
        "Pelaku bisa datang belakangan",
    "The doer usually comes straight after its verb, but Ibn Hishām allows it to come after the one the verb acts on: wa-laqad jāʾa āla firʿawna l-nudhuru, “and the warnings came to the people of Pharaoh”. Āla is in naṣb, the one reached; al-nudhuru is in rafʿ, the doer. In wa-idhi btalā ibrāhīma rabbuhu, “and when his Lord tested Ibrāhīm”, he says the doer must come later. Read the endings, not only the order.":
        "Pelaku biasanya datang langsung sesudah fiilnya, tetapi Ibn Hishām membolehkannya datang sesudah yang dikenai fiil: wa-laqad jāʾa āla firʿawna l-nudhuru, “dan sungguh telah datang peringatan-peringatan kepada kaum Firʿaun”. Āla dalam keadaan naṣb, yang didatangi; al-nudhuru dalam keadaan rafʿ, pelakunya. Pada wa-idhi btalā ibrāhīma rabbuhu, “dan ketika Tuhannya menguji Ibrāhīm”, ia berkata pelakunya wajib datang belakangan. Baca harakat akhirnya, bukan urutannya saja.",
    "The practice asks only about a noun right after its verb or at the head of its sentence. A doer that comes later, like these two, is left out, and so is a noun after kāna or after a passive verb: both have their own lessons.":
        "Latihan ini hanya menanyakan isim yang tepat sesudah fiilnya atau di awal kalimatnya. Pelaku yang datang belakangan, seperti dua ini, tidak dimasukkan, begitu juga isim sesudah kāna atau sesudah fiil pasif: keduanya punya pelajaran sendiri.",
    "Al-nudhuru, “the warnings”: in rafʿ, the doer, after āla.":
        "Al-nudhuru, “peringatan-peringatan”: dalam keadaan rafʿ, pelakunya, sesudah āla.",
    "Ibrāhīma: in naṣb, the one tested.":
        "Ibrāhīma: dalam keadaan naṣb, yang diuji.",
    "Rabbuhu, “his Lord”: in rafʿ, the doer, after ibrāhīma.":
        "Rabbuhu, “Tuhannya”: dalam keadaan rafʿ, pelakunya, sesudah ibrāhīma.",
    "the verbal sentence":
        "jumlah fi'liyyah",
    "A sentence whose head is a verb: qāma zaydun, “Zayd stood”. A particle in front of it does not count.":
        "Kalimat yang awalnya fiil: qāma zaydun, “Zayd telah berdiri”. Huruf di depannya tidak dihitung.",
    "the nominal sentence":
        "jumlah ismiyyah",
    "A sentence whose head is a noun: zaydun qāʾimun, “Zayd is standing”.":
        "Kalimat yang awalnya isim: zaydun qāʾimun, “Zayd sedang berdiri”.",
    "Doer: it comes straight after its verb, and the verb has no doer written on it.":
        "Pelaku: ia datang tepat sesudah fiilnya, dan pada fiil itu tidak tertulis pelaku.",
    "Mubtadaʾ: it opens the sentence. A doer never comes before its verb.":
        "Mubtadaʾ: ia membuka kalimat. Pelaku tidak pernah datang sebelum fiilnya.",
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
    "Four written words and a complete sense: praise belongs to God, Lord of the worlds.":
        "Empat perkataan bertulis dan satu makna yang lengkap: segala puji bagi Allah, Tuhan sekalian alam.",
    "A word is not yet speech":
        "Satu perkataan belum lagi kalam",
    "Al-ḥamdu, “the praise”, on its own: a word, not yet a sentence.":
        "Al-ḥamdu, “pujian”, secara bersendirian: satu perkataan, belum lagi ayat.",
    "Three kinds, and no fourth":
        "Tiga jenis, tiada yang keempat",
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
    "Li-, “for”, written onto Allāh: li-llāhi.":
        "Li-, “bagi”, ditulis bersambung pada Allāh: li-llāhi.",
    "ʿAlā, “upon”, here with the pronoun -him attached.":
        "ʿAlā, “atas”, di sini dengan kata ganti -him yang bersambung.",
    "The particles of oath":
        "Huruf-huruf sumpah",
    "How to recognise a verb":
        "Cara mengenal pasti fiil",
    "The verb has four signs of its own: [[qad]]; the [[sin|sa-]] and [[sawfa]] of the future; and the [[ta_tanith]]. A sign shows that a word is a verb, but its absence shows nothing: none of al-Fātiḥa's verbs carries one. The test is whether the word would take one: you can say sa-naʿbudu, “we will worship”, or qad anʿama, “He has blessed”. The command is the exception to this test, as the third example shows.":
        "Fiil mempunyai empat tanda khusus: [[qad]]; [[sin|sa-]] dan [[sawfa]] bagi masa hadapan; serta [[ta_tanith]]. Tanda menunjukkan bahawa sesuatu perkataan itu fiil, tetapi ketiadaannya tidak menunjukkan apa-apa: tiada satu pun fiil dalam al-Fātiḥa yang membawanya. Ujiannya ialah sama ada perkataan itu boleh menerimanya: anda boleh berkata sa-naʿbudu, “kami akan menyembah”, atau qad anʿama, “Dia telah memberi nikmat”. Perintah ialah pengecualian bagi ujian ini, seperti yang ditunjukkan oleh contoh ketiga.",
    "Naʿbudu, “we worship”: it would take sa- or qad.":
        "Naʿbudu, “kami menyembah”: ia boleh menerima sa- atau qad.",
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
    "Read a word's state from its sign, including the signs that are letters, and the signs that cannot be heard.":
        "Membaca keadaan sesuatu perkataan daripada tandanya, termasuk tanda yang berupa huruf dan tanda yang tidak dapat didengar.",
    "Which state is each highlighted word in? Read the sign, not only the last vowel.":
        "Dalam keadaan manakah setiap perkataan yang diserlahkan? Baca tandanya, bukan hanya baris terakhir.",
    "Rafʿ: ḍamma, and three letters":
        "Rafʿ: ḍamma, dan tiga huruf",
    "Rafʿ has four signs: ḍamma, wāw, alif and nūn. Ḍamma is the usual one: on a single noun, a [[jam_taksir|broken plural]], a [[jam_muannath|sound feminine plural]], and a present verb with nothing joined to its end. The three letters take its place in words built another way.":
        "Rafʿ mempunyai empat tanda: ḍamma, wāw, alif dan nūn. Ḍamma ialah tanda yang biasa: pada isim tunggal, [[jam_taksir|jamak taksir]], [[jam_muannath|jamak muannas salim]], dan fiil kini yang tiada apa-apa bersambung di hujungnya. Tiga huruf itu menggantikannya pada perkataan yang dibina dengan cara lain.",
    "Aʿbudu, “I worship”: a present verb with nothing joined to its end, so ḍamma.":
        "Aʿbudu, “aku menyembah”: fiil kini yang tiada apa-apa bersambung di hujungnya, jadi ḍamma.",
    "Ḥablun, “a rope”: a single noun, with tanwīn on its ḍamma.":
        "Ḥablun, “seutas tali”: isim tunggal, dengan tanwīn pada ḍammanya.",
    "The wāw":
        "Wāw",
    "The wāw shows rafʿ in two places: the [[jam_mudhakkar|sound masculine plural]], which ends in -ūna, and the [[asma_khamsa|five nouns]], which Ibn Ājurrūm lists as abūka, akhūka, ḥamūka, fūka and dhū māl.":
        "Wāw menunjukkan rafʿ di dua tempat: [[jam_mudhakkar|jamak muzakkar salim]], yang berakhir dengan -ūna, dan [[asma_khamsa|isim yang lima]], yang disenaraikan oleh Ibn Ājurrūm sebagai abūka, akhūka, ḥamūka, fūka dan dhū māl.",
    "Al-kāfirūna, “the disbelievers”: the wāw of -ūna is the sign. The -na after it is not.":
        "Al-kāfirūna, “orang-orang kafir”: wāw pada -ūna ialah tandanya. -na selepasnya bukan tanda.",
    "ʿĀbidun, “a worshipper”: one, so ḍamma.":
        "ʿĀbidun, “seorang penyembah”: seorang, jadi ḍamma.",
    "ʿĀbidūna, “worshippers”: many, so the wāw. The same word, the same state, a different sign.":
        "ʿĀbidūna, “para penyembah”: ramai, jadi wāw. Perkataan yang sama, keadaan yang sama, tanda yang berbeza.",
    "The alif":
        "Alif",
    "The alif shows rafʿ in the [[muthanna|dual]], and only there.":
        "Alif menunjukkan rafʿ pada [[muthanna|muthanna]], dan hanya di situ.",
    "Yadā, “the two hands”: a dual, its rafʿ shown by the alif.":
        "Yadā, “dua tangan”: muthanna, rafʿnya ditunjukkan oleh alif.",
    "The nūn":
        "Nūn",
    "The nūn shows rafʿ on a present verb with a subject pronoun joined to it: of two, of many, or of a woman spoken to. These are the [[afal_khamsa|five verbs]].":
        "Nūn menunjukkan rafʿ pada fiil kini yang bersambung dengan kata ganti pelaku: bagi dua orang, ramai orang, atau seorang perempuan yang diajak bercakap. Inilah [[afal_khamsa|fiil yang lima]].",
    "Taʿbudūna, “you worship”, said to many: the -ū- is the subject, and the nūn after it is the sign of rafʿ. Aʿbudu, “I worship”, in the same āya, shows the same state by ḍamma.":
        "Taʿbudūna, “kamu menyembah”, kepada ramai orang: -ū- ialah pelakunya, dan nūn selepasnya ialah tanda rafʿ. Aʿbudu, “aku menyembah”, dalam āya yang sama, menunjukkan keadaan yang sama dengan ḍamma.",
    "Naṣb, and a kasra in the place of fatḥa":
        "Naṣb, dan kasra menggantikan fatḥa",
    "Naṣb has five signs: fatḥa; alif, for the five nouns, as in Ibn Ājurrūm's raʾaytu abāka, “I saw your father”; kasra; yāʾ, for the dual and the plural; and dropping the nūn of the five verbs. The kasra is the trap: it shows naṣb on a sound feminine plural, which never takes fatḥa.":
        "Naṣb mempunyai lima tanda: fatḥa; alif, bagi isim yang lima, seperti contoh Ibn Ājurrūm raʾaytu abāka, “aku melihat bapamu”; kasra; yāʾ, bagi muthanna dan jamak; dan membuang nūn fiil yang lima. Kasra ialah perangkapnya: ia menunjukkan naṣb pada jamak muannas salim, yang tidak sekali-kali menerima fatḥa.",
    "Al-insāna, “man”: fatḥa, the usual sign.":
        "Al-insāna, “manusia”: fatḥa, tanda yang biasa.",
    "Al-ṣāliḥāti, “righteous deeds”: in naṣb, yet ending in -i. A sound feminine plural shows naṣb by kasra.":
        "Al-ṣāliḥāti, “amal soleh”: dalam naṣb, namun berakhir dengan -i. Jamak muannas salim menunjukkan naṣb dengan kasra.",
    "Khafḍ: kasra, yāʾ and fatḥa":
        "Khafḍ: kasra, yāʾ dan fatḥa",
    "Khafḍ has three signs: kasra; yāʾ, for the five nouns, the dual and the plural; and fatḥa, on a [[mamnu|noun that takes no tanwīn]].":
        "Khafḍ mempunyai tiga tanda: kasra; yāʾ, bagi isim yang lima, muthanna dan jamak; dan fatḥa, pada [[mamnu|isim yang tidak menerima tanwīn]].",
    "Al-ʿālamīna, “the worlds”: khafḍ by the yāʾ of -īna. In rafʿ the same plural would end in -ūna, as al-kāfirūna does.":
        "Al-ʿālamīna, “sekalian alam”: khafḍ dengan yāʾ pada -īna. Dalam rafʿ, jamak yang sama akan berakhir dengan -ūna, seperti al-kāfirūna.",
    "Abī, “father of”: one of the five nouns, in khafḍ by its yāʾ.":
        "Abī, “bapa kepada”: salah satu isim yang lima, dalam khafḍ dengan yāʾnya.",
    "Jazm: sukūn, or a letter dropped":
        "Jazm: sukūn, atau huruf yang dibuang",
    "Jazm has two signs: sukūn, on a present verb whose last letter is sound; and dropping a letter, on one whose last letter is weak, and on the five verbs, which lose their nūn.":
        "Jazm mempunyai dua tanda: sukūn, pada fiil kini yang huruf akhirnya huruf sahih; dan membuang huruf, pada fiil yang huruf akhirnya huruf illat, serta pada fiil yang lima, yang kehilangan nūnnya.",
    "When the sign cannot be heard":
        "Apabila tanda tidak dapat didengar",
    "Lesson 2 said the change comes “audibly or by assumption”. These sūras have both kinds side by side.":
        "Pelajaran 2 menyebut perubahan itu berlaku “secara lafaz atau secara taqdir”. Kedua-duanya terdapat bersebelahan dalam sūra ini.",
    "Dīnukum, “your religion”: rafʿ, heard as ḍamma.":
        "Dīnukum, “agama kamu”: rafʿ, terdengar sebagai ḍamma.",
    "Dīni, “my religion”, in the same āya: the same state, yet it ends in -i. The “my”, not written here, takes the ending's place, and the ḍamma is there by assumption.":
        "Dīni, “agamaku”, dalam āya yang sama: keadaan yang sama, namun berakhir dengan -i. “-ku” yang tidak ditulis di sini mengambil tempat hujungnya, dan ḍamma itu ada secara taqdir.",
    "Sa-yaṣlā, “he will burn”: a present verb in rafʿ, but it ends in an alif, which cannot carry a ḍamma. Its sa- is a sign of the verb from lesson 1.":
        "Sa-yaṣlā, “dia akan terbakar”: fiil kini dalam rafʿ, tetapi berakhir dengan alif, yang tidak dapat menerima ḍamma. Sa-nya ialah tanda fiil daripada pelajaran 1.",
    "Gender: masculine and feminine":
        "Muzakkar dan muannas",
    "Tell a masculine noun from a feminine one, with or without a sign, and see the verb and the adjective follow it.":
        "Membezakan isim muzakkar daripada isim muannas, dengan atau tanpa tanda, dan melihat fiil serta sifat mengikutinya.",
    "Is each highlighted noun masculine or feminine? Some feminines have no sign.":
        "Adakah setiap isim yang diserlahkan itu muzakkar atau muannas? Sesetengah muannas tiada tanda.",
    "Two genders, and the signs of the feminine":
        "Dua jenis, dan tanda-tanda muannas",
    "Imraʾatu-hu, “his wife”: feminine, with the tāʾ, written open here because a pronoun follows.":
        "Imraʾatu-hu, “isterinya”: muannas, dengan tāʾ, ditulis terbuka di sini kerana diikuti kata ganti.",
    "Ḥammālata, “the carrier”: the tāʾ added to a masculine pattern, ḥammāl.":
        "Ḥammālata, “pembawa”: tāʾ ditambah pada bentuk muzakkar, ḥammāl.",
    "Al-ṣāliḥāti: a feminine plural in -āt.":
        "Al-ṣāliḥāti: jamak muannas dengan -āt.",
    "The sign is not the gender":
        "Tanda bukan jenisnya",
    "Nāran, “a fire”: feminine, with no sign at all.":
        "Nāran, “api”: muannas, tanpa sebarang tanda.",
    "Ḥablun, “a rope”: masculine, and no sign either.":
        "Ḥablun, “seutas tali”: muzakkar, dan juga tiada tanda.",
    "A feminine doer makes the verb feminine":
        "Pelaku muannas menjadikan fiilnya muannas",
    "When the doer is feminine, the verb before it takes a sign of the feminine: qāmat Hind, “Hind stood”, and ṭalaʿat al-shams, “the sun rose”. The sign is the -t with no vowel that lesson 1 called a sign of the verb.":
        "Apabila pelakunya muannas, fiil sebelumnya menerima tanda muannas: qāmat Hind, “Hind berdiri”, dan ṭalaʿat al-shams, “matahari terbit”. Tanda itu ialah -t tanpa baris yang disebut tanda fiil dalam pelajaran 1.",
    "Tabbat yadā, “perish the two hands”: yad, “hand”, is feminine, so its verb takes the -t.":
        "Tabbat yadā, “binasalah kedua tangan”: yad, “tangan”, ialah muannas, maka fiilnya menerima -t.",
    "Real and figurative feminine":
        "Muannas hakiki dan muannas majazi",
    "Qad jāʾat-kum mawʿiẓatun, “an admonition has come to you”: the -t, for a figurative feminine. Jāʾa, without it, would be right as well.":
        "Qad jāʾat-kum mawʿiẓatun, “telah datang kepadamu pengajaran”: -t itu bagi muannas majazi. Jāʾa, tanpanya, juga betul.",
    "Qālati l-aʿrābu, “the Bedouins said”: a broken plural of men, and the verb takes the -t.":
        "Qālati l-aʿrābu, “orang Arab Badwi berkata”: jamak taksir bagi lelaki, dan fiilnya menerima -t.",
    "The adjective follows its noun":
        "Sifat mengikut isimnya",
    "An adjective follows its noun in gender, as it follows it in state. A feminine noun takes a feminine adjective, even when the noun itself shows no sign.":
        "Sifat mengikut isimnya dalam jenis, sebagaimana ia mengikutnya dalam keadaan. Isim muannas menerima sifat muannas, walaupun isim itu sendiri tiada tanda.",
    "Nāran dhāta lahabin, “a fire of flame”: dhāta is the feminine of dhū, because nār is feminine.":
        "Nāran dhāta lahabin, “api yang bernyala-nyala”: dhāta ialah bentuk muannas bagi dhū, kerana nār muannas.",
    "Al-ṣirāṭa l-mustaqīma, “the straight path”: masculine after a masculine noun.":
        "Al-ṣirāṭa l-mustaqīma, “jalan yang lurus”: muzakkar selepas isim muzakkar.",
    "Word":
        "Kalimah",
    "Declension":
        "Iʿrāb",
    "Gender":
        "Muzakkar dan muannas",
    "is feminine":
        "ialah muannas",
    "is masculine":
        "ialah muzakkar",
    "Number":
        "Mufrad, muthanna dan jamak",
    "is singular":
        "ialah mufrad",
    "is dual":
        "ialah muthanna",
    "is plural":
        "ialah jamak",
    "Kind":
        "Makrifah dan nakirah",
    "is indefinite":
        "ialah nakirah",
    "is definite":
        "ialah makrifah",
    "Introduction to Compounds":
        "Pengenalan murakkab",
    "is a nominal sentence: it opens with a noun in rafʿ, and has no verb":
        "ialah jumlah ismiyyah: ia bermula dengan isim dalam rafʿ, dan tiada fiil",
    "Conjunctival Compound":
        "Murakkab atfi",
    "is joined by wa- to the word before, in the same state":
        "disambung dengan wa- kepada perkataan sebelumnya, dalam keadaan yang sama",
    "Adjectival Compound":
        "Murakkab tausifi",
    "is an adjective, following its noun's state":
        "ialah sifat, mengikut keadaan isim yang disifatinya",
    "Nominal Sentence":
        "Jumlah ismiyyah",
    "is in rafʿ (the nominative)":
        "berada dalam rafʿ",
    "Detached Nominal Pronouns":
        "Damir munfasil marfuk",
    "is a pronoun standing on its own":
        "ialah kata ganti yang berdiri sendiri",
    "Additive Compound":
        "Murakkab idafi",
    "is the second term of an annexation, in khafḍ":
        "ialah mudaf ilaih, dalam khafḍ",
    "Attached Genitive Pronouns":
        "Damir muttasil majrur",
    "carries a pronoun joined to it":
        "membawa kata ganti yang bersambung dengannya",
    "is called with yā":
        "diseru dengan yā",
    "Genitive Compound":
        "Jar dan majrur",
    "follows a particle of khafḍ":
        "datang selepas huruf khafḍ",
    "Demonstrative Compound":
        "Murakkab isyari",
    "is a demonstrative":
        "ialah isim isyarah",
    "Interrogative Pronouns":
        "Isim istifham, kata tanya",
    "is a word of asking":
        "ialah kata tanya",
    "Relative Pronouns":
        "Isim mausul",
    "is a relative noun":
        "ialah isim mausul",
    "Root Words and Patterns":
        "Akar kata dan wazan",
    "is on the pattern fāʿil":
        "mengikut wazan fāʿil",
    "is on the pattern faʿala":
        "mengikut wazan faʿala",
    "Past Tense, Active Voice":
        "Fiil madi maklum",
    "is a past verb":
        "ialah fiil lampau",
    "The Subject with the Past Tense, and Negation":
        "Pelaku bersama fiil madi, dan cara menafikan",
    "is a particle of negation":
        "ialah huruf nafi",
    "Verbal Sentence":
        "Jumlah fi'liyyah",
    "is a verbal sentence: it opens with its verb":
        "ialah jumlah fi'liyyah: ia bermula dengan fiilnya",
    "is the doer, in rafʿ after its verb":
        "ialah pelaku, dalam rafʿ selepas fiilnya",
    "Intransitive and Transitive Verbs":
        "Fiil lazim dan muta'addi",
    "is in naṣb (the accusative)":
        "berada dalam naṣb",
    "Phrases in the Verbal Sentence":
        "Murakkab dalam jumlah fi'liyyah",
    "Past Tense, Passive Voice":
        "Fiil madi majhul",
    "is a passive verb":
        "ialah fiil majhul",
    "Ditransitive Verbs":
        "Fiil yang menerima dua objek",
    "Imperfect Tense, Active Voice":
        "Fiil mudarik maklum",
    "is a present verb":
        "ialah fiil kini",
    "Future, Negative and Passive of the Imperfect":
        "Masa hadapan, penafian dan majhul fiil kini",
    "is made future by sa-":
        "dijadikan masa hadapan dengan sa-",
    "Groups of Triliteral Verbs":
        "Bab-bab fiil thulathi mujarrad",
    "Types of Past Tense":
        "Jenis-jenis fiil madi",
    "Moods of the Imperfect":
        "Iʿrāb fiil kini",
    "is a present verb in naṣb":
        "ialah fiil kini dalam naṣb",
    "is a verb in jazm":
        "ialah fiil dalam jazm",
    "Imperative and Negative Imperative":
        "Amar dan nahi: perintah dan larangan",
    "is a command":
        "ialah perintah",
    "is a prohibition: a verb put in jazm by lā":
        "ialah larangan: fiil yang dijazmkan oleh lā",
    "Triliteral Derived Verb Forms":
        "Bab-bab fiil thulathi mazid",
    "is a Form IV verb":
        "ialah fiil Bentuk IV",
    "is a Form X verb":
        "ialah fiil Bentuk X",
    "Derived Nouns":
        "Isim musytaq",
    "is a verbal noun":
        "ialah masdar, isim bagi perbuatan",
    "Active Participle":
        "Isim fāʿil",
    "is an active participle":
        "ialah isim fāʿil",
    "Passive Participle":
        "Isim mafʿūl",
    "is a passive participle":
        "ialah isim mafʿūl",
    "is on the pattern mafʿūl":
        "mengikut wazan mafʿūl",
    "Adjectival Nouns":
        "Sifat musyabbahah, sejenis isim sifat",
    "is on the pattern faʿīl":
        "mengikut wazan faʿīl",
    "Nouns of Colours and Defects":
        "Isim warna dan cacat",
    "is on the pattern afʿal":
        "mengikut wazan afʿal",
    "Hyperbolic Participle":
        "Sighah mubalaghah",
    "is on the pattern faʿʿāl":
        "mengikut wazan faʿʿāl",
    "Nouns of Time and Place":
        "Isim zaman dan makan",
    "is on the pattern mafʿil":
        "mengikut wazan mafʿil",
    "Nouns of Instrument":
        "Isim alat",
    "is on the pattern mifʿāl":
        "mengikut wazan mifʿāl",
    "Comparative and Superlative":
        "Isim tafdil: perbandingan",
    "Unsound Verbs":
        "Fiil yang tidak sahih",
    "has a root whose middle letter is weak":
        "akarnya berhuruf illat di tengah",
    "has a root whose last letter is weak":
        "akarnya berhuruf illat di hujung",
    "Hamzated Verbs":
        "Fiil mahmuz",
    "has a hamza in its root":
        "akarnya mengandungi hamzah",
    "Doubled Verbs":
        "Fiil mudaaf",
    "has a doubled root":
        "akarnya berganda",
    "Rules of Assimilation":
        "Hukum idgham dan fakk al-idgham",
    "Assimilated Verbs":
        "Fiil mithal",
    "has a root whose first letter is weak":
        "akarnya berhuruf illat di awal",
    "Hollow Verbs":
        "Fiil ajwaf",
    "Defective Verbs":
        "Fiil naqis",
    "Doubly Weak Verbs":
        "Fiil lafif",
    "has a root with two weak letters":
        "akarnya mempunyai dua huruf illat",
    "Noun Case":
        "Iʿrāb isim",
    "is in khafḍ (the genitive)":
        "berada dalam khafḍ",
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
    "masculine":
        "muzakkar",
    "A noun of the masculine gender. It has no sign of its own.":
        "Isim berjenis muzakkar. Ia tiada tanda tersendiri.",
    "feminine":
        "muannas",
    "A noun of the feminine gender. It usually ends in a tāʾ or an alif of the feminine, but some have no sign: nār, “fire”, yad, “hand”.":
        "Isim berjenis muannas. Biasanya berakhir dengan tāʾ atau alif taʾnīth, tetapi ada yang tiada tanda: nār, “api”, yad, “tangan”.",
    "the alif of the feminine":
        "alif taʾnīth, alif muannas",
    "A feminine sign at the end of a noun: short, as in Salmā, or long with a hamza, as in ṣaḥrāʾ, “desert”.":
        "Tanda muannas di hujung isim: pendek, seperti Salmā, atau panjang dengan hamzah, seperti ṣaḥrāʾ, “padang pasir”.",
    "the real feminine":
        "muannas hakiki",
    "A female being: a woman, a she-camel. A verb whose doer it is takes the feminine sign.":
        "Makhluk betina: seorang perempuan, seekor unta betina. Fiil yang pelakunya demikian menerima tanda muannas.",
    "the figurative feminine":
        "muannas majazi",
    "A word feminine only in the language, such as shams, “sun”. Its verb may take the feminine sign or leave it.":
        "Perkataan yang muannas hanya dalam bahasa, seperti shams, “matahari”. Fiilnya boleh menerima tanda muannas atau meninggalkannya.",
    "the broken plural":
        "jamak taksir",
    "A plural made by changing the inside of the word, as kitāb, kutub. It shows its state as a single noun does.":
        "Jamak yang dibentuk dengan mengubah bahagian dalam perkataan, seperti kitāb, kutub. Ia menunjukkan keadaannya seperti isim tunggal.",
    "the sound masculine plural":
        "jamak muzakkar salim",
    "A plural that keeps the singular whole and adds -ūna in rafʿ and -īna in naṣb and khafḍ: kāfir, kāfirūna.":
        "Jamak yang mengekalkan bentuk tunggalnya utuh dan menambah -ūna dalam rafʿ dan -īna dalam naṣb dan khafḍ: kāfir, kāfirūna.",
    "the sound feminine plural":
        "jamak muannas salim",
    "A plural in -āt: ṣāliḥa, ṣāliḥāt. It shows naṣb by kasra, never by fatḥa.":
        "Jamak dengan -āt: ṣāliḥa, ṣāliḥāt. Ia menunjukkan naṣb dengan kasra, tidak sekali-kali dengan fatḥa.",
    "the dual":
        "muthanna",
    "Two of a thing: -āni in rafʿ, -ayni in naṣb and khafḍ. Its nūn drops when the word is joined to the next.":
        "Dua daripada sesuatu: -āni dalam rafʿ, -ayni dalam naṣb dan khafḍ. Nūnnya gugur apabila perkataan itu disandarkan kepada perkataan selepasnya.",
    "the five nouns":
        "isim yang lima",
    "abū, akhū, ḥamū, fū and dhū: they show their state by a long vowel, wāw in rafʿ, alif in naṣb, yāʾ in khafḍ.":
        "abū, akhū, ḥamū, fū dan dhū: keadaannya ditunjukkan oleh vokal panjang, wāw dalam rafʿ, alif dalam naṣb, yāʾ dalam khafḍ.",
    "the five verbs":
        "fiil yang lima",
    "A present verb with a subject pronoun of two, of many, or of a woman spoken to joined to it. Rafʿ shows by its nūn; naṣb and jazm by dropping the nūn.":
        "Fiil kini yang bersambung dengan kata ganti pelaku bagi dua orang, ramai orang, atau seorang perempuan yang diajak bercakap. Rafʿnya ditunjukkan oleh nūn; naṣb dan jazmnya dengan membuang nūn.",
    "the diptote":
        "isim ghairu munsarif",
    "A noun that takes no tanwīn and shows khafḍ by fatḥa. Many proper names are of this kind.":
        "Isim yang tidak menerima tanwīn dan menunjukkan khafḍ dengan fatḥa. Banyak nama khas tergolong dalam jenis ini.",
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
    "Number: one, two, many":
        "Bilangan: satu, dua, banyak",
    "Tell a singular noun from a dual and a plural, and the three kinds of plural from each other.":
        "Membezakan isim mufrad daripada muthanna dan jamak, serta membezakan tiga jenis jamak antara satu sama lain.",
    "Is each highlighted noun singular, dual or plural?":
        "Adakah setiap isim yang ditanda mufrad, muthanna atau jamak?",
    "One, two, many":
        "Satu, dua, banyak",
    "Al-insāna, “man”: one.":
        "Al-insāna, “manusia”: satu.",
    "Yadā, “the two hands”: two.":
        "Yadā, “kedua-dua tangan”: dua.",
    "Al-kāfirūna, “the disbelievers”: many.":
        "Al-kāfirūna, “orang-orang kafir”: banyak.",
    "The dual":
        "Muthanna",
    "The dual adds an ending to the singular: -āni in rafʿ, -ayni in naṣb and khafḍ. Its sign is a letter, the alif or the yāʾ, as lesson 3 showed.":
        "Muthanna menambah akhiran pada bentuk mufrad: -āni dalam rafʿ, -ayni dalam naṣb dan khafḍ. Tandanya ialah huruf, alif atau yāʾ, seperti yang ditunjukkan dalam pelajaran 3.",
    "Jannatāni, “two gardens”: janna, “garden”, with -āni.":
        "Jannatāni, “dua taman”: janna, “taman”, dengan -āni.",
    "ʿAynāni, “two springs”: rafʿ, shown by the alif.":
        "ʿAynāni, “dua mata air”: rafʿ, ditunjukkan oleh alif.",
    "The dual before an annexed noun":
        "Muthanna yang disandarkan kepada isim selepasnya",
    "Yadā: still a dual in rafʿ by the alif, with its nūn gone.":
        "Yadā: masih muthanna dalam rafʿ dengan alif, cuma nūnnya telah gugur.",
    "The sound masculine plural":
        "Jamak muzakkar salim",
    "The [[jam_mudhakkar|sound masculine plural]] keeps the singular whole and adds -ūna in rafʿ, -īna in naṣb and khafḍ. It is “sound” because the singular inside it is not broken.":
        "[[jam_mudhakkar|Jamak muzakkar salim]] mengekalkan bentuk mufradnya utuh lalu menambah -ūna dalam rafʿ, -īna dalam naṣb dan khafḍ. Ia dinamakan “salim” (sejahtera) kerana bentuk mufrad di dalamnya tidak dipecahkan.",
    "ʿĀbidun, “a worshipper”: one.":
        "ʿĀbidun, “seorang penyembah”: satu.",
    "ʿĀbidūna, “worshippers”: ʿābid kept whole, with -ūna.":
        "ʿĀbidūna, “para penyembah”: ʿābid kekal utuh, ditambah -ūna.",
    "Al-ḍāllīna, “those who go astray”: -īna, in khafḍ.":
        "Al-ḍāllīna, “orang-orang yang sesat”: -īna, dalam khafḍ.",
    "Words treated as that plural":
        "Perkataan yang dilayan seperti jamak itu",
    "Some words take the endings of the sound masculine plural without being a regular one. Ibn Hishām lists them, and al-ʿālamūna, “the worlds”, is among them: it is declined “like the plural”.":
        "Sebahagian perkataan memakai akhiran jamak muzakkar salim walaupun bukan jamak yang biasa. Ibn Hishām menyenaraikannya, dan al-ʿālamūna, “sekalian alam”, termasuk di dalamnya: ia diiʿrābkan “seperti jamak”.",
    "Al-ʿālamīna: khafḍ by the yāʾ, as a plural would show it.":
        "Al-ʿālamīna: khafḍ dengan yāʾ, sebagaimana jamak menunjukkannya.",
    "The sound feminine plural":
        "Jamak muannas salim",
    "The [[jam_muannath|sound feminine plural]] adds -āt. Ibn Hishām defines it as what is pluralised “with an added alif and tāʾ”, and repeats that it shows naṣb by kasra. His example is a phrase of the Qurʾān, khalaqa l-samāwāti, “He created the heavens”.":
        "[[jam_muannath|Jamak muannas salim]] menambah -āt. Ibn Hishām mentakrifkannya sebagai yang dijamakkan “dengan tambahan alif dan tāʾ”, dan mengulangi bahawa ia menunjukkan naṣb dengan kasra. Contohnya ialah sepotong ayat al-Qurʾān, khalaqa l-samāwāti, “Dia menciptakan langit”.",
    "Al-ṣāliḥāti, “righteous deeds”: ṣāliḥa with -āt.":
        "Al-ṣāliḥāti, “amal-amal soleh”: ṣāliḥa dengan -āt.",
    "Al-samāwāti, “the heavens”, in another āya.":
        "Al-samāwāti, “langit”, dalam āya yang lain.",
    "The broken plural":
        "Jamak taksir",
    "The [[jam_taksir|broken plural]] changes the inside of the word instead of adding an ending: ṭāʾir, “a bird”, ṭayr, “birds”. Ibn Ājurrūm puts it with the singular: both show rafʿ by ḍamma, naṣb by fatḥa and khafḍ by kasra. There is no single pattern to learn, so each broken plural is learned with its word.":
        "[[jam_taksir|Jamak taksir]] mengubah bahagian dalam perkataan, bukan menambah akhiran: ṭāʾir, “seekor burung”, ṭayr, “burung-burung”. Ibn Ājurrūm meletakkannya bersama mufrad: kedua-duanya menunjukkan rafʿ dengan ḍamma, naṣb dengan fatḥa dan khafḍ dengan kasra. Tiada satu pola yang boleh dihafal, jadi setiap jamak taksir dipelajari bersama perkataannya.",
    "Ṭayran, “birds”, with tanwīn like any singular.":
        "Ṭayran, “burung-burung”, dengan tanwīn seperti mana-mana mufrad.",
    "the singular":
        "mufrad",
    "One of a thing. It shows its state by vowels, as the broken plural does.":
        "Satu daripada sesuatu. Ia menunjukkan keadaannya dengan baris, seperti jamak taksir.",
    "Indefinite and definite":
        "Nakirah dan makrifah",
    "Say whether a noun is definite or indefinite, and which of the kinds of definite it is.":
        "Nyatakan sama ada isim itu makrifah atau nakirah, dan jenis makrifah yang manakah.",
    "Is each highlighted noun definite or indefinite?":
        "Adakah setiap isim yang diserlahkan itu makrifah atau nakirah?",
    "The indefinite":
        "Nakirah",
    "An [[nakira|indefinite]] noun is “common in its kind”: it fits any one of its kind and singles out none, as rajul, “a man”, does. Ibn Ājurrūm gives a test: an indefinite noun is one that could take al-, as rajul becomes al-rajul.":
        "Isim [[nakira|nakirah]] ialah “umum dalam jenisnya”: ia merujuk kepada mana-mana satu daripada jenisnya tanpa menentukan yang tertentu, seperti rajul, “seorang lelaki”. Ibn Ājurrūm memberikan satu ujian: isim nakirah ialah isim yang boleh menerima al-, seperti rajul menjadi al-rajul.",
    "Ḥablun, “a rope”: some rope, no rope in particular.":
        "Ḥablun, “seutas tali”: tali secara umum, bukan tali yang tertentu.",
    "Tanwīn and al-":
        "Tanwīn dan al-",
    "Most indefinite nouns you meet carry [[tanwin]], and a noun with al- never does. Ḥablun has tanwīn; al-ḥaṭabi, in the āya before it, has al- and none. So tanwīn is usually the first thing to look for. It is not the only sign: a plural in -ūna takes no tanwīn, and is indefinite all the same.":
        "Kebanyakan isim nakirah yang anda temui mempunyai [[tanwin]], manakala isim yang mempunyai al- tidak pernah begitu. Ḥablun mempunyai tanwīn; al-ḥaṭabi dalam āya sebelumnya mempunyai al- dan tidak mempunyai tanwīn. Jadi, tanwīn biasanya perkara pertama yang perlu dicari. Namun, itu bukan satu-satunya tanda: bentuk jamak yang berakhir dengan -ūna tidak menerima tanwīn, tetapi tetap nakirah.",
    "Al-ḥaṭabi, “the firewood”: al-, and no tanwīn.":
        "Al-ḥaṭabi, “kayu api”: al-, dan tanpa tanwīn.",
    "ʿĀbidūna, “worshippers”: no tanwīn, no al-.":
        "ʿĀbidūna, “para penyembah”: tiada tanwīn, tiada al-.",
    "The definite: five kinds":
        "Makrifah: lima jenis",
    "A [[marifa|definite]] noun points to one thing in particular. Ibn Ājurrūm counts five kinds: the pronoun, as anā, “I”; the [[alam|proper name]], as Zayd and Makka; the [[mubham|demonstrative]], as hādhā, “this”; the noun with al-; and a noun annexed to any of these four.":
        "Isim [[marifa|makrifah]] merujuk kepada sesuatu yang tertentu. Ibn Ājurrūm menghitung lima jenis: kata ganti nama, seperti anā, “saya”; [[alam|nama khas]], seperti Zayd dan Makka; [[mubham|kata tunjuk]], seperti hādhā, “ini”; isim yang berawalan al-; dan isim yang disandarkan kepada mana-mana satu daripada empat jenis ini.",
    "Anā, “I”: a pronoun.":
        "Anā, “saya”: kata ganti nama.",
    "Allāhu: a proper name.":
        "Allāhu: nama khas.",
    "Dhālika, “that”: a demonstrative.":
        "Dhālika, “itu”: kata tunjuk.",
    "Al-ṣamadu: definite by al-.":
        "Al-ṣamadu: makrifah dengan al-.",
    "Definite through the word it is annexed to":
        "Makrifah melalui perkataan yang disandarkan kepadanya",
    "The fifth kind has no sign of its own. Ibn Hishām says the annexed noun is “according to what it is annexed to”: definite if that word is definite, indefinite if it is not. Lesson 7 shows what annexation is.":
        "Jenis kelima tidak mempunyai tanda tersendiri. Ibn Hishām berkata, isim yang disandarkan itu “mengikut kepada apa yang disandarkan kepadanya”: makrifah jika perkataan itu makrifah, nakirah jika tidak. Pelajaran 7 menerangkan maksud idafah.",
    "Rabbi l-ʿālamīna, “Lord of the worlds”: rabbi has no al-, and is definite through al-ʿālamīna.":
        "Rabbi l-ʿālamīna, “Tuhan sekalian alam”: rabbi tidak mempunyai al-, dan menjadi makrifah melalui al-ʿālamīna.",
    "Dīnu-kum, “your religion”: definite through the pronoun -kum.":
        "Dīnu-kum, “agama kamu”: makrifah melalui kata ganti nama -kum.",
    "Dhāta lahabin, “of flame”: annexed to an indefinite noun, so it stays indefinite.":
        "Dhāta lahabin, “yang bernyala-nyala”: disandarkan kepada isim nakirah, jadi ia kekal nakirah.",
    "Alladhīna, “those who”: definite.":
        "Alladhīna, “mereka yang”: makrifah.",
    "Mā, “what”, in mā taʿbudūna, “what you worship”.":
        "Mā, “apa”, dalam mā taʿbudūna, “apa yang kamu sembah”.",
    "An annexation that does not make definite":
        "Idafah yang tidak menjadikannya makrifah",
    "Ḥammālata l-ḥaṭabi, “carrier of firewood”: ḥammāla describes, and governs al-ḥaṭab.":
        "Ḥammālata l-ḥaṭabi, “pembawa kayu api”: ḥammāla menyifatkan, dan beramal pada al-ḥaṭab.",
    "the indefinite":
        "nakirah",
    "A noun that fits any one of its kind and singles out none: rajul, “a man”. It could take al-.":
        "Isim yang merujuk kepada mana-mana satu daripada jenisnya dan tidak menentukan yang tertentu: rajul, “seorang lelaki”. Ia boleh menerima al-.",
    "the definite":
        "makrifah",
    "A noun that points to one thing in particular: a pronoun, a proper name, a demonstrative, a noun with al-, or a noun annexed to one of these.":
        "Isim yang merujuk kepada sesuatu yang tertentu: kata ganti nama, nama khas, kata tunjuk, isim yang mempunyai al-, atau isim yang disandarkan kepada salah satu daripadanya.",
    "the proper name":
        "nama khas",
    "The name of one person, place or thing: Zayd, Makka. A kunya such as Abū Lahab is one too.":
        "Nama seorang individu, tempat atau benda: Zayd, Makka. Kunya seperti Abū Lahab juga termasuk.",
    "the demonstrative":
        "isim isyarat",
    "Ibn Ājurrūm's name for the words that point: hādhā, hādhihi, hāʾulāʾi, “this, these”.":
        "Nama Ibn Ājurrūm bagi perkataan yang menunjuk: hādhā, hādhihi, hāʾulāʾi, “ini, mereka ini”.",
    "the relative noun":
        "isim mawsul",
    "Alladhī, allatī, mā, man: “who, which”. Ibn Hishām counts it among the definite.":
        "Alladhī, allatī, mā, man: “siapa, yang”. Ibn Hishām menggolongkannya sebagai makrifah.",
    "Compounds: words that belong together":
        "Gabungan: perkataan yang saling berkaitan",
    "Tell a complete sentence from a phrase, and name the three phrases two nouns can make.":
        "Bezakan ayat lengkap daripada frasa, dan namakan tiga frasa yang boleh dibentuk oleh dua isim.",
    "How is each highlighted word joined to the word before it?":
        "Bagaimanakah setiap perkataan yang diserlahkan disambungkan kepada perkataan sebelumnya?",
    "Complete and incomplete":
        "Lengkap dan tidak lengkap",
    "Words joined together make a [[murakkab|compound]]. When the compound gives a complete sense it is [[kalam|speech]], a sentence. Ibn Hishām says the least it can be made of is two nouns, zaydun qāʾimun, “Zayd is standing”, or a verb and a noun, qāma zaydun, “Zayd stood”. A compound that leaves the sense open, such as “the house of Zayd”, is incomplete: a phrase. This lesson is about the phrases.":
        "Perkataan yang digabungkan membentuk [[murakkab|gabungan]]. Apabila gabungan itu menyampaikan makna yang lengkap, ia ialah [[kalam|pertuturan]], iaitu ayat. Ibn Hishām mengatakan bahawa gabungan paling ringkas terdiri daripada dua isim, zaydun qāʾimun, “Zayd sedang berdiri”, atau satu fiil dan satu isim, qāma zaydun, “Zayd telah berdiri”. Gabungan yang maknanya belum lengkap, seperti “rumah Zayd”, ialah frasa. Pelajaran ini membincangkan frasa.",
    "Allāhu l-ṣamadu: two nouns, and a complete sense.":
        "Allāhu l-ṣamadu: dua isim, dan satu makna yang lengkap.",
    "Tabbat yadā abī lahabin: a verb and its doer.":
        "Tabbat yadā abī lahabin: fiil dan pelakunya.",
    "Annexation: “the … of …”":
        "Idafah: “... bagi ...”",
    "In [[idafa|annexation]] a noun is followed by a noun in khafḍ that completes it: ghulāmu zaydin, “Zayd's boy”. Ibn Hishām gives the meanings it carries: li-, “belonging to”, as in Zayd's boy; min, “made of”, as in khātamu ḥadīdin, “a ring of iron”; and fī, “in”, as in makru l-layli, “scheming by night”.":
        "Dalam [[idafa|penyandaran]], isim diikuti oleh isim dalam keadaan khafḍ yang melengkapkannya: ghulāmu zaydin, “anak lelaki Zayd”. Ibn Hishām menerangkan makna yang dibawa oleh idafah ini: li-, “milik”, seperti dalam anak lelaki Zayd; min, “diperbuat daripada”, seperti dalam khātamu ḥadīdin, “cincin besi”; dan fī, “pada”, seperti dalam makru l-layli, “bermuslihat pada waktu malam”.",
    "Yawmi l-dīni, “the Day of Judgement”: al-dīni completes yawmi, and is in khafḍ.":
        "Yawmi l-dīni, “Hari Pembalasan”: al-dīni melengkapkan yawmi, dan dalam keadaan khafḍ.",
    "The first noun loses al- and tanwīn":
        "Isim pertama kehilangan al- dan tanwīn",
    "Rabbi l-ʿālamīna: rabbi is bare, and al-ʿālamīna after it is in khafḍ.":
        "Rabbi l-ʿālamīna: rabbi tanpa al- dan tanwīn, dan al-ʿālamīna selepasnya dalam keadaan khafḍ.",
    "Abī lahabin: abī has no tanwīn, lahabin does. Only the last noun of an annexation can take it.":
        "Abī lahabin: abī tidak mempunyai tanwīn, lahabin mempunyai tanwīn. Hanya isim terakhir dalam idafah boleh menerimanya.",
    "The adjective: a noun and its description":
        "Kata sifat: isim dan penerangannya",
    "In the [[naat|adjectival]] compound the second word describes the first, and follows it in its state and in being definite or indefinite. Lesson 9 is about it.":
        "Dalam gabungan [[naat|naʿt]], perkataan kedua menerangkan perkataan pertama dan mengikutnya dalam keadaannya serta dalam makrifah atau nakirahnya. Pelajaran 9 membincangkannya.",
    "Al-ṣirāṭa l-mustaqīma, “the straight path”: both definite, both in naṣb.":
        "Al-ṣirāṭa l-mustaqīma, “jalan yang lurus”: kedua-duanya makrifah, kedua-duanya dalam keadaan naṣb.",
    "Nāran ḥāmiyatan, “a blazing fire”: both indefinite.":
        "Nāran ḥāmiyatan, “api yang marak”: kedua-duanya nakirah.",
    "The joined: two words and a particle":
        "Yang bersambung: dua perkataan dan satu huruf",
    "In the [[atf|joined]] compound a particle, most often wa-, “and”, joins a word to the one before, and it takes the same state. Lesson 8 is about it.":
        "Dalam gabungan [[atf|ʿaṭf]], satu huruf, biasanya wa-, “dan”, menyambungkan satu perkataan dengan perkataan sebelumnya, dan perkataan itu mengambil keadaan yang sama. Pelajaran 8 membincangkannya.",
    "Al-shamsu wa-l-qamaru, “the sun and the moon”: both in rafʿ.":
        "Al-shamsu wa-l-qamaru, “matahari dan bulan”: kedua-duanya dalam rafʿ.",
    "Al-raḥīmi after al-raḥmāni: both have al-, so naʿt.":
        "Al-raḥīmi selepas al-raḥmāni: kedua-duanya mempunyai al-, jadi naʿt.",
    "Al-dīni after the bare yawmi: iḍāfa.":
        "Al-dīni selepas yawmi yang tanpa al- dan tanwīn: iḍāfa.",
    "annexation":
        "idafah",
    "A noun completed by the noun in khafḍ after it, “the … of …”: ghulāmu zaydin, “Zayd's boy”. The first noun takes neither al- nor tanwīn.":
        "Isim yang dilengkapkan oleh isim dalam keadaan khafḍ selepasnya, “… milik …”: ghulāmu zaydin, “budak lelaki Zayd”. Isim pertama tidak menerima al- mahupun tanwīn.",
    "the adjective":
        "sifat",
    "A word describing the noun before it, following it in state and in being definite or indefinite: al-ṣirāṭa l-mustaqīma.":
        "Kata yang menerangkan isim sebelumnya, mengikutnya dari segi keadaan serta makrifah atau nakirah: al-ṣirāṭa l-mustaqīma.",
    "joining":
        "penggabungan",
    "A word joined to the one before it by a particle such as wa-, taking the same state: al-shamsu wa-l-qamaru.":
        "Satu perkataan yang disambungkan kepada perkataan sebelumnya oleh huruf seperti wa-, dengan keadaan yang sama: al-shamsu wa-l-qamaru.",
    "Joining words: ʿaṭf":
        "Menggabungkan perkataan: ʿaṭf",
    "Find the word a joined word follows, and give it the same state.":
        "Cari perkataan yang diikuti oleh perkataan yang disambungkan, dan berikan keadaan yang sama kepadanya.",
    "Which state is each highlighted joined word in? Look at the word it is joined to.":
        "Apakah keadaan setiap perkataan bersambung yang diserlahkan? Lihat perkataan yang disambungkan dengannya.",
    "Ten particles that join":
        "Sepuluh huruf penghubung",
    "[[atf|ʿAṭf]] joins a word to the one before it with a particle. Ibn Ājurrūm counts ten: wa-, fa-, thumma, aw, am, immā, bal, lā, lākin, and ḥattā in some places. The word before the particle is the [[matuf_alayh|one joined to]]; the word after it is the [[matuf|joined]] word.":
        "[[atf|ʿAṭf]] menghubungkan sesuatu perkataan dengan perkataan sebelumnya melalui huruf. Ibn Ājurrūm menyenaraikan sepuluh: wa-, fa-, thumma, aw, am, immā, bal, lā, lākin, dan ḥattā di sesetengah tempat. Perkataan sebelum huruf itu ialah [[matuf_alayh|perkataan yang disambungkan kepadanya]]; perkataan selepasnya ialah perkataan [[matuf|yang disambungkan]].",
    "Al-shamsu wa-l-qamaru, “the sun and the moon”: al-qamaru is joined to al-shamsu by wa-.":
        "Al-shamsu wa-l-qamaru, “matahari dan bulan”: al-qamaru disambungkan kepada al-shamsu dengan wa-.",
    "The joined word takes the same state":
        "Perkataan yang disambungkan mengambil keadaan yang sama",
    "Fākihatun wa-nakhlun wa-rummānun, “fruit, and palms, and pomegranates”: rafʿ, all three.":
        "Fākihatun wa-nakhlun wa-rummānun, “buah-buahan, pokok kurma dan buah delima”: rafʿ, ketiga-tiganya.",
    "Al-kitāba wa-l-ḥikmata, “the Book and the wisdom”: naṣb, after the naṣb of al-kitāba.":
        "Al-kitāba wa-l-ḥikmata, “Kitab dan hikmah”: naṣb, selepas naṣb al-kitāba.",
    "Dhū l-jalāli wa-l-ikrāmi, “of majesty and honour”: khafḍ, after the khafḍ of al-jalāli.":
        "Dhū l-jalāli wa-l-ikrāmi, “Yang memiliki keagungan dan kemuliaan”: khafḍ, selepas khafḍ bagi al-jalāli.",
    "Verbs join too":
        "Fiil juga bergabung",
    "The rule ends with jazm, which only a verb has: join to a verb in jazm and you put jazm. Ibn Ājurrūm's example is zaydun lam yaqum wa-lam yaqʿud, “Zayd did not stand and did not sit”.":
        "Kaedah ini berakhir dengan jazm, yang hanya ada pada fiil: sambungkan kepada fiil dalam keadaan jazm, maka letakkan jazm. Contoh Ibn Ājurrūm ialah zaydun lam yaqum wa-lam yaqʿud, “Zayd tidak berdiri dan tidak duduk”.",
    "Yartaʿ, “that he may enjoy himself”: in jazm, as the answer to a command.":
        "Yartaʿ, “supaya dia dapat bersenang-senang”: dalam keadaan jazm, sebagai jawapan kepada perintah.",
    "Wa-yalʿab, “and play”: joined to yartaʿ, so in jazm too.":
        "Wa-yalʿab, “dan bermain”: disambungkan kepada yartaʿ, maka dalam jazm juga.",
    "Wa-, fa- and thumma":
        "Wa-, fa- dan thumma",
    "Thumma amātahu, “then He made him die”: after a life, so thumma.":
        "Thumma amātahu, “kemudian Dia mematikannya”: selepas kehidupan, sebab itu thumma.",
    "Fa-aqbarahu, “and at once put him in a grave”: straight after, so fa-.":
        "Fa-aqbarahu, “dan terus mengebumikannya”: sejurus selepas itu, jadi fa-.",
    "Aw: one of the two":
        "Aw: salah satu daripada dua",
    "Aw, “or”, is for one of two things or more. After a request it offers a choice; after a statement it shows doubt. The word after it still takes the state of the word before.":
        "Aw, “atau”, digunakan untuk salah satu daripada dua perkara atau lebih. Selepas permintaan, ia menawarkan pilihan; selepas pernyataan, ia menunjukkan keraguan. Perkataan selepasnya masih mengikut keadaan perkataan sebelumnya.",
    "the joined word":
        "perkataan yang disambungkan",
    "The word after the particle of ʿaṭf: al-qamaru in al-shamsu wa-l-qamaru. It takes the state of the word it is joined to.":
        "Perkataan selepas huruf ʿaṭf: al-qamaru dalam al-shamsu wa-l-qamaru. Ia mengikut keadaan perkataan yang disambungkan kepadanya.",
    "the word joined to":
        "perkataan yang disambungkan kepadanya",
    "The word before the particle of ʿaṭf, whose state the joined word takes: al-shamsu in al-shamsu wa-l-qamaru.":
        "Perkataan sebelum huruf ʿaṭf, yang keadaan nahunya diikuti oleh perkataan yang disambungkan: al-shamsu dalam al-shamsu wa-l-qamaru.",
    "Find a noun's adjective, and read its state, its definiteness and its gender from the noun it follows.":
        "Kenal pasti naʿt bagi sesuatu isim, dan baca keadaan, makrifah atau nakirah, serta jantinanya daripada isim yang diikutinya.",
    "Which state is each highlighted adjective in? Look at its noun.":
        "Apakah keadaan setiap naʿt yang ditanda? Lihat isimnya.",
    "A follower":
        "Pengikut",
    "Al-ṣirāṭa l-mustaqīma: al-ṣirāṭa is in naṣb, so al-mustaqīma is.":
        "Al-ṣirāṭa l-mustaqīma: al-ṣirāṭa dalam keadaan naṣb, begitu juga al-mustaqīma.",
    "Ka-ʿaṣfin maʾkūlin, “like eaten straw”: both in khafḍ.":
        "Ka-ʿaṣfin maʾkūlin, “seperti jerami yang dimakan”: kedua-duanya dalam khafḍ.",
    "Three states, one rule":
        "Tiga keadaan, satu peraturan",
    "ʿAynun jāriyatun, “a flowing spring”: rafʿ.":
        "ʿAynun jāriyatun, “mata air yang mengalir”: rafʿ.",
    "Nāran ḥāmiyatan, “a blazing fire”: naṣb.":
        "Nāran ḥāmiyatan, “api yang menyala-nyala”: naṣb.",
    "Jannatin ʿāliyatin, “a lofty garden”: khafḍ.":
        "Jannatin ʿāliyatin, “sebuah taman yang tinggi”: khafḍ.",
    "Definite with definite":
        "Makrifah dengan makrifah",
    "A definite noun takes a definite adjective, with al-, and an indefinite noun an indefinite one, usually with tanwīn. That is how lesson 7 told naʿt from iḍāfa: in naʿt both words match.":
        "Isim makrifah menerima naʿt makrifah, dengan al-, manakala isim nakirah menerima naʿt nakirah, biasanya dengan tanwīn. Begitulah pelajaran 7 membezakan naʿt daripada iḍāfa: dalam naʿt, kedua-dua perkataan sepadan.",
    "Allāhi l-raḥmāni: a proper name, and an adjective with al-.":
        "Allāhi l-raḥmāni: nama khas dan naʿt yang mempunyai al-.",
    "Jāriyatun: indefinite, after the indefinite ʿaynun.":
        "Jāriyatun: nakirah, selepas ʿaynun yang nakirah.",
    "Gender and number":
        "Jantina dan bilangan",
    "The last pair looks like an exception, and you will meet it in the practice: a plural of things, not of people, often takes a feminine singular adjective. Neither book states that rule in these pages, so it is noted here, not taught. The state still follows the noun.":
        "Pasangan yang terakhir kelihatan seperti pengecualian, dan anda akan menemuinya dalam latihan: isim jamak bagi benda, bukan manusia, selalunya menggunakan sifat muannas mufrad. Kedua-dua buku tidak menyatakan kaedah itu dalam halaman ini, jadi ia hanya dicatat di sini, bukan diajarkan. Keadaan tetap mengikut isim.",
    "ʿĀliyatin: feminine, because jannatin is.":
        "ʿĀliyatin: muannas, kerana jannatin ialah muannas.",
    "Al-mustaqīma: masculine, because al-ṣirāṭa is.":
        "Al-mustaqīma: muzakkar, kerana al-ṣirāṭa juga muzakkar.",
    "Namāriqu maṣfūfatun, “cushions set in rows”: a plural noun...":
        "Namāriqu maṣfūfatun, “bantal-bantal sandaran yang tersusun”: isim jamak...",
    "...and a feminine adjective, with no plural ending.":
        "...dan naʿt muannas, tanpa akhiran jamak.",
    "What the adjective is for":
        "Untuk apakah naʿt digunakan",
    "Al-raḥmāni l-raḥīmi: two adjectives of Allāh, praise.":
        "Al-raḥmāni l-raḥīmi: dua naʿt bagi Allāh, pujian.",
    "the noun described":
        "isim yang disifatkan",
    "The noun an adjective describes and follows: al-ṣirāṭa in al-ṣirāṭa l-mustaqīma.":
        "Isim yang diterangkan oleh naʿt dan diikuti olehnya: al-ṣirāṭa dalam al-ṣirāṭa l-mustaqīma.",
    "The nominal sentence: mubtadaʾ and khabar":
        "Jumlah ismiyyah: mubtadaʾ dan khabar",
    "Find the two parts of a nominal sentence, and say why both are in rafʿ.":
        "Kenal pasti dua bahagian dalam jumlah ismiyyah dan nyatakan sebab kedua-duanya dalam keadaan rafʿ.",
    "Which state is each highlighted word in? In a nominal sentence both parts are in rafʿ.":
        "Apakah keadaan setiap perkataan yang diserlahkan? Dalam jumlah ismiyyah, kedua-dua bahagiannya dalam keadaan rafʿ.",
    "The subject: the mubtadaʾ":
        "Subjek: mubtadaʾ",
    "A nominal sentence opens with a noun, the [[mubtada]], “what is begun with”. Ibn Ājurrūm defines it as a noun in rafʿ that is “bare of spoken governors”: no word before it puts it in its state. Its rafʿ comes from being where the sentence begins.":
        "Jumlah ismiyyah bermula dengan isim, iaitu [[mubtada]], “sesuatu yang dimulakan dengannya”. Ibn Ājurrūm mentakrifkannya sebagai isim dalam keadaan rafʿ yang “tanpa amil yang disebut”: tiada perkataan sebelumnya yang meletakkannya dalam keadaan tersebut. Keadaan rafʿ itu terhasil kerana isim tersebut berada pada permulaan ayat.",
    "Allāhu: the mubtadaʾ of Allāhu l-ṣamadu.":
        "Allāhu: mubtadaʾ bagi Allāhu l-ṣamadu.",
    "The predicate: the khabar":
        "Predikat: khabar",
    "The [[khabar]] is what is said about the mubtadaʾ, and it is in rafʿ too: zaydun qāʾimun, “Zayd is standing”. Arabic needs no word for “is”: the two nouns side by side are already a sentence, as lesson 7 said.":
        "[[khabar]] ialah perkara yang disebut tentang mubtadaʾ, dan ia juga dalam keadaan rafʿ: zaydun qāʾimun, “Zayd sedang berdiri”. Bahasa Arab tidak memerlukan perkataan untuk “ialah”: dua isim yang bersebelahan sudah membentuk ayat, seperti yang dinyatakan dalam pelajaran 7.",
    "Allāhu l-ṣamadu, “God is the Eternal”: two nouns, both in rafʿ.":
        "Allāhu l-ṣamadu, “Allah Yang Maha Kekal”: dua isim, kedua-duanya dalam rafʿ.",
    "A pronoun can begin":
        "Kata ganti nama boleh menjadi permulaan",
    "The mubtadaʾ may be a pronoun: anā, naḥnu, anta, huwa and the rest, as in anā qāʾimun, “I am standing”.":
        "Mubtadaʾ boleh terdiri daripada kata ganti nama: anā, naḥnu, anta, huwa dan yang lain, seperti dalam anā qāʾimun, “Saya sedang berdiri”.",
    "Wa-lā anā ʿābidun, “nor am I a worshipper”: anā is the mubtadaʾ.":
        "Wa-lā anā ʿābidun, “dan aku juga bukan seorang penyembah”: anā ialah mubtadaʾ.",
    "ʿĀbidun: the khabar, in rafʿ.":
        "ʿĀbidun: khabar, dalam keadaan rafʿ.",
    "A khabar that is a phrase":
        "Khabar yang berupa frasa",
    "The khabar need not be a single word. Ibn Ājurrūm lists four others: a particle of khafḍ with its noun, an adverb, a verb with its doer, and a second mubtadaʾ with its own khabar. Ibn Hishām's example of the first is al-ḥamdu li-llāhi: “praise” is the mubtadaʾ, and “belongs to God” the khabar.":
        "Khabar tidak semestinya terdiri daripada satu perkataan. Ibn Ājurrūm menyenaraikan empat bentuk lain: huruf khafḍ bersama isimnya, kata keterangan, fiil bersama pelakunya, dan mubtadaʾ kedua bersama khabarnya sendiri. Contoh Ibn Hishām bagi bentuk pertama ialah al-ḥamdu li-llāhi: “pujian” ialah mubtadaʾ, manakala “milik Allah” ialah khabar.",
    "Al-ḥamdu: the mubtadaʾ, in rafʿ.":
        "Al-ḥamdu: mubtadaʾ, dalam keadaan rafʿ.",
    "Li-llāhi: a particle with its noun, the khabar.":
        "Li-llāhi: huruf bersama isimnya, khabar.",
    "Wa-l-najmu wa-l-shajaru yasjudāni, “the stars and the trees bow down”: the khabar is a verb with its doer.":
        "Wa-l-najmu wa-l-shajaru yasjudāni, “bintang-bintang dan pokok-pokok itu sujud”: khabar ialah fiil bersama pelakunya.",
    "Qul huwa llāhu aḥad":
        "Qul huwa llāhu aḥad",
    "When the khabar is a whole sentence, it usually holds a pronoun that points back to the mubtadaʾ: zaydun abūhu qāʾimun, “Zayd, his father is standing”. Ibn Hishām names one exception from the Qurʾān: qul huwa llāhu aḥad. Huwa is the mubtadaʾ, the sentence Allāhu aḥad is its khabar, and the khabar needs no pronoun, because it is itself what huwa stands for.":
        "Apabila khabar berupa ayat lengkap, biasanya terdapat kata ganti nama yang merujuk kembali kepada mubtadaʾ: zaydun abūhu qāʾimun, “Zayd, bapanya sedang berdiri”. Ibn Hishām menyebut satu pengecualian daripada al-Qurʾān: qul huwa llāhu aḥad. Huwa ialah mubtadaʾ, ayat Allāhu aḥad ialah khabarnya, dan khabar itu tidak memerlukan kata ganti nama kerana ia sendiri ialah apa yang diwakili oleh huwa.",
    "Aḥadun: in rafʿ, in the sentence that is the khabar.":
        "Aḥadun: dalam keadaan rafʿ, dalam ayat yang menjadi khabar.",
    "When the khabar comes first":
        "Apabila khabar didahulukan",
    "The khabar may come before the mubtadaʾ: fī l-dāri zaydun, “in the house is Zayd”. Then the mubtadaʾ may even be indefinite, since Ibn Hishām allows an indefinite mubtadaʾ when it is general or made specific.":
        "Khabar boleh didahulukan daripada mubtadaʾ: fī l-dāri zaydun, “di dalam rumah itu ada Zayd”. Dalam keadaan ini, mubtadaʾ juga boleh berupa nakirah, kerana Ibn Hishām membenarkan mubtadaʾ nakirah apabila maknanya umum atau dikhususkan.",
    "Lakum dīnukum, “to you your religion”: lakum is the khabar, first; dīnukum the mubtadaʾ.":
        "Lakum dīnukum, “bagi kamu agama kamu”: lakum ialah khabar, didahulukan; dīnukum ialah mubtadaʾ.",
    "Fīhā fākihatun, “in it is fruit”: an indefinite mubtadaʾ after its khabar.":
        "Fīhā fākihatun, “di dalamnya terdapat buah”: mubtadaʾ nakirah selepas khabarnya.",
    "the subject":
        "subjek",
    "The noun a nominal sentence begins with, in rafʿ because nothing before it governs it: Allāhu in Allāhu l-ṣamadu.":
        "Isim yang memulakan jumlah ismiyyah, dalam keadaan rafʿ kerana tiada apa-apa sebelumnya yang beramal padanya: Allāhu dalam Allāhu l-ṣamadu.",
    "the predicate":
        "khabar",
    "What is said about the mubtadaʾ, also in rafʿ when it is a single noun: al-ṣamadu in Allāhu l-ṣamadu. It may also be a phrase or a sentence.":
        "Perkara yang dikatakan tentang mubtadaʾ, juga dalam keadaan rafʿ apabila berupa satu isim: al-ṣamadu dalam Allāhu l-ṣamadu. Ia juga boleh berupa frasa atau ayat.",
    "The detached pronouns":
        "Kata ganti nama terpisah",
    "Name the twelve pronouns that stand on their own, and say whether each is the speaker, the one spoken to, or someone absent.":
        "Namakan dua belas kata ganti nama yang berdiri sendiri, dan nyatakan sama ada setiap satunya merujuk kepada orang yang bercakap, orang yang diajak bercakap atau orang yang tidak hadir.",
    "Who does each highlighted pronoun point to: the speaker, the one spoken to, or someone absent?":
        "Kepada siapakah setiap kata ganti nama yang diserlahkan merujuk: orang yang bercakap, orang yang diajak bercakap, atau orang yang tidak hadir?",
    "Three persons":
        "Tiga pihak",
    "Anā, “I”: the speaker.":
        "Anā, “saya”: orang yang bercakap.",
    "Antum, “you”: those spoken to.":
        "Antum, “kamu”: orang yang diajak bercakap.",
    "Huwa, “He”: the one spoken about.":
        "Huwa, “Dia”: orang yang diperkatakan.",
    "The twelve":
        "Dua belas",
    "Naḥnu aʿlamu, “We know best”: naḥnu, the speaker, more than one.":
        "Naḥnu aʿlamu, “Kami paling mengetahui”: naḥnu, orang yang bercakap, lebih daripada seorang.",
    "Fa-idhā hiya thuʿbānun, “and there it was, a serpent”: hiya, the absent and feminine.":
        "Fa-idhā hiya thuʿbānun, “dan tiba-tiba ia seekor ular”: hiya, yang tidak hadir dan muannas.",
    "A pronoun as the mubtadaʾ":
        "Kata ganti nama sebagai mubtadaʾ",
    "These twelve are the pronouns that begin a nominal sentence: anā qāʾimun, “I am standing”, naḥnu qāʾimūna, “we are standing”. The pronoun is the mubtadaʾ, and the khabar after it is in rafʿ. The pronoun is mabnī, as lesson 2 said, so it shows no sign: the rafʿ is seen on the khabar.":
        "Dua belas ini ialah kata ganti nama yang memulakan jumlah ismiyyah: anā qāʾimun, “saya sedang berdiri”, naḥnu qāʾimūna, “kami sedang berdiri”. Kata ganti nama itu ialah mubtadaʾ, dan khabar selepasnya berada dalam keadaan rafʿ. Kata ganti nama itu mabnī, seperti yang dinyatakan dalam pelajaran 2, jadi ia tidak menunjukkan sebarang tanda: rafʿ dapat dilihat pada khabar.",
    "Innamā anta mudhakkirun, “you are only a reminder”: anta, the mubtadaʾ.":
        "Innamā anta mudhakkirun, “engkau hanyalah pemberi peringatan”: anta ialah mubtadaʾ.",
    "Mudhakkirun: the khabar, in rafʿ.":
        "Mudhakkirun: khabar itu dalam keadaan rafʿ.",
    "Wa-anta khayru l-rāḥimīna, “and You are the best of those who have mercy”: anta keeps its -a.":
        "Wa-anta khayru l-rāḥimīna, “dan Engkau sebaik-baik yang mengasihani”: anta mengekalkan akhiran -a.",
    "Joined or standing alone":
        "Bersambung atau berdiri sendiri",
    "A pronoun that is heard is either [[muttasil]], joined to the word before it, like the -tu of qumtu, “I stood”, the -ka of akramaka, “he honoured you”, and the -hu of ghulāmuhu, “his boy”; or [[munfasil]], standing as a word of its own, like anā and anta. The twelve are all of this second kind. Iyyāya, Ibn Hishām's third example, stands alone too, but it is not among Ibn Ājurrūm's twelve: it is not a pronoun of rafʿ.":
        "Kata ganti nama yang didengar sama ada [[muttasil]], bersambung pada perkataan sebelumnya, seperti -tu dalam qumtu, “saya berdiri”, -ka dalam akramaka, “dia menghormati kamu”, dan -hu dalam ghulāmuhu, “anak lelakinya”; atau [[munfasil]], berdiri sebagai perkataan tersendiri, seperti anā dan anta. Dua belas kata ganti nama itu semuanya daripada jenis yang kedua ini. Iyyāya, contoh ketiga Ibn Hishām, juga berdiri sendiri, tetapi bukan dalam kalangan dua belas kata ganti nama Ibn Ājurrūm: ia bukan kata ganti nama rafʿ.",
    "Dīnukum, “your religion”: the “you” is -kum, joined to the noun.":
        "Dīnukum, “agama kamu”: “kamu” ialah -kum, yang bersambung dengan isim.",
    "Antum, the same “you”, standing alone.":
        "Antum, “kamu” yang sama, berdiri sendiri.",
    "Iyyāka, “You”: alone, but not one of the twelve.":
        "Iyyāka, “Engkau”: berdiri sendiri, tetapi bukan salah satu daripada dua belas.",
    "The pronoun not heard":
        "Kata ganti nama yang tidak didengar",
    "Some pronouns are not heard at all. Ibn Hishām calls them [[mustatir]], hidden: the doer of aqūmu, “I stand”, and taqūmu, “you stand”, is understood in the verb and must stay hidden. In zaydun yaqūmu, “Zayd stands”, the “he” of yaqūmu is hidden too, but Ibn Hishām calls that hidden by choice, not of necessity.":
        "Sesetengah kata ganti nama langsung tidak dilafazkan. Ibn Hishām menamakannya [[mustatir]], tersembunyi: pelaku bagi aqūmu, “saya berdiri”, dan taqūmu, “kamu berdiri”, difahami daripada fiil dan mesti kekal tersembunyi. Dalam zaydun yaqūmu, “Zayd berdiri”, kata ganti nama “dia” dalam yaqūmu juga tersembunyi, tetapi Ibn Hishām menganggapnya tersembunyi atas pilihan, bukan kerana terpaksa.",
    "Lā aʿbudu, “I do not worship”: the “I” is hidden in the verb.":
        "Lā aʿbudu, “saya tidak menyembah”: “saya” tersembunyi dalam fiil.",
    "the speaker":
        "orang yang bercakap",
    "The one speaking: anā, “I”, and naḥnu, “we”.":
        "Orang yang bercakap: anā, “saya”, dan naḥnu, “kami”.",
    "the one spoken to":
        "orang yang diajak bercakap",
    "The one addressed: anta, anti, antumā, antum, antunna.":
        "Orang yang diajak bercakap: anta, anti, antumā, antum, antunna.",
    "the absent":
        "yang tidak hadir",
    "The one spoken about, not present in the talk: huwa, hiya, humā, hum, hunna.":
        "Orang yang diperkatakan, tetapi tidak hadir dalam perbualan: huwa, hiya, humā, hum, hunna.",
    "detached":
        "terpisah",
    "A pronoun that stands as a word of its own: anā, anta, huwa.":
        "Kata ganti nama yang berdiri sebagai perkataan tersendiri: anā, anta, huwa.",
    "joined":
        "bersambung",
    "A pronoun joined to the word before it: the -kum of dīnukum.":
        "Kata ganti nama yang bersambung dengan perkataan sebelumnya: -kum dalam dīnukum.",
    "hidden":
        "tersembunyi",
    "A pronoun understood but not heard: the “I” in aʿbudu, “I worship”.":
        "Kata ganti nama yang difahami tetapi tidak didengar: “saya” dalam aʿbudu, “saya menyembah”.",
    "Iḍāfa: one noun annexed to another":
        "Iḍāfa: satu isim disandarkan kepada isim yang lain",
    "Find the two terms of an iḍāfa, and say why the second is in khafḍ and the first has neither al- nor tanwīn.":
        "Kenal pasti dua unsur dalam iḍāfa, dan nyatakan sebab unsur kedua dalam keadaan khafḍ manakala unsur pertama tidak mempunyai al- atau tanwīn.",
    "Which state is each highlighted word in? Each is one term of an iḍāfa: the second is in khafḍ, the first in the state of its place.":
        "Apakah keadaan setiap perkataan yang diserlahkan? Setiap satunya ialah satu unsur dalam iḍāfa: unsur kedua dalam keadaan khafḍ, unsur pertama dalam keadaan mengikut kedudukannya.",
    "The second way into khafḍ":
        "Cara kedua untuk khafḍ",
    "Maliki l-nāsi, “King of mankind”: al-nāsi, in khafḍ, is what maliki is annexed to.":
        "Maliki l-nāsi, “Raja manusia”: al-nāsi, dalam keadaan khafḍ, ialah perkataan yang kepadanya maliki disandarkan.",
    "“Of”, “made of”, “in”":
        "“Daripada”, “diperbuat daripada”, “di dalam”",
    "No tanwīn, no nūn, no al-":
        "Tiada tanwīn, tiada nūn, tiada al-",
    "The first term gives something up. Iḍāfa, Ibn Hishām says, never goes with tanwīn, nor with the nūn that follows an ending: the -āni of the dual, the -ūna of the plural. Yadāni, “two hands”, annexed becomes yadā. Nor does the first term take al-, apart from a few adjectives he lists.":
        "Unsur pertama menggugurkan sesuatu. Menurut Ibn Hishām, iḍāfa tidak pernah menggunakan tanwīn, mahupun nūn yang mengikuti akhiran: -āni bagi muthanna, -ūna bagi jamak. Yadāni, “dua tangan”, apabila disandarkan menjadi yadā. Unsur pertama juga tidak menerima al-, kecuali beberapa naʿt yang disenaraikannya.",
    "Tabbat yadā abī lahabin, “perish the hands of Abū Lahab”: yadā, a dual, its nūn gone.":
        "Tabbat yadā abī lahabin, “binasalah kedua-dua tangan Abū Lahab”: yadā ialah muthanna, nūn-nya digugurkan.",
    "Rabbi l-ʿālamīna: rabbi has neither al- nor tanwīn, and is definite through al-ʿālamīna.":
        "Rabbi l-ʿālamīna: rabbi tidak mempunyai al- mahupun tanwīn, dan merupakan makrifah melalui al-ʿālamīna.",
    "A chain":
        "Rantaian",
    "The second term can itself be annexed. In māliki yawmi l-dīni, “Master of the Day of Judgement”, māliki is annexed to yawmi, and yawmi to al-dīni. Every term after the first is in khafḍ.":
        "Unsur kedua boleh disandarkan pula. Dalam māliki yawmi l-dīni, “Tuan Hari Pembalasan”, māliki disandarkan kepada yawmi, dan yawmi kepada al-dīni. Setiap unsur selepas yang pertama berada dalam khafḍ.",
    "Yawmi: in khafḍ, and annexed in its turn.":
        "Yawmi: dalam keadaan khafḍ, dan disandarkan pula.",
    "Al-dīni: the last term, in khafḍ.":
        "Al-dīni: unsur terakhir, dalam keadaan khafḍ.",
    "The first term keeps its own state":
        "Unsur pertama mengekalkan keadaannya sendiri",
    "Only the second term is put in khafḍ by the iḍāfa. The first is in whatever state its place in the sentence gives it: rafʿ as a mubtadaʾ, naṣb after a verb, khafḍ after a particle.":
        "Hanya unsur kedua yang berada dalam keadaan khafḍ kerana iḍāfa. Unsur pertama pula mengikut keadaan yang ditentukan oleh kedudukannya dalam ayat: rafʿ sebagai mubtadaʾ, naṣb selepas fiil, khafḍ selepas huruf.",
    "Laylatu l-qadri khayrun, “the Night of Decree is better”: laylatu, the mubtadaʾ, in rafʿ.":
        "Laylatu l-qadri khayrun, “Malam al-Qadr lebih baik”: laylatu, mubtadaʾ, dalam keadaan rafʿ.",
    "Man yaʿmal mithqāla dharratin, “whoever does an atom's weight”: mithqāla, in naṣb after the verb.":
        "Man yaʿmal mithqāla dharratin, “sesiapa yang melakukan seberat zarah”: mithqāla, dalam keadaan naṣb selepas fiil.",
    "Bi-aṣḥābi l-fīli: aṣḥābi, in khafḍ after bi-.":
        "Bi-aṣḥābi l-fīli: aṣḥābi, dalam keadaan khafḍ selepas bi-.",
    "Of meaning, and of form":
        "Dari segi makna dan bentuk",
    "Ḥammālata l-ḥaṭabi, “carrier of the firewood”: the second term in khafḍ all the same.":
        "Ḥammālata l-ḥaṭabi, “pembawa kayu api”: unsur kedua tetap dalam keadaan khafḍ.",
    "the annexed":
        "yang disandarkan",
    "The first term of an iḍāfa: ghulāmu in ghulāmu zaydin. It drops its tanwīn, its nūn and al-, and takes the state of its place in the sentence.":
        "Unsur pertama bagi iḍāfa: ghulāmu dalam ghulāmu zaydin. Ia menggugurkan tanwīn, nūn dan al-, serta mengambil keadaan mengikut kedudukannya dalam ayat.",
    "what it is annexed to":
        "perkara yang disandarkan kepadanya",
    "The second term of an iḍāfa, always in khafḍ: zaydin in ghulāmu zaydin.":
        "Unsur kedua dalam iḍāfa, sentiasa dalam khafḍ: zaydin dalam ghulāmu zaydin.",
    "Joined pronouns in khafḍ":
        "Kata ganti nama bersambung dalam khafḍ",
    "Find a pronoun joined to a noun or a particle, say whose it is, and say why it is in khafḍ.":
        "Kenal pasti kata ganti nama yang bersambung dengan isim atau huruf, nyatakan milik siapa kata ganti nama itu dan sebab kata ganti nama itu dalam keadaan khafḍ.",
    "Who does each highlighted joined pronoun point to: the speaker, the one spoken to, or someone absent?":
        "Kepada siapakah setiap kata ganti nama bersambung yang diserlahkan merujuk: orang yang bercakap, orang yang diajak bercakap atau orang yang tidak hadir?",
    "Three joined pronouns, three states":
        "Tiga kata ganti nama yang bersambung, tiga keadaan",
    "Anʿamta, “You blessed”: the -ta is the doer.":
        "Anʿamta, “Engkau kurniakan nikmat”: -ta ialah pelaku.",
    "Fa-ummuhu, “his mother”: -hu, what ummu is annexed to.":
        "Fa-ummuhu, “ibunya”: -hu, yang kepadanya ummu disandarkan.",
    "After a noun":
        "Selepas isim",
    "A pronoun joined to a noun is what the noun is annexed to. In dīnukum, “your religion”, dīnu is the [[mudaf]] and -kum the [[mudaf_ilayh]], in khafḍ, so dīnu has no tanwīn, as lesson 12 said. It is definite too: a noun annexed to a pronoun, Ibn Hishām says, is definite as a proper name is.":
        "Kata ganti nama yang bersambung dengan isim ialah tempat isim itu disandarkan. Dalam dīnukum, “agama kamu”, dīnu ialah [[mudaf]] dan -kum ialah [[mudaf_ilayh]], dalam keadaan khafḍ, maka dīnu tidak menerima tanwīn, seperti yang dinyatakan dalam pelajaran 12. Isim itu juga makrifah: menurut Ibn Hishām, isim yang disandarkan kepada kata ganti nama adalah makrifah seperti nama khas.",
    "Dīnukum: -kum, in khafḍ.":
        "Dīnukum: -kum, dalam khafḍ.",
    "Īlāfihim, “their custom”: -him, in khafḍ.":
        "Īlāfihim, “kebiasaan mereka”: -him, dalam khafḍ.",
    "After a particle":
        "Selepas huruf",
    "The particles of khafḍ take a pronoun as they take a noun: lakum, “to you”, ʿalayhim, “upon them”, minhu, fīhā. The pronoun is mabnī, so nothing on it changes: it stands where a noun in khafḍ would stand.":
        "Huruf khafḍ menerima kata ganti nama sebagaimana menerima isim: lakum, “kepada kamu”, ʿalayhim, “ke atas mereka”, minhu, fīhā. Kata ganti nama itu mabnī, maka tiada apa-apa padanya yang berubah: kedudukannya sama seperti isim dalam khafḍ.",
    "Lakum: -kum after la-.":
        "Lakum: -kum selepas la-.",
    "ʿAlayhim, “upon them”: -him after ʿalā.":
        "ʿAlayhim, “ke atas mereka”: -him selepas ʿalā.",
    "Rabbihim, “their Lord”: -him after the i of rabbi.":
        "Rabbihim, “Tuhan mereka”: -him selepas i pada rabbi.",
    "Jīdihā, “her neck”: -hā.":
        "Jīdihā, “lehernya”: -hā.",
    "Ilaynā, “to Us”: -nā.":
        "Ilaynā, “kepada Kami”: -nā.",
    "The same pronoun after a verb":
        "Kata ganti nama yang sama selepas fiil",
    "The same -nā, -ka and -hu come after verbs too, and there they are not in khafḍ: in ihdinā, “guide us”, -nā is the one guided, like the kāf of akramaka. The practice below asks only the pronouns in khafḍ, after a noun or a particle.":
        "-nā, -ka dan -hu yang sama juga hadir selepas fiil, dan dalam konteks itu, ia bukan dalam keadaan khafḍ: dalam ihdinā, “berilah kami petunjuk”, -nā ialah pihak yang diberi petunjuk, seperti kāf dalam akramaka. Latihan di bawah hanya bertanya tentang kata ganti nama dalam khafḍ, selepas isim atau huruf.",
    "Ihdinā: -nā after a verb.":
        "Ihdinā: -nā selepas fiil.",
    "Calling: the vocative":
        "Seruan: munādā",
    "Find the noun called with yā, say which of the five kinds it is, and say whether it is built on ḍamma or in naṣb.":
        "Kenal pasti isim yang diseru dengan yā, nyatakan yang manakah antara lima jenisnya, dan nyatakan sama ada ia mabnī atas ḍamma atau dalam keadaan naṣb.",
    "Is each highlighted noun, called with yā, built on ḍamma or in naṣb?":
        "Adakah setiap isim yang diserlahkan, yang diseru dengan yā, mabnī atas ḍamma atau dalam keadaan naṣb?",
    "The one called":
        "Yang dipanggil",
    "The [[munada]] is the noun called with yā, “O”. Ibn Hishām counts it among the objects, the nouns in naṣb, and it is in naṣb in three of its five kinds. In the other two it is built on ḍamma.":
        "[[munada]] ialah isim yang diseru dengan yā, “Wahai”. Ibn Hishām memasukkannya dalam golongan mafʿūl, iaitu isim-isim dalam keadaan naṣb, dan ia dalam keadaan naṣb pada tiga daripada lima jenisnya. Dalam dua jenis yang lain, ia mabnī atas ḍamma.",
    "Yā qawmi, “O my people”: called with yā.":
        "Yā qawmi, “Wahai kaumku”: diseru dengan yā.",
    "Five kinds":
        "Lima jenis",
    "Nūdiya yā mūsā, “he was called: O Mūsā”: a proper name on its own.":
        "Nūdiya yā mūsā, “dia dipanggil: Wahai Mūsā”: nama khas yang berdiri sendiri.",
    "Built on ḍamma":
        "Mabnī atas ḍamma",
    "The first two are built on ḍamma, with no tanwīn: yā zaydu, yā rajulu. Built, not declined: like the mabnī words of lesson 2, the ending stays. Ibn Hishām puts it more widely: such a noun is built on whatever shows its rafʿ, so a dual is yā zaydāni and a plural yā zaydūna.":
        "Dua yang pertama mabnī atas ḍamma, tanpa tanwīn: yā zaydu, yā rajulu. Mabnī, bukan muʿrab: seperti perkataan mabnī dalam pelajaran 2, hujungnya kekal. Ibn Hishām menyatakannya dengan lebih luas: isim seperti ini mabnī atas tanda rafʿnya, maka muthanna menjadi yā zaydāni dan jamak menjadi yā zaydūna.",
    "Yā ayyuhā l-nāsu, “O people”, is the commonest call in the Qurʾān, but neither book treats ayyuhā on these pages, so the practice leaves it out.":
        "Yā ayyuhā l-nāsu, “Wahai manusia”, ialah seruan yang paling lazim dalam al-Qurʾān, tetapi kedua-dua buku tidak membincangkan ayyuhā pada halaman-halaman ini, jadi latihan ini tidak memasukkannya.",
    "Yā ādamu: a proper name, ḍamma, no tanwīn.":
        "Yā ādamu: nama khas, ḍamma, tanpa tanwīn.",
    "Yā nāru kūnī bardan, “O fire, be cool”: one fire, the one in front of the speaker, so ḍamma.":
        "Yā nāru kūnī bardan, “Wahai api, jadilah sejuk”: satu api, iaitu api yang berada di hadapan orang yang bercakap, maka ḍamma.",
    "The other three: naṣb":
        "Tiga yang lain: naṣb",
    "The rest are in naṣb: an annexed noun, yā ahla l-kitābi, “O People of the Book”; a noun like an annexed one, yā ṭāliʿan jabalan; and an indefinite meant for no one, as when a blind man calls out yā rajulan khudh bi-yadī, “someone, take my hand!”":
        "Selebihnya berada dalam keadaan naṣb: isim yang disandarkan, yā ahla l-kitābi, “Wahai Ahli Kitab”; isim seperti isim yang disandarkan, yā ṭāliʿan jabalan; dan nakirah yang ditujukan kepada sesiapa sahaja, seperti apabila seorang lelaki buta berseru yā rajulan khudh bi-yadī, “seseorang, pimpinlah tangan saya!”",
    "Yā banī isrāʾīla, “O Children of Israel”: annexed, so naṣb.":
        "Yā banī isrāʾīla, “Wahai Bani Israel”: disandarkan, maka naṣb.",
    "Yā ḥasratan ʿalā l-ʿibādi, “alas for the servants”: naṣb, with tanwīn.":
        "Yā ḥasratan ʿalā l-ʿibādi, “alangkah ruginya para hamba”: naṣb, dengan tanwīn.",
    "Yā qawmi, yā abati":
        "Yā qawmi, yā abati",
    "A noun annexed to “my” is in naṣb too, and in calling its -ī is often dropped, leaving a kasra: yā qawmi, “O my people”. Ibn Hishām lists the ways one may say yā ghulāmī, “O my boy”, and adds yā abati, “O my father”, said with fatḥa or with kasra.":
        "Isim yang disandarkan kepada “-ku” juga dalam keadaan naṣb, dan dalam seruan, akhiran -ī sering digugurkan sehingga tinggal kasra: yā qawmi, “Wahai kaumku”. Ibn Hishām menyenaraikan cara-cara menyebut yā ghulāmī, “Wahai anak lelakiku”, dan menambah yā abati, “Wahai ayahku”, yang disebut dengan fatḥa atau kasra.",
    "Yā qawmi: annexed to an -ī the text does not write, so naṣb, though it ends in kasra.":
        "Yā qawmi: disandarkan pada -ī yang tidak ditulis dalam teks, maka naṣb, walaupun berakhir dengan kasra.",
    "the one called":
        "yang dipanggil",
    "The noun called with yā, “O”: built on ḍamma when it is a proper name or one particular thing, in naṣb otherwise.":
        "Isim yang diseru dengan yā, “Wahai”: mabnī atas ḍamma apabila berupa nama khas atau sesuatu yang tertentu, dan dalam keadaan naṣb selainnya.",
    "A particle and its noun":
        "Huruf dan isimnya",
    "Find a noun in khafḍ and say which of the three things put it there: a particle, iḍāfa, or the word it follows.":
        "Cari satu isim dalam keadaan khafḍ dan nyatakan yang manakah antara tiga perkara yang menyebabkan isim itu berada dalam keadaan tersebut: huruf, iḍāfa atau perkataan yang diikutinya.",
    "Each highlighted noun is in khafḍ. What put it there: a particle, iḍāfa, or the word it follows?":
        "Setiap isim yang diserlahkan berada dalam keadaan khafḍ. Apakah yang menyebabkannya: huruf, iḍāfa atau perkataan yang diikutinya?",
    "Three ways into khafḍ":
        "Tiga sebab khafḍ",
    "Bismi: in khafḍ after bi-.":
        "Bismi: dalam keadaan khafḍ selepas bi-.",
    "Llāhi: in khafḍ, ismi annexed to it.":
        "Llāhi: dalam khafḍ, ismi disandarkan kepadanya.",
    "Al-raḥmāni: in khafḍ, an adjective following llāhi.":
        "Al-raḥmāni: dalam keadaan khafḍ, naʿt yang mengikuti llāhi.",
    "The particles":
        "Huruf",
    "Fī laylati l-qadri, “in the Night of Decree”: laylati after fī, and al-qadri annexed to.":
        "Fī laylati l-qadri, “pada Malam Ketetapan”: laylati selepas fī, dan al-qadri, tempat laylati disandarkan.",
    "Laylati: in khafḍ after fī.":
        "Laylati: dalam keadaan khafḍ selepas fī.",
    "Ilā l-ibili, “at the camels”: after ilā.":
        "Ilā l-ibili, “pada unta-unta”: selepas ilā.",
    "Shared particles, and particles for nouns only":
        "Huruf yang dikongsi, dan huruf untuk isim sahaja",
    "ʿAlayhim, “upon them”: ʿalā is shared, so it takes a pronoun.":
        "ʿAlayhim, “ke atas mereka”: ʿalā dikongsi, jadi ia menerima kata ganti nama.",
    "Wa-l-ʿaṣri, “By the time”: the wāw of oath, with a noun.":
        "Wa-l-ʿaṣri, “Demi masa”: wāw sumpah, bersama isim.",
    "The phrase at work":
        "Fungsi frasa ini",
    "A particle and its noun together make a phrase that does a noun's work in the sentence. Lesson 10 showed one as a khabar: in lakum dīnukum, “to you your religion”, lakum is the khabar, put first.":
        "Huruf bersama isimnya membentuk frasa yang berfungsi seperti isim dalam ayat. Pelajaran 10 menunjukkan satu sebagai khabar: dalam lakum dīnukum, “bagi kamu agama kamu”, lakum ialah khabar yang didahulukan.",
    "Lakum: la- with its pronoun, the khabar.":
        "Lakum: la- bersama kata ganti namanya, khabar.",
    "Li-llāhi, in al-ḥamdu li-llāhi: the khabar of al-ḥamdu.":
        "Li-llāhi, dalam al-ḥamdu li-llāhi: khabar bagi al-ḥamdu.",
    "Pointing words: this and that":
        "Kata tunjuk: ini dan itu",
    "Find a demonstrative, say what it points at, and say whether it is for something near or far.":
        "Cari kata tunjuk, nyatakan perkara yang ditunjukkannya, dan nyatakan sama ada kata itu merujuk kepada sesuatu yang dekat atau jauh.",
    "Does each highlighted word point at something near or something far?":
        "Adakah setiap perkataan yang diserlahkan merujuk kepada sesuatu yang dekat atau jauh?",
    "A word that points":
        "Perkataan yang menunjukkan",
    "Among the definite, lesson 6 met the [[mubham]], the word that points: hādhā, hādhihi, hāʾulāʾi, “this, these”. It is definite because it points at one thing in front of the speaker, and like the pronoun it is mabnī.":
        "Antara isim makrifah, dalam pelajaran 6 kita bertemu dengan [[mubham]], iaitu perkataan yang menunjuk: hādhā, hādhihi, hāʾulāʾi, “ini, ini semua”. Ia makrifah kerana menunjuk kepada satu benda di hadapan orang yang bercakap, dan seperti kata ganti nama, ia mabnī.",
    "Rabba hādhā l-bayti, “the Lord of this House”: hādhā, mabnī.":
        "Rabba hādhā l-bayti, “Tuhan Rumah ini”: hādhā, mabnī.",
    "Hādhihi l-shajarata, “this tree”: hādhihi, for one feminine.":
        "Hādhihi l-shajarata, “pokok ini”: hādhihi, untuk satu muannas.",
    "Ibnatayya hātayni, “these two daughters of mine”: hātayni, for two, with the yāʾ.":
        "Ibnatayya hātayni, “kedua-dua anak perempuan saya ini”: hātayni, untuk dua, dengan yāʾ.",
    "Near and far":
        "Dekat dan jauh",
    "For something far, a kāf is added: dhāka, or with a lām before the kāf, dhālika. The feminine is tilka, the plural ulāʾika. Ibn Hishām adds that the lām never comes in the dual. So a [[mubham]] with a kāf points far, and one without points near.":
        "Untuk menunjukkan sesuatu yang jauh, huruf kāf ditambah: dhāka, atau dengan lām sebelum kāf, dhālika. Bentuk muannasnya ialah tilka, bentuk jamaknya ulāʾika. Ibn Hishām menambah bahawa lām tidak pernah digunakan dalam muthanna. Jadi, [[mubham]] yang mempunyai kāf menunjukkan sesuatu yang jauh, manakala yang tanpa kāf menunjukkan sesuatu yang dekat.",
    "Dhālika: the lām and the kāf, so far.":
        "Dhālika: ada lām dan kāf, maka jauh.",
    "Ulāʾika, “those”: far, for many.":
        "Ulāʾika, “mereka itu”: jauh, untuk ramai.",
    "Wa-mā tilka bi-yamīnika, “what is that in your right hand”: tilka, far and feminine.":
        "Wa-mā tilka bi-yamīnika, “apakah itu yang di tangan kananmu”: tilka, jauh dan muannas.",
    "The hā of attention":
        "Hā perhatian",
    "The hā- in front of hādhā, hādhihi and hāʾulāʾi is hā al-tanbīh, “the hā that calls attention”. Where it stands, Ibn Hishām says, the lām of the far form does not: one says hādhā and dhālika, but not hā-dhālika.":
        "Hā di hadapan hādhā, hādhihi dan hāʾulāʾi ialah hā al-tanbīh, “hā yang menarik perhatian”. Menurut Ibn Hishām, apabila hā ini digunakan, lām bagi bentuk jauh tidak digunakan: kita menyebut hādhā dan dhālika, tetapi bukan hā-dhālika.",
    "Inna hādhā la-fī l-ṣuḥufi l-ūlā, “this is in the former scriptures”: hādhā, near.":
        "Inna hādhā la-fī l-ṣuḥufi l-ūlā, “ini terdapat dalam kitab-kitab terdahulu”: hādhā, dekat.",
    "Wa-hādhā l-baladi l-amīni, “and this safe land”.":
        "Wa-hādhā l-baladi l-amīni, “dan negeri yang aman ini”.",
    "Asking: question words":
        "Bertanya: kata tanya",
    "Find the word that asks, and say whether it is a particle, like hal, or a noun, like man and kam.":
        "Cari perkataan tanya, dan nyatakan sama ada ia huruf, seperti hal, atau isim, seperti man dan kam.",
    "Is each highlighted word of asking a noun or a particle?":
        "Adakah setiap perkataan tanya yang diserlahkan itu isim atau huruf?",
    "Asking with a particle":
        "Bertanya dengan huruf",
    "A question can open with a particle. Hal, “is it that…?”, is Ibn Hishām's own example of one: it takes none of the signs of the noun or of the verb. The a- of asking, joined to the front of a word, is a particle too.":
        "Soalan boleh dimulakan dengan huruf. Hal, “adakah…?”, ialah contoh huruf yang diberikan sendiri oleh Ibn Hishām: huruf ini tidak menerima mana-mana tanda isim atau fiil. Huruf a- untuk pertanyaan, yang dicantumkan pada awal perkataan, juga ialah huruf.",
    "Hal atāka ḥadīthu l-ghāshiyati, “has the story of the Overwhelming come to you?”: hal, a particle.":
        "Hal atāka ḥadīthu l-ghāshiyati, “sudahkah sampai kepadamu kisah al-Ghasyiyah?”: hal, huruf.",
    "A-lam nashraḥ laka ṣadraka, “did We not open your breast for you?”: the a-, a particle.":
        "A-lam nashraḥ laka ṣadraka, “Bukankah Kami telah melapangkan dadamu?”: a-, satu huruf.",
    "Man and kam: nouns that keep their sukūn":
        "Man dan kam: isim yang mengekalkan sukūn",
    "Other words of asking are nouns. Ibn Hishām names man, “who?”, and kam, “how many?”, among the mabnī nouns: they keep their sukūn, which he calls the root of all building. A noun, so it can do a noun's work in its sentence.":
        "Kata-kata lain untuk bertanya ialah isim. Ibn Hishām menyenaraikan man, “siapa?”, dan kam, “berapa banyak?”, sebagai isim mabnī: kedua-duanya mengekalkan sukūn, yang disebutnya sebagai asas bagi segala binaan. Kerana ia isim, ia dapat menjalankan fungsi isim dalam ayatnya.",
    "Kam labithtum fī l-arḍi ʿadada sinīna, “how many years did you remain on the earth?”: kam, a noun.":
        "Kam labithtum fī l-arḍi ʿadada sinīna, “berapa tahun kamu tinggal di bumi?”: kam, isim.",
    "Mā, and mādhā":
        "Mā dan mādhā",
    "Mā l-qāriʿatu, “what is the Striking?”: mā, a noun.":
        "Mā l-qāriʿatu, “apakah yang Menghentak itu?”: mā ialah isim.",
    "Mādhā arāda llāhu, “what did God mean?”: mā with dhā after it.":
        "Mādhā arāda llāhu, “apakah yang dimaksudkan oleh Allah?”: mā diikuti dhā.",
    "What kam counts":
        "Apakah yang dikira oleh kam",
    "The noun that says what kam is counting comes after it in naṣb: kam ʿabdan malakta, “how many slaves did you own?”. When a particle of khafḍ comes before kam, Ibn Hishām allows that noun khafḍ as well as naṣb.":
        "Isim yang menyatakan perkara yang dihitung oleh kam datang selepasnya dalam keadaan naṣb: kam ʿabdan malakta, “berapa orang hamba yang kamu miliki?”. Apabila huruf khafḍ mendahului kam, Ibn Hishām membenarkan isim itu dalam keadaan khafḍ mahupun naṣb.",
    "ʿAdada sinīna: what kam counts, in naṣb.":
        "ʿAdada sinīna: yang dikira oleh kam, dalam keadaan naṣb.",
    "Ayy takes endings":
        "Ayy menerima akhiran",
    "Ayy, “which?”, shows it is a noun in the plainest way lesson 1 taught: it takes khafḍ after a particle, and rafʿ or naṣb elsewhere, as its place requires.":
        "Ayy, “yang mana?”, menunjukkan dengan cara paling jelas seperti yang diajar dalam pelajaran 1 bahawa ia ialah isim: ia menerima khafḍ selepas huruf, dan rafʿ atau naṣb pada keadaan lain, mengikut kedudukannya.",
    "Min ayyi shayʾin khalaqahu, “from what thing did He create him?”: ayyi, a noun.":
        "Min ayyi shayʾin khalaqahu, “daripada benda apakah Dia menciptakannya?”: ayyi, isim.",
    "Ayyi: after the particle min, so in khafḍ.":
        "Ayyi: selepas huruf min, jadi dalam keadaan khafḍ.",
    "Relative nouns: alladhī, man and mā":
        "Isim mawsul: alladhī, man dan mā",
    "Find a relative noun and its ṣila, and say whether it has a form of its own for one gender and number, or is shared by all.":
        "Cari isim mawsul dan ṣila-nya, kemudian nyatakan sama ada isim itu mempunyai bentuk tersendiri bagi satu jantina dan bilangan, atau dikongsi oleh semua.",
    "Does each highlighted relative noun have a form of its own, or is it shared by every gender and number?":
        "Adakah setiap isim mawsul yang diserlahkan mempunyai bentuknya yang tersendiri, atau bentuk itu dikongsi oleh semua jantina dan bilangan?",
    "A form for each":
        "Satu bentuk bagi setiap satu",
    "Ṣirāṭa lladhīna, “the path of those who”: alladhīna, for men.":
        "Ṣirāṭa lladhīna, “jalan mereka yang”: alladhīna, untuk lelaki.",
    "Allatī lam yukhlaq mithluhā, “the like of which was never created”: allatī, for one feminine.":
        "Allatī lam yukhlaq mithluhā, “yang seumpamanya tidak pernah dicipta”: allatī, untuk satu muannas.",
    "Man and mā, shared by all":
        "Man dan mā, dikongsi oleh semua",
    "Wa-mina l-nāsi man yaqūlu, “and among the people is one who says”: man.":
        "Wa-mina l-nāsi man yaqūlu, “dan dalam kalangan manusia ada orang yang berkata”: man.",
    "Lā aʿbudu mā taʿbudūna, “I do not worship what you worship”: mā.":
        "Lā aʿbudu mā taʿbudūna, “Saya tidak menyembah apa yang kamu sembah”: mā.",
    "The ṣila and its pronoun":
        "Ṣila dan kata ganti namanya",
    "A relative noun is not complete alone. A [[sila]] follows it: a sentence that tells something and holds a pronoun matching the relative, called the [[aid]], “the one that returns”. In alladhīna anʿamta ʿalayhim, “those whom You blessed”, anʿamta ʿalayhim is the ṣila, and the -him returns to alladhīna.":
        "Isim mawsul tidak lengkap jika berdiri sendiri. Selepasnya terdapat [[sila]]: ayat yang menyampaikan sesuatu dan mengandungi kata ganti nama yang sepadan dengan isim mawsul itu, yang dipanggil [[aid]], “yang kembali”. Dalam alladhīna anʿamta ʿalayhim, “mereka yang Engkau kurniakan nikmat”, anʿamta ʿalayhim ialah ṣila, dan -him kembali kepada alladhīna.",
    "ʿAlayhim: -him, the ʿāʾid.":
        "ʿAlayhim: -him, ʿāʾid.",
    "When the pronoun is dropped":
        "Apabila kata ganti nama digugurkan",
    "The ʿāʾid may be left unsaid, and Ibn Hishām's examples come from the Qurʾān. In fa-qḍi mā anta qāḍin, “so decree whatever you will decree”, the ṣila anta qāḍin has no pronoun for mā: it is understood.":
        "ʿāʾid boleh tidak disebut, dan contoh-contoh Ibn Hishām diambil daripada Qurʾān. Dalam fa-qḍi mā anta qāḍin, “maka tetapkanlah apa sahaja yang hendak kamu tetapkan”, ṣila anta qāḍin tidak mempunyai kata ganti nama bagi mā: kata ganti nama itu difahami.",
    "Mā anta qāḍin: mā, its ʿāʾid unsaid.":
        "Mā anta qāḍin: mā, ʿāʾidnya tidak disebut.",
    "A phrase as the ṣila":
        "Frasa sebagai ṣila",
    "The ṣila may also be an adverb, or a particle with its noun, as long as it is complete: man fī l-samāwāti, “whoever is in the heavens”.":
        "Ṣila juga boleh berupa kata keterangan, atau huruf bersama isimnya, selagi lengkap: man fī l-samāwāti, “sesiapa yang berada di langit”.",
    "In kullu man fī l-samāwāti wa-l-arḍi, “there is none in the heavens and the earth”: man, its ṣila fī l-samāwāti.":
        "Dalam kullu man fī l-samāwāti wa-l-arḍi, “tiada sesiapa pun di langit dan di bumi”: man, ṣilanya ialah fī l-samāwāti.",
    "the relative clause":
        "klausa relatif",
    "The sentence or phrase after a relative noun that completes it: anʿamta ʿalayhim after alladhīna.":
        "Ayat atau frasa selepas isim mawsul yang melengkapkannya: anʿamta ʿalayhim selepas alladhīna.",
    "the returning pronoun":
        "kata ganti nama yang kembali",
    "The pronoun in the ṣila that points back to the relative noun: the -him of ʿalayhim. It may be left unsaid.":
        "Kata ganti nama dalam ṣila yang merujuk kembali kepada isim mawsul: akhiran -him dalam ʿalayhim. Kata ganti nama ini boleh tidak disebut.",
    "It comes after a particle of khafḍ.":
        "Ia datang selepas huruf khafḍ.",
    "Lam, before it, is a particle of jazm.":
        "Lam yang datang sebelumnya ialah huruf jazm.",
    "In {name}, but its sign cannot be heard: it is there by assumption.":
        "Dalam {name}, tetapi tandanya tidak dapat didengar: ia ada secara andaian.",
    "In {name}: its sign is the wāw, a letter, not a vowel.":
        "Dalam {name}: tandanya ialah wāw, iaitu huruf, bukan baris.",
    "In {name}: a dual, whose sign is the alif.":
        "Dalam {name}: isim muthanna, tandanya ialah alif.",
    "In {name}: its sign is the yāʾ, a letter, not a vowel.":
        "Dalam {name}: tandanya ialah yāʾ, iaitu huruf, bukan baris.",
    "In {name}: its sign is the nūn after its subject pronoun.":
        "Dalam {name}: tandanya ialah nūn selepas kata ganti nama pelakunya.",
    "In {name}: its sign is a letter dropped from its end.":
        "Dalam {name}: tandanya ialah satu huruf yang digugurkan daripada hujungnya.",
    "In {name}: its sign is sukūn, no vowel at all.":
        "Dalam {name}: tandanya ialah sukūn, tanpa sebarang baris.",
    "Its ending is kasra, yet it is in naṣb: a sound feminine plural shows naṣb by kasra.":
        "Baris akhirnya ialah kasrah, namun ia dalam keadaan naṣb: jamak muannas salim menunjukkan naṣb dengan kasrah.",
    "Its ending is fatḥa, yet it is in khafḍ: a noun that takes no tanwīn shows khafḍ by fatḥa.":
        "Baris akhirnya ialah fatḥa, namun ia dalam keadaan khafḍ: isim yang tidak menerima tanwīn menunjukkan khafḍ dengan fatḥa.",
    "Its ending is {sign}: {name}.":
        "Baris akhirnya ialah {sign}: {name}.",
    "Masculine: no sign of the feminine, and the masculine needs none.":
        "Muzakkar: tiada tanda muannas, dan muzakkar tidak memerlukan apa-apa.",
    "Feminine, with the tāʾ at its end.":
        "Muannas, dengan tāʾ di hujungnya.",
    "Feminine: a plural in -āt.":
        "Muannas: kata jamak berakhiran -āt.",
    "Feminine: a dual of a feminine word.":
        "Muannas: muthanna bagi perkataan muannas.",
    "Feminine, with no sign at all: a feminine learned with the word.":
        "Muannas tanpa sebarang tanda: muannas yang dipelajari bersama perkataannya.",
    "Singular: one.":
        "Mufrad: satu.",
    "Dual: two. Its sign is the alif in rafʿ and the yāʾ in naṣb and khafḍ.":
        "Muthanna: dua. Tandanya ialah alif dalam rafʿ dan yāʾ dalam naṣb dan khafḍ.",
    "Plural: a sound masculine plural, -ūna in rafʿ and -īna in naṣb and khafḍ.":
        "Jamak: muzakkar salim, -ūna dalam rafʿ dan -īna dalam naṣb dan khafḍ.",
    "Plural: a sound feminine plural in -āt.":
        "Jamak: muannas salim dengan akhiran -āt.",
    "Plural: a broken plural, its inside changed rather than an ending added.":
        "Jamak: jamak taksir, bentuk dalamannya berubah dan bukannya ditambah akhiran.",
    "Definite: a pronoun, the first of the five kinds of definite.":
        "Makrifah: kata ganti nama, jenis pertama daripada lima jenis makrifah.",
    "Definite: a proper name.":
        "Makrifah: nama khas.",
    "Definite: a demonstrative.":
        "Makrifah: kata tunjuk.",
    "Definite: a relative noun, which Ibn Hishām counts among the definite.":
        "Makrifah: isim mawsul, yang Ibn Hishām mengira sebagai salah satu isim makrifah.",
    "Definite: it has al-.":
        "Makrifah: ia mempunyai al-.",
    "Definite: it is annexed to a definite word, a pronoun joined to it or the word after it, and takes its definiteness.":
        "Makrifah: ia disandarkan kepada perkataan makrifah, iaitu kata ganti nama yang bersambung dengannya atau perkataan selepasnya, lalu mengambil sifat makrifahnya.",
    "Indefinite: it is annexed to an indefinite word, and stays indefinite.":
        "Nakirah: ia disandarkan kepada perkataan nakirah, dan kekal nakirah.",
    "Indefinite: it has tanwīn, and no al-.":
        "Nakirah: ia mempunyai tanwīn dan tiada al-.",
    "Indefinite: it has no al-, and its nūn shows it is not annexed.":
        "Nakirah: ia tidak mempunyai al-, dan nūn-nya menunjukkan bahawa ia tidak disandarkan.",
    "An adjective takes the state of the noun it describes.":
        "Naʿt mengambil keadaan isim yang diterangkannya.",
    "Joined by a particle of ʿaṭf, it takes the state of the word it is joined to.":
        "Disambungkan dengan huruf ʿaṭf, ia mengambil keadaan perkataan yang disambungkannya.",
    "The second term of an iḍāfa is always in khafḍ.":
        "Unsur kedua dalam iḍāfa sentiasa dalam keadaan khafḍ.",
    "The first term of an iḍāfa: its state comes from its place in the sentence.":
        "Unsur pertama dalam iḍāfa: keadaannya ditentukan oleh kedudukannya dalam ayat.",
    "The speaker":
        "Penutur",
    "The one spoken to":
        "Orang yang diajak bercakap",
    "Someone absent":
        "Orang yang tidak hadir",
    "I":
        "saya",
    "we":
        "kami",
    "you, one man":
        "kamu, seorang lelaki",
    "you, one woman":
        "kamu, seorang perempuan",
    "you two":
        "kamu berdua",
    "you, men":
        "kamu semua, lelaki",
    "you, women":
        "kamu semua, perempuan",
    "he":
        "dia, lelaki",
    "she":
        "dia, perempuan",
    "they two":
        "mereka berdua",
    "they, men":
        "mereka, lelaki",
    "they, women":
        "mereka, perempuan",
    "my, me":
        "milikku, aku",
    "our, us":
        "milik kami, kami",
    "your, one man":
        "milikmu, seorang lelaki",
    "your, one woman":
        "milikmu, seorang perempuan",
    "your, two":
        "milik kamu berdua",
    "your, men":
        "milik kamu semua, lelaki",
    "your, women":
        "milik kamu semua, perempuan",
    "his, him":
        "miliknya, dia, lelaki",
    "her":
        "miliknya, dia, perempuan",
    "their, two":
        "milik mereka berdua",
    "their, them, men":
        "milik mereka, mereka, lelaki",
    "their, them, women":
        "milik mereka, mereka, perempuan",
    "In khafḍ: the noun before it is annexed to it.":
        "Dalam khafḍ: isim sebelumnya disandarkan kepadanya.",
    "In khafḍ: a particle of khafḍ governs it.":
        "Dalam khafḍ: ia dikuasai oleh huruf khafḍ.",
    "Built on ḍamma: a proper name, called on its own.":
        "Mabnī atas ḍamma: nama khas yang dipanggil secara tersendiri.",
    "Built on ḍamma: one particular thing called, with no tanwīn.":
        "Mabnī atas ḍamma: satu benda tertentu yang dipanggil, tanpa tanwīn.",
    "Naṣb: it is annexed, to the word after it or to a pronoun.":
        "Naṣb: ia disandarkan pada perkataan selepasnya atau pada kata ganti nama.",
    "Naṣb, with tanwīn: not annexed, but not one particular thing either.":
        "Naṣb, dengan tanwīn: tidak disandarkan, tetapi juga bukan sesuatu yang tertentu.",
    "By a particle: a particle of khafḍ comes before it.":
        "Kerana huruf: huruf khafḍ datang sebelumnya.",
    "By iḍāfa: the noun before it is annexed to it.":
        "Kerana iḍāfa: isim sebelumnya disandarkan kepadanya.",
    "Following: it takes the khafḍ of the word it follows, as an adjective or joined by wa-.":
        "Mengikut: ia mengambil khafḍ perkataan yang diikutinya, sama ada sebagai naʿt atau disambung dengan wa-.",
    "Pointing at one, feminine.":
        "Menunjuk kepada satu, muannas.",
    "Pointing at two.":
        "Menunjuk kepada dua.",
    "Pointing at many.":
        "Menunjuk kepada banyak.",
    "Pointing at one, masculine.":
        "Menunjuk kepada satu, muzakkar.",
    "Far: it has the kāf.":
        "Jauh: ia mempunyai kāf.",
    "Near: no kāf.":
        "Dekat: tiada kāf.",
    "A particle: hal is Ibn Hishām’s own example of one, taking no sign of the noun or the verb.":
        "Huruf: hal ialah contoh huruf daripada Ibn Hishām sendiri, yang tidak menerima sebarang tanda isim atau fiil.",
    "A particle: the a- of asking, joined to the front of the word.":
        "Huruf: a- pertanyaan, yang dicantumkan pada awal perkataan.",
    "A noun: man, “who?”, mabnī, keeping its sukūn.":
        "Isim: man, “siapa?”, mabnī, mengekalkan sukūn.",
    "A noun: kam, “how many?”, mabnī, keeping its sukūn.":
        "Isim: kam, “berapa?”, mabnī, mengekalkan sukūn.",
    "A noun: mā, “what?”, the partner of man in asking.":
        "Isim: mā, “apa?”, pasangan man dalam pertanyaan.",
    "A noun: mā, “what?”, with dhā after it.":
        "Isim: mā, “apa?”, diikuti dengan dhā.",
    "A noun: ayy, “which?”: it takes the noun’s endings.":
        "Isim: ayy, “yang mana?”: ia menerima akhiran isim.",
    "Shared: the same word for one or many, masculine or feminine.":
        "Dikongsi: perkataan yang sama untuk satu atau banyak, muzakkar atau muannas.",
    "Its own form: this one is for one feminine.":
        "Bentuknya sendiri: yang ini adalah untuk satu muannas.",
    "Its own form: this one is for one masculine.":
        "Bentuknya sendiri: yang ini untuk satu muzakkar.",
    "Its own form: this one is for women.":
        "Bentuknya sendiri: yang ini untuk perempuan.",
    "Its own form: this one is for men.":
        "Bentuknya sendiri: yang ini untuk lelaki.",
    "Its own form: this one is for two.":
        "Bentuknya sendiri: yang ini untuk dua.",
    "Iḍāfa: a noun in khafḍ after a noun with neither al- nor tanwīn, “the … of …”.":
        "Iḍāfa: isim dalam khafḍ selepas isim tanpa al- dan tanwīn, “... milik ...”.",
    "Naʿt: an adjective after its noun, in the same state.":
        "Naʿt: sifat yang datang selepas isimnya, dalam keadaan yang sama.",
    "ʿAṭf: joined to the word before by a particle, in the same state.":
        "ʿAṭf: disambungkan kepada perkataan sebelumnya dengan huruf, dalam keadaan yang sama.",
    "The article al-: itself a particle. It marks the word it joins as a noun.":
        "Artikel al-: ia sendiri ialah huruf. Ia menandakan perkataan yang disambungkannya sebagai isim.",
    "A particle of khafḍ: the noun after it is in khafḍ.":
        "Huruf khafḍ: isim selepasnya berada dalam keadaan khafḍ.",
    "Wa-, “and”: a particle. It joins words and takes no sign of its own.":
        "Wa-, “dan”: huruf. Ia menghubungkan perkataan dan tidak mempunyai tanda tersendiri.",
    "Lā, “not”: a particle of negation.":
        "Lā, “tidak”: huruf nafi.",
    "A particle: it takes neither the noun’s signs nor the verb’s.":
        "Huruf: ia tidak menerima tanda isim mahupun tanda fiil.",
    "A command. Ibn Ājurrūm’s four signs do not cover the command; it is a verb by its meaning.":
        "Satu perintah. Empat tanda Ibn Ājurrūm tidak merangkumi perintah; dari segi maknanya, ia ialah fiil.",
    "A past verb: it would take qad, as in qad anʿama.":
        "Fiil lampau: ia boleh menerima qad, seperti dalam qad anʿama.",
    "A present verb: it would take sa- or qad.":
        "Fiil kini: ia boleh menerima sa- atau qad.",
    "A pronoun, and pronouns are nouns.":
        "Kata ganti, dan kata ganti ialah isim.",
    "A relative noun, “those who”: a noun.":
        "Isim mawsul, “mereka yang”: isim.",
    "A noun: it has taken the article al-.":
        "Isim: ia telah menerima kata sandang al-.",
    "A noun: it comes after a particle of khafḍ.":
        "Isim: ia datang selepas huruf khafḍ.",
    "A noun: its ending is khafḍ, the genitive -i.":
        "Isim: baris akhirnya khafḍ, genitif -i.",
    "A noun: none of the four signs shows here, but it would take al-.":
        "Isim: tiada satu pun daripada empat tanda itu kelihatan di sini, tetapi isim ini boleh menerima al-.",
    "Kayfa, matā, ayna, ayyāna: nouns as well":
        "Kayfa, matā, ayna, ayyāna: isim juga",
    "Annā, “how?, from where?”, also asks; Mughnī names it only in another scholar's view, so the practice still leaves it out.":
        "Annā, “bagaimana?, dari mana?”, juga digunakan untuk bertanya; Mughnī hanya menyebutnya dalam pandangan seorang ulama lain, maka latihan ini tetap tidak memasukkannya.",
    "Kayfa takfurūna bi-llāhi, “how can you disbelieve in God?”: kayfa, a noun.":
        "Kayfa takfurūna bi-llāhi, “bagaimana kamu boleh kufur kepada Allah?”: kayfa ialah isim.",
    "Matā naṣru llāhi, “when is God's help?”: matā, a noun.":
        "Matā naṣru llāhi, “bilakah pertolongan Allah?”: matā ialah isim.",
    "Fa-ayna tadhhabūna, “so where are you going?”: ayna, a noun.":
        "Fa-ayna tadhhabūna, “maka ke manakah kamu semua pergi?”: ayna ialah isim.",
    "Yasʾalūna ayyāna yawmu l-dīni, “they ask, when is the Day of Judgement?”: ayyāna, a noun.":
        "Yasʾalūna ayyāna yawmu l-dīni, “mereka bertanya, bilakah Hari Pembalasan?”: ayyāna ialah isim.",
    "The Vocative":
        "Nida (seruan)",
    "A noun: kayfa, “how?”. Mughnī al-Labīb: a particle of khafḍ can come before it.":
        "Isim: kayfa, “bagaimana?”. Mughnī al-Labīb: huruf khafḍ boleh datang sebelumnya.",
    "A noun: matā, “when?”. Mughnī al-Labīb calls it a noun of asking.":
        "Isim: matā, “bila?”. Mughnī al-Labīb menyebutnya isim istifham.",
    "A noun: ayna, “where?”. Mughnī al-Labīb counts it among the nouns of asking.":
        "Isim: ayna, “di mana?”. Mughnī al-Labīb menggolongkannya sebagai salah satu isim istifham.",
    "A noun: ayyāna, “when?”. Mughnī al-Labīb counts it among the nouns of asking.":
        "Isim: ayyāna, “bila?”. Mughnī al-Labīb menggolongkannya sebagai salah satu isim istifham.",
    "Roots and patterns":
        "Akar dan wazan",
    "Weigh a word against f-ʿ-l, and tell the three patterns of the bare three-letter past verb apart: faʿala, faʿila and faʿula.":
        "Timbang sesuatu perkataan dengan f-ʿ-l, dan bezakan tiga wazan fiil lampau tiga huruf tanpa imbuhan: faʿala, faʿila dan faʿula.",
    "Is each highlighted past verb on faʿala, faʿila or faʿula?":
        "Adakah setiap fiil lampau yang diserlahkan berwazan faʿala, faʿila atau faʿula?",
    "One word, many words":
        "Satu perkataan, banyak perkataan",
    "Al-ʿālamīna, “the worlds”: ʿ-l-m.":
        "Al-ʿālamīna, “alam-alam”: ʿ-l-m.",
    "ʿAllama bi-l-qalami, “He taught by the pen”: ʿ-l-m.":
        "ʿAllama bi-l-qalami, “Dia mengajar dengan pena”: ʿ-l-m.",
    "Mā lam yaʿlam, “what he did not know”: ʿ-l-m.":
        "Mā lam yaʿlam, “apa yang dia tidak tahu”: ʿ-l-m.",
    "The scale: fāʾ, ʿayn, lām":
        "Timbangan: fāʾ, ʿayn, lām",
    "A word is weighed on a [[wazn|scale]] made of the letters of faʿala, “he did”. Its first root letter is set against the fāʾ, the second against the ʿayn, the third against the lām. Mālik is on the pattern fāʿil: m stands where f stands, l where ʿ stands, k where l stands. A four-letter root repeats the lām: daḥraja, “he rolled”, is faʿlala.":
        "Sesuatu perkataan ditimbang pada [[wazn|timbangan]] yang dibentuk daripada huruf faʿala, “dia melakukan”. Huruf akar pertamanya dipadankan dengan fāʾ, yang kedua dengan ʿayn, dan yang ketiga dengan lām. Mālik mengikut wazan fāʿil: m menggantikan f, l menggantikan ʿ, dan k menggantikan l. Akar yang terdiri daripada empat huruf mengulang lām: daḥraja, “dia menggolekkan”, mengikut wazan faʿlala.",
    "Māliki yawmi l-dīni, “Master of the Day of Judgement”: mālik, on fāʿil.":
        "Māliki yawmi l-dīni, “Penguasa Hari Pembalasan”: mālik, mengikut wazan fāʿil.",
    "Kayfa faʿala rabbuka, “how your Lord dealt”: faʿala, the scale itself.":
        "Kayfa faʿala rabbuka, “bagaimana Tuhanmu bertindak”: faʿala, timbangan itu sendiri.",
    "Added letters weigh themselves":
        "Huruf tambahan ditimbang dengan dirinya sendiri",
    "Wa-rabbuka l-akramu, “and your Lord is the Most Generous”: akram, on afʿal.":
        "Wa-rabbuka l-akramu, “dan Tuhanmu Maha Pemurah”: akram, mengikut wazan afʿal.",
    "Ghayri l-maghḍūbi ʿalayhim, “not of those who are angered against”: maghḍūb, on mafʿūl.":
        "Ghayri l-maghḍūbi ʿalayhim, “bukan daripada mereka yang dimurkai”: maghḍūb, pada wazan mafʿūl.",
    "Three patterns for the three-letter past":
        "Tiga wazan bagi fiil lampau tiga huruf",
    "A verb whose root has a weak or a doubled letter, like qāla, ramā or radda, does not show the vowel on its ʿayn. Those come in their own lessons, so the practice leaves them out, along with the passive.":
        "Fiil yang akarnya mempunyai huruf lemah atau huruf berganda, seperti qāla, ramā atau radda, tidak menzahirkan baris pada ʿayn. Fiil-fiil tersebut dipelajari dalam pelajaran tersendiri, jadi latihan ini tidak memasukkannya, begitu juga bentuk pasif.",
    "Faʿala, “he did”: fatḥa on the ʿayn.":
        "Faʿala, “dia melakukan”: fatḥah pada ʿayn.",
    "bare form":
        "mujarrad, bentuk tanpa tambahan",
    "A verb made of its root letters alone, with nothing added: faʿala, faʿila, faʿula. A verb with letters added is mazīd.":
        "Fiil yang terdiri daripada huruf asalnya sahaja, tanpa sebarang tambahan: faʿala, faʿila, faʿula. Fiil yang ditambah huruf padanya disebut mazīd.",
    "Faʿala: fatḥa on the middle root letter.":
        "Faʿala: baris fatḥah pada huruf akar tengah.",
    "Faʿila: kasra on the middle root letter.":
        "Faʿila: baris kasrah pada huruf akar tengah.",
    "Faʿula: ḍamma on the middle root letter.":
        "Faʿula: baris ḍamma pada huruf akar tengah.",
    "Al-ḥamdu, naʿbudu, ihdinā: which of these is a noun, and which a verb? Every later question of grammar, why an ending changes, how a sentence is built, starts from sorting each word into one of three kinds, and al-Fātiḥa, which you already know by heart, is enough to learn it on.":
        "Al-ḥamdu, naʿbudu, ihdinā: yang manakah isim, dan yang manakah fiil? Setiap persoalan nahu selepas ini, sebab akhiran berubah, cara ayat dibina, bermula dengan mengelaskan setiap perkataan kepada salah satu daripada tiga jenis, dan al-Fātiḥa, yang sudah anda hafal, memadai untuk mempelajarinya.",
    "How to sort a word":
        "Cara mengelaskan sesuatu perkataan",
    "Split the written word first: a bi-, wa- or li- on the front, a pronoun like -nā or -him on the end. Each piece is a word of its own.":
        "Asingkan perkataan bertulis itu terlebih dahulu: bi-, wa- atau li- di hadapan, kata ganti nama seperti -nā atau -him di hujung. Setiap bahagian ialah perkataan tersendiri.",
    "Is it a noun? Look for al-, tanwīn, a khafḍ ending, or a particle of khafḍ or of oath just before it. A pronoun is a noun too.":
        "Adakah ia isim? Cari al-, tanwīn, akhiran khafḍ, atau huruf khafḍ atau huruf sumpah tepat sebelumnya. Kata ganti nama juga ialah isim.",
    "Is it a verb? Ask whether it could take qad, sa- or sawfa, or end in a -t with no vowel. A command is a verb, though it takes none of them.":
        "Adakah ia fiil? Tanyakan sama ada ia boleh menerima qad, sa- atau sawfa, atau berakhir dengan -t tanpa baris. Kata perintah ialah fiil, walaupun tidak menerima satu pun daripadanya.",
    "Neither? Then it is a particle.":
        "Bukan kedua-duanya? Maka ia ialah huruf.",
    "Speech leaves a complete sense; a single word on its own usually does not.":
        "Ucapan memberikan makna yang lengkap; satu perkataan sahaja biasanya tidak.",
    "Every word is a noun, a verb or a particle, and there is no fourth kind.":
        "Setiap perkataan ialah isim, fiil atau huruf, dan tiada jenis yang keempat.",
    "The noun and the verb each have signs; a particle is what has neither.":
        "Isim dan fiil masing-masing mempunyai tanda; huruf ialah yang tidak mempunyai tanda kedua-duanya.",
    "Count as the grammarians do: one written word can hold two or three words.":
        "Kira seperti yang dilakukan ahli nahu: satu perkataan bertulis boleh mengandungi dua atau tiga perkataan.",
    "In grammar, [[kalam]], speech, means words that leave the listener with a complete sense. Ibn Ājurrūm sets four conditions on it. It is an [[lafz|utterance]], made of sounds with letters. It is [[murakkab|composed]] of more than one word. It is [[mufid]]: it leaves a complete sense. And it is so [[wad|by convention]], the way the language was set.":
        "Dalam nahu, [[kalam]], iaitu ucapan, bermaksud kata-kata yang memberikan makna yang lengkap kepada pendengar. Ibn Ājurrūm menetapkan empat syarat baginya. Ia ialah [[lafz|lafaz]], iaitu bunyi yang terdiri daripada huruf. Ia [[murakkab|tersusun]] daripada lebih daripada satu perkataan. Ia [[mufid]]: memberikan makna yang lengkap. Dan ia begitu [[wad|mengikut ketetapan]], iaitu cara bahasa itu ditetapkan.",
    "Speech is built from words, and a single word, a [[kalima]], is usually not yet speech: on its own it leaves no complete sense, unless the rest is understood. Ibn Hishām defines it simply as “a single utterance”.":
        "Ucapan dibina daripada perkataan, dan satu perkataan, iaitu [[kalima]], biasanya belum lagi ucapan: dengan sendirinya ia tidak memberikan makna yang lengkap, melainkan bahagian selebihnya difahami. Ibn Hishām mentakrifkannya secara ringkas sebagai “satu lafaz”.",
    "Every word is one of three kinds: an [[ism]], a noun; a [[fil]], a verb; or a [[harf]], a particle “that comes for a meaning”. There is no fourth kind, so whatever word you meet in the Qurʾān or in al-Shāfiʿī's Risāla, you only ever have three answers to choose from. The next steps show how to tell them apart.":
        "Setiap perkataan ialah salah satu daripada tiga jenis: [[ism]], isim; [[fil]], fiil; atau [[harf]], huruf “yang datang untuk sesuatu makna”. Tiada jenis keempat, jadi apa jua perkataan yang anda temui dalam al-Qurʾān atau dalam Risāla al-Shāfiʿī, anda hanya mempunyai tiga jawapan untuk dipilih. Langkah seterusnya menunjukkan cara membezakan ketiga-tiganya.",
    "Al-ṣirāṭa, “the path”: a noun.":
        "Al-ṣirāṭa, “jalan”: isim.",
    "Nastaʿīnu, “we ask for help”: a verb.":
        "Nastaʿīnu, “kami memohon pertolongan”: fiil.",
    "Lā, “not”: a particle.":
        "Lā, “tidak”: huruf.",
    "A particle of khafḍ marks the word after it as a noun. Ibn Ājurrūm names nine: min, ilā, ʿan, ʿalā, fī, rubba, bi-, ka- and li-. Three of them, bi-, ka- and li-, are a single letter written onto the front of the next word, so look for them inside a written word, not only before it.":
        "Huruf khafḍ menandakan bahawa perkataan selepasnya ialah isim. Ibn Ājurrūm menyenaraikan sembilan: min, ilā, ʿan, ʿalā, fī, rubba, bi-, ka- dan li-. Tiga daripadanya, bi-, ka- dan li-, terdiri daripada satu huruf yang ditulis pada awal perkataan seterusnya, jadi carilah huruf-huruf itu di dalam perkataan bertulis, bukan hanya sebelum perkataan itu.",
    "The particles of oath are wa-, bi- and ta-, as in wa-llāhi, “by God”; ta- comes only before Allāh, as in ta-llāhi. A word after any of them is a noun for that reason alone.":
        "Huruf sumpah ialah wa-, bi- dan ta-, seperti dalam wa-llāhi, “demi Allah”; ta- hanya hadir sebelum Allāh, seperti dalam ta-llāhi. Perkataan selepas mana-mana huruf tersebut ialah isim semata-mata kerana sebab itu.",
    "Wa-l-ʿaṣri, “by the time”: after the wa- of oath, so ʿaṣr is a noun.":
        "Wa-l-ʿaṣri, “demi masa”: selepas wa- sumpah, jadi ʿaṣr ialah isim.",
    "A trap: the tāʾ of anʿamta is not the verb's sign. It carries a vowel and is the subject, “you”: a pronoun, and a word of its own. The sign is a tāʾ with no vowel, as in qālat, “she said”. Ibn Hishām even counts a tāʾ like anʿamta's, as in ḍarabtu, “I struck”, among the signs of the noun.":
        "Perangkap: tāʾ pada anʿamta bukan tanda fiil. Tāʾ itu berbaris dan ialah subjek, “Engkau”: kata ganti nama, dan perkataan tersendiri. Tandanya ialah tāʾ tanpa baris, seperti pada qālat, “dia (perempuan) berkata”. Ibn Hishām malah mengira tāʾ seperti pada anʿamta, contohnya ḍarabtu, “aku memukul”, antara tanda-tanda isim.",
    "If you speak Malay or Indonesian, you already know the root ʿ-l-m: ilmu, alim, ulama and maklumat all come from it. Arabic builds its words this way, a root poured into a pattern. Learn to see the two apart and a new word often arrives with its meaning half known; it is also how Arabic dictionaries, and the Roots part of this site, are ordered.":
        "Jika anda bertutur dalam bahasa Melayu atau Indonesia, anda sudah mengenali akar ʿ-l-m: ilmu, alim, ulama dan maklumat semuanya berasal daripadanya. Bahasa Arab membina perkataannya dengan cara ini: akar yang dituangkan ke dalam wazan. Apabila anda dapat membezakan kedua-duanya, perkataan baharu sering datang dengan separuh maknanya sudah diketahui; begitu juga kamus bahasa Arab, dan bahagian Akar kata di laman ini, disusun.",
    "How to weigh a past verb":
        "Cara menimbang fiil lampau",
    "Take off what is not the verb: a fa- or wa- in front, and an ending for the doer behind, such as -at, -tu, -ū or -nā.":
        "Buang apa yang bukan fiil: fa- atau wa- di hadapan, dan akhiran bagi pelaku di belakang, seperti -at, -tu, -ū atau -nā.",
    "Find the three root letters and set them against f, ʿ and l.":
        "Cari tiga huruf akar dan padankan dengan f, ʿ dan l.",
    "Read the vowel on the middle one, the letter at the ʿayn: fatḥa is faʿala, kasra is faʿila, ḍamma is faʿula.":
        "Baca baris pada huruf tengah, iaitu huruf pada kedudukan ʿayn: fatḥa bermakna faʿala, kasra bermakna faʿila, ḍamma bermakna faʿula.",
    "If the middle letter is a long ā, or the last two are one doubled letter, the vowel cannot be seen: such verbs wait for their own lesson.":
        "Jika huruf tengah ialah ā panjang, atau dua huruf terakhir membentuk satu huruf berganda, barisnya tidak dapat dilihat: fiil seperti ini menunggu pelajaran khusus.",
    "Many words grow from one root, usually of three letters, that stays through all of them.":
        "Banyak perkataan terbentuk daripada satu akar kata, biasanya terdiri daripada tiga huruf, yang kekal dalam kesemuanya.",
    "A pattern weighs a word against f-ʿ-l; a letter that is not of the root stands in it as it is.":
        "Wazan menimbang perkataan dengan f-ʿ-l; huruf yang bukan daripada akar kekal di dalamnya sebagaimana adanya.",
    "The bare past verb is faʿala, faʿila or faʿula, and only the vowel on the middle root letter tells which.":
        "Fiil lampau mujarrad, tanpa tambahan, ialah faʿala, faʿila atau faʿula, dan hanya baris pada huruf akar tengah yang menentukan yang mana.",
    "[[sarf]] is the study of how one word becomes many. Al-Jurjānī defines it at the opening of his book: you turn a single word so that different words, with different meanings, are born from it. What stays through all of them is the [[asl|root]], usually three letters. ʿ-l-m runs through al-ʿālamīna, “the worlds”, ʿallama, “He taught”, and yaʿlam, “he knows”: the vowels and added letters change, the three letters stay in order.":
        "[[sarf]] ialah ilmu tentang bagaimana satu perkataan menjadi banyak. Al-Jurjānī mentakrifkannya pada awal bukunya: satu perkataan diubah supaya terhasil daripadanya perkataan-perkataan berbeza dengan makna yang berbeza. Unsur yang kekal dalam semuanya ialah [[asl|akar]], biasanya terdiri daripada tiga huruf. ʿ-l-m terdapat dalam al-ʿālamīna, “alam-alam”, ʿallama, “Dia mengajar”, dan yaʿlam, “dia tahu”: baris dan huruf tambahan berubah, tiga huruf itu kekal mengikut susunan.",
    "A letter that is not of the root goes into the pattern just as it is. Al-Jurjānī weighs ḍaraba as faʿala, and akhraja, “he brought out”, as afʿala: the root is kh-r-j, and the alif in front is added, so it stays an alif on the scale. In the same way al-akram, “the most generous”, is afʿal, its alif added; and maghḍūb, “angered”, is mafʿūl, its m and its ū added around gh-ḍ-b.":
        "Huruf yang bukan daripada akar masuk ke dalam wazan sebagaimana adanya. Al-Jurjānī menimbang ḍaraba sebagai faʿala, dan akhraja, “dia mengeluarkan”, sebagai afʿala: akarnya kh-r-j, dan alif di hadapan ialah tambahan, maka ia kekal alif pada timbangan. Begitu juga al-akram, “yang paling pemurah”, ialah afʿal, dengan alif tambahan; dan maghḍūb, “yang dimurkai”, ialah mafʿūl, dengan m dan ū ditambah di sekeliling gh-ḍ-b.",
    "The bare three-letter past verb, the [[mujarrad]], comes on one of three patterns, and a single vowel tells them apart: the vowel on the ʿayn, the middle root letter. Faʿala has fatḥa there, faʿila kasra, faʿula ḍamma. Our unvowelled copy of al-Jurjānī shows why the vowel is everything: his list reads فعل، وفعل، وفعل, three words that look the same. An ending for the doer (-at, -tu, -ū) comes after the pattern and does not change it.":
        "Fiil lampau tiga huruf tanpa tambahan, [[mujarrad]], datang dalam salah satu daripada tiga wazan, dan satu baris membezakannya: baris pada ʿayn, huruf tengah akar kata. Faʿala berbaris fatḥa di situ, faʿila kasra, faʿula ḍamma. Salinan al-Jurjānī kami yang tanpa baris menunjukkan mengapa baris itu menentukan segalanya: senarainya berbunyi فعل، وفعل، وفعل, tiga perkataan yang kelihatan sama. Akhiran pelaku (-at, -tu, -ū) hadir selepas wazan dan tidak mengubahnya.",
    "Fa-idhā bariqa l-baṣaru, “when the sight is dazzled”: the root is b-r-q, and the r, at the ʿayn, has kasra, so bariqa is faʿila.":
        "Fa-idhā bariqa l-baṣaru, “apabila penglihatan menjadi silau”: akarnya b-r-q, dan huruf r, pada kedudukan ʿayn, berbaris kasra, maka bariqa berwazan faʿila.",
    "Kabura maqtan ʿinda llāhi, “it is greatly hateful to God”: the root is k-b-r, and the b, at the ʿayn, has ḍamma, so kabura is faʿula.":
        "Kabura maqtan ʿinda llāhi, “amat dibenci oleh Allah”: akarnya k-b-r, dan huruf b, pada kedudukan ʿayn, berbaris ḍamma, maka kabura berwazan faʿula.",
    "Allāh is Allāhi in al-Fātiḥa and Allāhu in al-Ikhlāṣ. The word did not change; what came before it did. Reading Arabic means reading that last vowel as news about the word's place in the sentence, and this lesson names the four things it can say.":
        "Allāh menjadi Allāhi dalam al-Fātiḥa dan Allāhu dalam al-Ikhlāṣ. Perkataan itu tidak berubah; yang berubah ialah perkataan yang mendahuluinya. Membaca bahasa Arab bermaksud membaca baris terakhir itu sebagai petunjuk tentang kedudukan perkataan dalam ayat, dan pelajaran ini menyenaraikan empat perkara yang boleh ditunjukkannya.",
    "How to name a word's state":
        "Cara menamakan keadaan sesuatu perkataan",
    "Find the end of the word itself, before any pronoun joined to it.":
        "Tentukan hujung perkataan itu sendiri, sebelum kata ganti nama yang bersambung dengannya.",
    "Is that ending fixed, as on a pronoun, a relative noun or a command? Then there is no state to name.":
        "Adakah akhiran itu tetap, seperti pada kata ganti nama, isim mawsul atau kata perintah? Maka tiada keadaan yang perlu dinamakan.",
    "Read the last vowel: -u is rafʿ, -a is naṣb, -i is khafḍ, and no vowel on a present verb is jazm.":
        "Baca baris terakhir: -u ialah rafʿ, -a ialah naṣb, -i ialah khafḍ, dan tanpa baris pada fiil kini ialah jazm.",
    "Tanwīn doubles the vowel and reads the same: -un rafʿ, -an naṣb, -in khafḍ.":
        "Tanwīn menggandakan baris dan dibaca dengan cara yang sama: -un rafʿ, -an naṣb, -in khafḍ.",
    "Iʿrāb is the change at the end of a word, caused by what governs it.":
        "Iʿrāb ialah perubahan pada hujung sesuatu perkataan yang disebabkan oleh unsur yang mengawalnya.",
    "There are four states: rafʿ, naṣb, khafḍ and jazm. A noun never takes jazm, and a verb never takes khafḍ.":
        "Terdapat empat keadaan: rafʿ, naṣb, khafḍ dan jazm. Isim tidak menerima jazm, dan fiil tidak menerima khafḍ.",
    "A mabnī word keeps one ending wherever it stands, so it shows no state.":
        "Perkataan mabnī mengekalkan satu akhiran di mana-mana pun kedudukannya, jadi ia tidak menunjukkan keadaan.",
    "[[irab]] is the change at the ends of words, caused by the different [[amil|governors]] that come onto them; Ibn Ājurrūm adds “audibly or by assumption”. So a word's last vowel is not part of its spelling, learned once: it answers to what governs the word. By assumption means the change is there even where it cannot be heard, as on a word ending in a long -ā.":
        "[[irab]] ialah perubahan pada hujung perkataan, disebabkan oleh [[amil|ʿāmil]] berbeza yang masuk ke atasnya; Ibn Ājurrūm menambah “secara lafaz atau secara taqdir”. Jadi baris terakhir sesuatu perkataan bukan sebahagian daripada ejaannya yang dipelajari sekali: ia mengikut apa yang mempengaruhi perkataan itu. Secara taqdir bermaksud perubahan itu ada walaupun tidak dapat didengar, seperti pada perkataan yang berakhir dengan -ā panjang.",
    "Not every word's ending can change. Ibn Hishām divides words in two: a [[murab]] word's ending changes with what governs it. A [[mabni]] word keeps one ending wherever it stands, like hāʾulāʾi, “these”, always with -i. Pronouns and relative nouns are mabnī, and among verbs only the present verb has iʿrāb.":
        "Bukan semua hujung perkataan boleh berubah. Ibn Hishām membahagikan perkataan kepada dua: hujung perkataan [[murab]] berubah mengikut apa yang mempengaruhinya. Perkataan [[mabni]] mengekalkan satu hujung di mana pun ia berada, seperti hāʾulāʾi, “ini”, sentiasa dengan -i. Kata ganti nama dan isim mawsul ialah mabnī, dan antara fiil hanya fiil kini yang mempunyai iʿrāb.",
    "Al-ʿālamīna ends in -a, yet it is in khafḍ; al-ṣāliḥāti ends in -i, yet it is in naṣb. Read only the last vowel and you will be wrong about words like these. This lesson gives each state its full set of signs, letters as well as vowels.":
        "Al-ʿālamīna berakhir dengan -a, namun ia dalam keadaan khafḍ; al-ṣāliḥāti berakhir dengan -i, namun ia dalam keadaan naṣb. Jika anda hanya membaca baris terakhir, anda akan tersilap tentang perkataan seperti ini. Pelajaran ini memberikan semua tanda bagi setiap keadaan, huruf dan juga baris.",
    "How to read the sign":
        "Cara membaca tanda",
    "Name how the word is built: singular or broken plural, dual, sound masculine plural, sound feminine plural, one of the five nouns, or one of the five verbs.":
        "Nyatakan binaan perkataan itu: mufrad atau jamak taksir, muthanna, jamak muzakkar salim, jamak muannas salim, salah satu isim yang lima, atau salah satu daripada lima fiil.",
    "Singular and broken plural: ḍamma, fatḥa, kasra. A sound feminine plural is the same, except that its naṣb is kasra too.":
        "Mufrad dan jamak taksir: ḍamma, fatḥa, kasra. Jamak muannas salim sama, kecuali naṣbnya juga kasra.",
    "Dual: alif in rafʿ, yāʾ in naṣb and khafḍ. Sound masculine plural: wāw in rafʿ, yāʾ in naṣb and khafḍ. The five nouns: wāw in rafʿ, alif in naṣb, yāʾ in khafḍ.":
        "Muthanna: alif untuk rafʿ, yāʾ untuk naṣb dan khafḍ. Jamak muzakkar salim: wāw untuk rafʿ, yāʾ untuk naṣb dan khafḍ. Isim yang lima: wāw untuk rafʿ, alif untuk naṣb, yāʾ untuk khafḍ.",
    "The five verbs: the nūn shows rafʿ, and losing it shows naṣb or jazm.":
        "Lima fiil: nūn menunjukkan rafʿ, dan gugurnya menunjukkan naṣb atau jazm.",
    "If the ending cannot carry its vowel, as with a final alif or an unwritten “my”, the state is there by assumption.":
        "Jika hujung perkataan tidak dapat memikul barisnya, seperti alif di hujung atau “-ku” yang tidak ditulis, keadaannya tetap ada secara taqdir.",
    "A state is shown by a vowel or by a letter, depending on how the word is built.":
        "Keadaan ditunjukkan oleh baris atau huruf, bergantung pada binaan perkataan.",
    "Wāw, alif and nūn can show rafʿ; yāʾ can show naṣb and khafḍ; kasra shows naṣb on a sound feminine plural.":
        "Wāw, alif dan nūn boleh menunjukkan rafʿ; yāʾ boleh menunjukkan naṣb dan khafḍ; kasra menunjukkan naṣb pada jamak muannas salim.",
    "Where the ending cannot carry its vowel, the state is still there, by assumption.":
        "Apabila hujung perkataan tidak dapat memikul barisnya, keadaannya tetap ada, secara taqdir.",
    "Lam yalid: lam puts the verb in jazm, and its last letter, the d, is sound, so the sign is sukūn.":
        "Lam yalid: lam menjadikan fiil itu jazm, dan huruf terakhirnya, iaitu d, ialah huruf sahih, maka tandanya sukūn.",
    "Tabbat yadā: why does the verb end in -t when no woman is in the sentence? Because yad, “hand”, is feminine, and a verb and an adjective follow the gender of their noun. Seeing gender is how you see which words in an āya belong together.":
        "Tabbat yadā: mengapakah fiil berakhir dengan -t sedangkan tiada perempuan dalam ayat itu? Kerana yad, “tangan”, ialah muannas, dan fiil serta naʿt mengikut jantina isimnya. Dengan melihat jantina, anda melihat perkataan mana dalam sesuatu āya yang saling berkaitan.",
    "How to decide gender":
        "Cara menentukan jantina",
    "Look at the end of the noun: a tāʾ, an added -āt, or the alif of the feminine usually marks a feminine.":
        "Lihat hujung isim: tāʾ, tambahan -āt atau alif taʾnīth biasanya menandakan muannas.",
    "No sign? Look around it: a verb with the -t before it, or a feminine adjective after it, shows a feminine.":
        "Tiada tanda? Lihat sekelilingnya: fiil sebelumnya yang berakhir dengan -t, atau naʿt muannas selepasnya, menunjukkan muannas.",
    "Some feminines, like nār, carry no sign at all; they are learned with the word.":
        "Sesetengah muannas, seperti nār, langsung tiada tanda; yang begitu dipelajari bersama perkataannya.",
    "A name with a tāʾ may still be a man's, like Ṭalḥa: the sign marks the word, not the person.":
        "Nama yang berakhir dengan tāʾ masih boleh merujuk kepada lelaki, seperti Ṭalḥa: tanda itu menandakan perkataan, bukan orangnya.",
    "Every noun is masculine or feminine, and only the feminine usually carries a sign.":
        "Setiap isim ialah muzakkar atau muannas, dan biasanya hanya muannas yang mempunyai tanda.",
    "Some feminines carry no sign, and some words with a sign name men.":
        "Sesetengah muannas tiada tanda, dan sesetengah perkataan yang bertanda ialah nama lelaki.",
    "A verb usually takes the -t for a feminine doer, and may leave it with a figurative one.":
        "Fiil biasanya menerima akhiran -t apabila pelakunya muannas, dan boleh menggugurkannya jika pelakunya majazi.",
    "An adjective follows its noun's gender.":
        "Naʿt mengikut jantina isimnya.",
    "Every noun is [[mudhakkar|masculine]] or [[muannath|feminine]]. The masculine has no sign of its own. The feminine usually has one, most often a tāʾ added at the end: al-Jurjānī counts it among the added letters, in the plural, as in ḍāribāt, and in the singular.":
        "Setiap isim ialah [[mudhakkar|muzakkar]] atau [[muannath|muannas]]. Muzakkar tiada tanda tersendiri. Muannas biasanya bertanda, paling kerap tāʾ yang ditambah di hujung: al-Jurjānī mengiranya antara huruf tambahan, dalam jamak, seperti ḍāribāt, dan dalam mufrad.",
    "A sign belongs to the word, not to what it names. Among the names Ibn Hishām lists, Fāṭima and Ṭalḥa end in tāʾ; Zaynab has no sign; Salmā and Ṣaḥrāʾ end in the [[alif_tanith|alif of the feminine]], short or long. Ṭalḥa is a man's name, and Zaynab a woman's: so the sign marks the word, and some feminines carry none. Those are learned with the word.":
        "Tanda ialah milik perkataan, bukan milik apa yang dinamainya. Antara nama yang disenaraikan Ibn Hishām, Fāṭima dan Ṭalḥa berakhir dengan tāʾ; Zaynab tiada tanda; Salmā dan Ṣaḥrāʾ berakhir dengan [[alif_tanith|alif taʾnīth]], pendek atau panjang. Ṭalḥa ialah nama lelaki, dan Zaynab nama perempuan: jadi tanda itu menandai perkataan, dan ada muannas yang tidak bertanda. Yang begitu dipelajari bersama perkataannya.",
    "Ḥammālata has the tāʾ and is feminine. But al-Jurjānī gives Ḥamza and Ṭalḥa, men's names, among the words that take it: the tāʾ alone does not make a woman.":
        "Ḥammālata mempunyai tāʾ dan ialah muannas. Namun al-Jurjānī menyenaraikan Ḥamza dan Ṭalḥa, nama lelaki, antara perkataan yang menerimanya: tāʾ sahaja tidak menjadikan seseorang itu perempuan.",
    "Yadā, “the two hands”: yad is feminine with no sign, and its dual keeps that gender.":
        "Yadā, “dua tangan”: yad ialah muannas tanpa tanda, dan muthannanya mengekalkan jantina itu.",
    "Arabic has a form for exactly two, yadā, “two hands”, and three ways of making a plural. Each changes how the word shows its state, so knowing a noun's number is half of reading its ending.":
        "Bahasa Arab mempunyai bentuk khusus untuk tepat dua, yadā, “dua tangan”, dan tiga cara membentuk jamak. Setiap satunya mengubah cara perkataan menunjukkan keadaannya, jadi mengetahui bilangan isim ialah separuh daripada membaca hujungnya.",
    "How to tell the number":
        "Cara menentukan bilangan",
    "Ends in -āni or -ayni, or in -ā or -ay when annexed? A dual.":
        "Berakhir dengan -āni atau -ayni, atau dengan -ā atau -ay apabila diidafahkan? Muthanna.",
    "Ends in -ūna or -īna, with the singular whole inside? A sound masculine plural.":
        "Berakhir dengan -ūna atau -īna, dengan bentuk tunggalnya kekal utuh? Jamak muzakkar salim.",
    "Has -āt added to its singular, as ṣāliḥa becomes ṣāliḥāt? A sound feminine plural.":
        "Adakah -āt ditambahkan pada bentuk tunggalnya, seperti ṣāliḥa menjadi ṣāliḥāt? Muannas salim.",
    "Means many but has no plural ending, its inside changed? A broken plural: set it beside its singular.":
        "Maksudnya banyak tetapi tiada akhiran jamak; bentuk dalamannya berubah? Jamak taksir: letakkan di sebelah bentuk mufradnya.",
    "None of these? Singular.":
        "Tiada satu pun daripada ini? Mufrad.",
    "A noun is singular, dual or plural, and the dual is its own form.":
        "Isim itu mufrad, muthanna atau jamak, dan muthanna mempunyai bentuk tersendiri.",
    "The dual and the sound masculine plural add endings whose letters show the state.":
        "Muthanna dan jamak muzakkar salim menambah akhiran yang hurufnya menunjukkan keadaan.",
    "The sound feminine plural adds -āt; the broken plural changes the inside and is learned with each word.":
        "Jamak muannas salim menambah -āt; jamak taksir mengubah bahagian dalam dan perlu dipelajari bersama setiap perkataan.",
    "A noun is [[mufrad|singular]], [[muthanna|dual]] or plural. Arabic counts two apart from many, so “two hands” is its own form. Number matters for reading because it decides how a noun shows its state: Ibn Ājurrūm sorts words into those that show it by vowels and those that show it by letters, and the dual and the sound masculine plural are among the second.":
        "Isim itu [[mufrad|mufrad]] (tunggal), [[muthanna|muthanna]] (dua), atau jamak. Bahasa Arab mengira dua berasingan daripada banyak, maka “dua tangan” mempunyai bentuknya sendiri. Bilangan penting untuk membaca kerana ia menentukan cara isim menunjukkan keadaannya: Ibn Ājurrūm membahagikan perkataan kepada yang menunjukkannya dengan baris dan yang menunjukkannya dengan huruf, dan muthanna serta jamak muzakkar salim termasuk kumpulan kedua.",
    "When a dual is annexed to the noun after it, its nūn goes: yadāni, “two hands”, becomes yadā abī lahab, “the two hands of Abū Lahab”. Ibn Hishām gives the rule: annexation never comes together with tanwīn, or with a nūn that follows the sign of iʿrāb.":
        "Apabila muthanna disandarkan kepada isim selepasnya, nūnnya gugur: yadāni, “dua tangan”, menjadi yadā abī lahab, “kedua-dua tangan Abū Lahab”. Ibn Hishām memberi kaedahnya: idafah tidak pernah berhimpun dengan tanwīn, atau dengan nūn yang datang selepas tanda iʿrāb.",
    "Aqṭāri, “the regions”: its singular is quṭr, and the plural rebuilds it with an a- in front and an ā inside. In khafḍ by kasra.":
        "Aqṭāri, “penjuru-penjuru”: mufradnya quṭr, dan jamaknya membinanya semula dengan a- di hadapan dan ā di dalam. Dalam khafḍ dengan kasra.",
    "Namāriqu, “cushions”: its singular is numruqa. Nothing is added at the end; the inside is remade.":
        "Namāriqu, “bantal-bantal sandaran”: mufradnya numruqa. Tiada apa-apa ditambah di hujung; bahagian dalamnya dibentuk semula.",
    "Ḥablun is “a rope”, any rope; al-ḥaṭabi is “the firewood”, one in particular. English shows this with “a” and “the”; Arabic shows it on the noun itself, and an adjective must match it, so you need it wherever a noun is described.":
        "Ḥablun bermaksud “seutas tali”, mana-mana tali; al-ḥaṭabi bermaksud “kayu api itu”, yang tertentu. Bahasa Melayu tidak mempunyai kata sandang seperti itu; bahasa Arab menunjukkannya pada isim itu sendiri, dan naʿt mesti sepadan dengannya, jadi anda memerlukannya setiap kali sesuatu isim disifatkan.",
    "How to decide":
        "Cara menentukan",
    "Al- on the front? Definite.":
        "Al- di hadapan? Makrifah.",
    "A pronoun, a proper name, a pointing word like hādhā, or a relative like alladhī? Definite.":
        "Kata ganti nama, nama khas, kata tunjuk seperti hādhā, atau isim mawsul seperti alladhī? Makrifah.",
    "Annexed to the word after it? It takes that word's definiteness.":
        "Disandarkan kepada perkataan selepasnya? Ia mengikut makrifah atau nakirah perkataan itu.",
    "Otherwise, could it take al-? Then it is indefinite, and tanwīn is usually the clue.":
        "Jika tidak, bolehkah ia menerima al-? Maka ia ialah nakirah, dan tanwīn biasanya menjadi petunjuk.",
    "An indefinite noun fits any one of its kind; a definite noun points to one in particular.":
        "Isim nakirah merujuk kepada mana-mana satu daripada jenisnya; isim makrifah merujuk kepada satu yang tertentu.",
    "The definite are the pronoun, the proper name, the pointing word, the noun with al-, the relative noun, and a noun annexed to any of them.":
        "Isim makrifah ialah kata ganti nama, nama khas, kata tunjuk, isim dengan al-, isim mawsul, dan isim yang disandarkan kepada mana-mana daripadanya.",
    "Tanwīn usually marks an indefinite noun, and al- never goes with it.":
        "Tanwīn biasanya menandakan isim nakirah, dan al- tidak pernah digunakan bersamanya.",
    "Aḥadun, “one”: it could take al-, as al-aḥad, so by the test it is indefinite.":
        "Aḥadun, “satu”: ia boleh menerima al-, seperti al-aḥad, maka berdasarkan ujian itu, ia ialah nakirah.",
    "A sixth kind: the relative":
        "Jenis keenam: isim mawsul",
    "The [[mawsul|relative noun]] is definite too: alladhī, allatī, “who, which”, and their duals and plurals. Ibn Ājurrūm lists five kinds of definite; Ibn Hishām counts this as a sixth.":
        "[[mawsul|isim mawsul]] juga makrifah: alladhī, allatī, “yang”, serta bentuk muthanna dan jamaknya. Ibn Ājurrūm menyenaraikan lima jenis makrifah; Ibn Hishām mengiranya sebagai jenis keenam.",
    "Not every annexation makes definite. The ordinary kind, Ibn Hishām says, gives definiteness or narrows the meaning. But when a describing word, such as a participle, is annexed to the word it governs, the annexation is only verbal: it lightens the phrase and makes nothing definite. The practice leaves such words out.":
        "Bukan setiap idafah menjadikan makrifah. Jenis biasa, kata Ibn Hishām, memberikan makrifah atau menyempitkan makna. Tetapi apabila kata sifat, seperti isim fāʿil, disandarkan kepada perkataan yang diamalkannya, idafah itu hanya pada lafaz: ia meringankan ungkapan dan tidak menjadikan apa-apa makrifah. Latihan ini tidak memasukkan perkataan seperti itu.",
    "A [[muannath_haqiqi|real feminine]] is a female being; a [[muannath_majazi|figurative feminine]] is feminine only in the language, as al-shams, “the sun”, is. With a figurative feminine the verb may take the -t or leave it; Ibn Hishām's example is the first āya below. A broken plural may take it too, even a plural of men.":
        "[[muannath_haqiqi|Muannas hakiki]] ialah makhluk betina; [[muannath_majazi|muannas majazi]] muannas hanya dalam bahasa, seperti al-shams, “matahari”. Bagi muannas majazi, fiil boleh menerima -t atau meninggalkannya; contoh Ibn Hishām ialah āya pertama di bawah. Jamak taksir juga boleh menerimanya, walaupun jamak bagi lelaki.",
    "Yawmi l-dīni and al-raḥmāni l-raḥīmi look alike: two nouns side by side, the second in khafḍ. Yet one is “the Day of Judgement” and the other “the Merciful, the Compassionate”. How two words are joined tells you which one owns, which one describes, and which is simply added.":
        "Yawmi l-dīni dan al-raḥmāni l-raḥīmi kelihatan serupa: dua isim yang bersebelahan, isim kedua dalam keadaan khafḍ. Namun, satu bermaksud “Hari Pembalasan” dan satu lagi “Yang Maha Pemurah, Yang Maha Penyayang”. Cara dua perkataan disatukan menunjukkan yang mana satu memiliki, yang mana satu menerangkan, dan yang mana satu sekadar ditambahkan.",
    "How to tell the three apart":
        "Cara membezakan ketiga-tiganya",
    "Look between the two words: a particle such as wa- or fa-? Then it is ʿaṭf, and the second takes the state of the first.":
        "Lihat antara dua perkataan itu: adakah huruf seperti wa- atau fa-? Maka itu ialah ʿaṭf, dan perkataan kedua mengikut keadaan perkataan pertama.",
    "Is the first noun bare, with no al- and no tanwīn, and the second in khafḍ? Then it is iḍāfa: “the … of …”.":
        "Adakah isim pertama tanpa al- dan tanpa tanwīn, manakala isim kedua dalam keadaan khafḍ? Maka itu ialah iḍāfa: “... bagi ...”",
    "Does the second describe the first, matching it in state and in al-? Then it is naʿt.":
        "Adakah yang kedua menerangkan yang pertama, sepadan dengannya dari segi keadaan dan al-? Maka itu ialah naʿt.",
    "Words that give a complete sense make speech; words that leave it open make a phrase.":
        "Perkataan yang memberikan makna lengkap membentuk kalam; perkataan yang membiarkan maknanya tergantung membentuk frasa.",
    "Iḍāfa is a bare first noun, then a noun in khafḍ that completes it.":
        "Iḍāfa ialah isim pertama tanpa al- dan tanpa tanwīn, diikuti isim dalam khafḍ yang melengkapkannya.",
    "Naʿt is a describing word that matches its noun; ʿaṭf has a particle between and the same state.":
        "Naʿt ialah perkataan yang menerangkan isim dan sepadan dengannya; ʿaṭf mempunyai huruf di antaranya dan keadaan yang sama.",
    "Aṣḥābi l-fīli, “the people of the elephant”: aṣḥābi is bare, and al-fīli, in khafḍ, completes it.":
        "Aṣḥābi l-fīli, “tentera bergajah”: aṣḥābi tanpa al- dan tanpa tanwīn, dan al-fīli, dalam khafḍ, melengkapkannya.",
    "The first noun of an annexation has neither al- nor tanwīn: rabbi, not al-rabbi and not rabbun. That bare first noun is how you know what follows is annexed. Ibn Hishām gives the rule: annexation never comes together with tanwīn, with a nūn after the sign of iʿrāb, or with al-, except in a few phrases.":
        "Isim pertama dalam idafah tidak mempunyai al- atau tanwīn: rabbi, bukan al-rabbi dan bukan rabbun. Isim pertama tanpa kedua-duanya itulah yang menandakan bahawa perkataan selepasnya disandarkan kepadanya. Ibn Hishām memberikan kaedahnya: idafah tidak pernah hadir bersama tanwīn, bersama nūn selepas tanda iʿrāb, atau bersama al-, kecuali dalam beberapa frasa.",
    "Trying it on al-Fātiḥa":
        "Mencubanya pada al-Fātiḥa",
    "Run the test on al-Fātiḥa. Al-raḥmāni l-raḥīmi: both have al-, nothing stands between them, and the second describes the first, so it is naʿt. Yawmi l-dīni: yawmi has neither al- nor tanwīn, and al-dīni after it is in khafḍ, so it is iḍāfa. Sort the rest in the practice.":
        "Jalankan ujian pada al-Fātiḥa. Al-raḥmāni l-raḥīmi: kedua-duanya mempunyai al-, tiada apa-apa yang memisahkan kedua-duanya, dan yang kedua menerangkan yang pertama, maka ia ialah naʿt. Yawmi l-dīni: yawmi tidak mempunyai al- mahupun tanwīn, dan al-dīni selepasnya dalam keadaan khafḍ, maka ia ialah iḍāfa. Kelaskan selebihnya dalam latihan.",
    "Fākihatun wa-nakhlun wa-rummānun, “fruit, and palms, and pomegranates”: read the state of the first word and you have the state of all three. ʿAṭf is the rule that lets one reading carry down a whole list, and its particles tell you how the items stand to each other.":
        "Fākihatun wa-nakhlun wa-rummānun, “buah-buahan, kurma dan delima”: baca keadaan perkataan pertama, maka anda tahu keadaan ketiga-tiganya. ʿAṭf ialah kaedah yang membolehkan satu bacaan terpakai pada seluruh senarai, dan hurufnya menerangkan hubungan antara bahagiannya.",
    "How to read a joined word":
        "Cara membaca perkataan yang disambungkan",
    "Find the particle: wa-, fa-, thumma, aw, or another of the ten.":
        "Kenal pasti huruf: wa-, fa-, thumma, aw, atau salah satu daripada sepuluh huruf yang lain.",
    "Find the word it is joined to: the one before it doing the same job in the sentence.":
        "Cari perkataan yang disambungkan dengannya: perkataan sebelumnya yang menjalankan fungsi yang sama dalam ayat.",
    "Give the joined word that word's state: rafʿ, naṣb or khafḍ, or jazm for a verb.":
        "Berikan kepada perkataan yang disambungkan itu keadaan perkataan tersebut: rafʿ, naṣb atau khafḍ, atau jazm bagi fiil.",
    "Read the particle for its meaning: wa- adds, fa- follows at once, thumma follows after a time, aw gives one of two.":
        "Baca huruf itu berdasarkan maknanya: wa- menambah, fa- menyusul serta-merta, thumma menyusul selepas beberapa waktu, aw memberikan salah satu daripada dua pilihan.",
    "ʿAṭf joins a word to the one before it with one of ten particles.":
        "ʿAṭf menghubungkan sesuatu perkataan dengan perkataan sebelumnya menggunakan salah satu daripada sepuluh huruf.",
    "The joined word takes the same state, and a verb in jazm joins the same way.":
        "Perkataan yang disambungkan mengambil keadaan yang sama, dan fiil dalam jazm disambungkan dengan cara yang sama.",
    "Wa- adds, fa- follows at once, thumma follows after a time, and aw gives one of two.":
        "Wa- menambahkan, fa- menyusul serta-merta, thumma menyusul selepas suatu tempoh, dan aw memberikan salah satu daripada dua.",
    "A joined word takes the state of the word it is joined to: rafʿ after rafʿ, naṣb after naṣb, khafḍ after khafḍ. Ibn Ājurrūm's rule is that short, and it means that once you know the state of the first word, you know the state of everything joined to it.":
        "Perkataan yang disambungkan mengikut keadaan perkataan yang disambungkan kepadanya: rafʿ selepas rafʿ, naṣb selepas naṣb, khafḍ selepas khafḍ. Kaedah Ibn Ājurrūm seringkas itu, dan maksudnya, sebaik sahaja anda tahu keadaan perkataan pertama, anda tahu keadaan semua yang disambungkan kepadanya.",
    "Each particle also adds a meaning of its own. Wa- simply puts things together, in no particular order. Fa- puts them in order, one straight after the other. Thumma puts them in order with time between. This is how Ibn Hishām tells the three apart.":
        "Setiap huruf juga membawa maknanya sendiri. Wa- hanya menggabungkan perkara tanpa susunan tertentu. Fa- menyusunnya mengikut turutan, satu terus selepas yang lain. Thumma menyusunnya mengikut turutan dengan sela masa di antaranya. Beginilah Ibn Hishām membezakan ketiga-tiganya.",
    "Laʿallahu yatadhakkaru aw yakhshā, “that he may take heed or fear”: aw gives one of the two, and yakhshā takes the state of yatadhakkaru.":
        "Laʿallahu yatadhakkaru aw yakhshā, “supaya dia mengambil pengajaran atau berasa takut”: aw memberikan salah satu daripada dua perkara itu, dan yakhshā mengambil keadaan yatadhakkaru.",
    "Al-ṣirāṭa l-mustaqīma, “the straight path”: the adjective comes after its noun, the reverse of English, and copies its ending. Once you see that, the adjective is the easiest word in an āya to read, because its noun has already told you everything about it.":
        "Al-ṣirāṭa l-mustaqīma, “jalan yang lurus”: naʿt datang selepas isimnya, sama seperti dalam bahasa Melayu, dan menyalin akhirannya. Sebaik sahaja anda melihat hal ini, naʿt menjadi perkataan yang paling mudah dibaca dalam sesuatu āya, kerana isimnya sudah memberitahu segala-galanya tentangnya.",
    "How to read an adjective":
        "Cara membaca naʿt",
    "Find the noun it describes, usually the noun just before it.":
        "Cari isim yang diterangkannya, biasanya isim yang tepat sebelumnya.",
    "Copy the noun's state: rafʿ, naṣb or khafḍ.":
        "Salin keadaan isim itu: rafʿ, naṣb atau khafḍ.",
    "Copy its definiteness: al- after al-, tanwīn after tanwīn.":
        "Ikut makrifah atau nakirahnya: al- selepas al-, tanwīn selepas tanwīn.",
    "Copy its gender and number, but expect a plural of things to take a feminine singular.":
        "Ikut jantina dan bilangannya, tetapi jamak benda sering mengambil muannas tunggal.",
    "An adjective comes after its noun and follows it.":
        "Naʿt datang selepas isimnya dan mengikutinya.",
    "It takes the noun's state and whether it is definite.":
        "Ia mengikut keadaan isim dan makrifah atau nakirahnya.",
    "When it describes the noun itself, it takes the noun's gender and number too.":
        "Apabila ia menerangkan isim itu sendiri, ia juga mengikut jantina dan bilangan isim tersebut.",
    "An [[naat|adjective]] follows the noun it describes, the [[manut]]: in rafʿ, naṣb and khafḍ, and in being definite or indefinite. Whatever the noun is, the adjective is too. Ibn Ājurrūm defines it by exactly that: a follower.":
        "[[naat|Sifat]] mengikut isim yang diterangkannya, iaitu [[manut]]: dalam rafʿ, naṣb dan khafḍ, serta dari segi makrifah atau nakirah. Apa jua keadaan isim itu, sifatnya juga begitu. Ibn Ājurrūm mentakrifkannya tepat dengan itu: pengikut.",
    "Only the noun's state changes, and the adjective changes with it. Ibn Ājurrūm shows one adjective in all three: qāma zaydun l-ʿāqilu, “the wise Zayd stood”; raʾaytu zaydan l-ʿāqila, “I saw the wise Zayd”; marartu bi-zaydin l-ʿāqili, “I passed by the wise Zayd”.":
        "Hanya keadaan isim yang berubah, dan naʿt turut berubah bersamanya. Ibn Ājurrūm menunjukkan satu naʿt dalam ketiga-tiga keadaan: qāma zaydun l-ʿāqilu, “Zayd yang bijaksana berdiri”; raʾaytu zaydan l-ʿāqila, “Saya melihat Zayd yang bijaksana”; marartu bi-zaydin l-ʿāqili, “Saya melalui Zayd yang bijaksana”.",
    "When the adjective describes its noun itself, it also follows it in gender, and in being singular, dual or plural. Ibn Hishām puts this as a condition, that the adjective “carries a hidden pronoun”: an unseen pronoun pointing back to the noun before it. An adjective that is about its own noun follows it in everything.":
        "Apabila naʿt menerangkan isimnya sendiri, ia juga mengikutnya dari segi jantina, dan dari segi mufrad, muthanna atau jamak. Ibn Hishām menyatakannya sebagai syarat, iaitu naʿt itu “membawa kata ganti nama tersembunyi”: kata ganti nama yang tidak kelihatan, yang merujuk kembali kepada isim sebelumnya. Naʿt yang menerangkan isimnya sendiri mengikutnya dalam segala hal.",
    "An adjective can do several jobs: narrow the noun, make it clear, praise, blame, ask mercy for it, or stress it. Ibn Hishām lists them, and a noun may take more than one adjective.":
        "Naʿt boleh mempunyai beberapa fungsi: mengehadkan maksud isim, menjelaskannya, memujinya, mencelanya, memohon rahmat untuknya atau menegaskannya. Ibn Hishām menyenaraikan fungsi-fungsi ini, dan sesuatu isim boleh menerima lebih daripada satu naʿt.",
    "Al-raḥīmi: a second adjective of the same noun, in khafḍ like the first.":
        "Al-raḥīmi: naʿt kedua bagi isim yang sama, dalam keadaan khafḍ seperti yang pertama.",
    "Allāhu l-ṣamadu has no verb and no word for “is”, yet it is a full sentence: “God is the Eternal”. Many of the Qurʾān's statements are built this way, and reading them means finding the two halves: what is spoken of, and what is said about it.":
        "Allāhu l-ṣamadu tidak mempunyai fiil dan tiada perkataan untuk “ialah”, namun ia ayat yang lengkap: “Allah ialah Yang Maha Kekal”. Banyak pernyataan al-Qurʾān dibina begini, dan membacanya bermakna mencari dua bahagiannya: apa yang diperkatakan, dan apa yang dikatakan tentangnya.",
    "How to find the two parts":
        "Cara mengenal pasti dua bahagian",
    "Does the sentence open with a noun or a pronoun, not a verb? Then it is nominal, and that word is usually the mubtadaʾ.":
        "Adakah ayat bermula dengan isim atau kata ganti nama, bukan fiil? Jika ya, ia jumlah ismiyyah, dan perkataan itu biasanya mubtadaʾ.",
    "Find what is said about it, the khabar: one word, a particle with its noun, a verb with its doer, or a whole sentence.":
        "Kenal pasti apa yang dikatakan tentangnya, iaitu khabar: satu perkataan, huruf bersama isimnya, fiil bersama pelakunya, atau satu ayat lengkap.",
    "If a particle with its noun comes first, as lakum does, look for the mubtadaʾ after it.":
        "Jika huruf bersama isimnya datang dahulu, seperti lakum, carilah mubtadaʾ selepasnya.",
    "Both parts are in rafʿ. Where one is a pronoun, which is mabnī, look for the rafʿ on the other.":
        "Kedua-dua bahagian dalam keadaan rafʿ. Jika satu daripadanya kata ganti nama, yang mabnī, carilah rafʿ pada bahagian yang satu lagi.",
    "A nominal sentence is a mubtadaʾ and a khabar, with no word for “is”.":
        "Jumlah ismiyyah terdiri daripada mubtadaʾ dan khabar, tanpa perkataan “ialah”.",
    "Both are in rafʿ.":
        "Kedua-duanya dalam keadaan rafʿ.",
    "The khabar may be a phrase or a sentence, and it may come first.":
        "Khabar boleh berupa frasa atau ayat, dan boleh didahulukan.",
    "Al-ṣamadu: the khabar, what is said about Allāh, in rafʿ.":
        "Al-ṣamadu: khabar, perkara yang dinyatakan tentang Allāh, dalam keadaan rafʿ.",
    "Huwa: the mubtadaʾ. It is mabnī, so its rafʿ cannot be seen.":
        "Huwa: mubtadaʾ. Ia mabnī, jadi rafʿnya tidak dapat dilihat.",
    "Anā, antum, huwa: “I”, “you”, “He”. Al-Kāfirūn turns on exactly these, who worships and who is spoken to. The pronouns that stand on their own are short, common, and never change their ending, so learning them once pays off on every page.":
        "Anā, antum, huwa: “saya”, “kamu”, “Dia”. Surah al-Kāfirūn berkisar tepat pada kata ganti nama ini: siapa yang menyembah dan siapa yang diajak bercakap. Kata ganti nama yang berdiri sendiri ini pendek, kerap muncul dan hujungnya tidak pernah berubah, jadi mempelajarinya sekali membantu pada setiap halaman.",
    "How to name a pronoun's person":
        "Cara menentukan siapa yang dirujuk kata ganti nama",
    "Anā or naḥnu? The speaker.":
        "Anā atau naḥnu? Orang yang bercakap.",
    "Does it begin with ant-, as anta, anti, antumā, antum, antunna? The one spoken to.":
        "Adakah ia bermula dengan ant-, seperti anta, anti, antumā, antum, antunna? Orang yang diajak bercakap.",
    "Huwa, hiya, humā, hum or hunna? Someone absent.":
        "Huwa, hiya, humā, hum atau hunna? Orang yang tidak hadir.",
    "Joined to a word, like -kum, or hidden in a verb? It is still a pronoun, but not one of these twelve.":
        "Bersambung pada sesuatu perkataan, seperti -kum, atau tersembunyi dalam fiil? Ia tetap kata ganti nama, tetapi bukan salah satu daripada dua belas ini.",
    "A pronoun points to the speaker, the one spoken to, or someone absent.":
        "Kata ganti nama merujuk kepada orang yang bercakap, orang yang diajak bercakap, atau orang yang tidak hadir.",
    "Twelve stand on their own: two for the speaker, five for the one spoken to, five for the absent.":
        "Dua belas berdiri sendiri: dua untuk orang yang bercakap, lima untuk orang yang diajak bercakap, lima untuk orang yang tidak hadir.",
    "They are mabnī; as a mubtadaʾ, they leave the rafʿ to be seen on the khabar.":
        "Semuanya mabnī; sebagai mubtadaʾ, rafʿnya kelihatan pada khabar.",
    "A [[damir]], a pronoun, points to one of three: a [[mutakallim]], the speaker; a [[mukhatab]], the one spoken to; or a [[ghaib]], someone absent: the one spoken about. That is Ibn Hishām's definition, and every pronoun is one of the three.":
        "[[damir]], kata ganti nama, merujuk kepada salah satu daripada tiga: [[mutakallim]], orang yang bercakap; [[mukhatab]], orang yang diajak bercakap; atau [[ghaib]], orang yang tidak hadir, iaitu yang diperkatakan. Itulah takrif Ibn Hishām, dan setiap kata ganti nama tergolong dalam salah satu daripada tiga ini.",
    "Twelve pronouns stand on their own. Two belong to the speaker: anā, “I”, and naḥnu, “we”. Five to the one spoken to: anta to a man, anti to a woman, antumā to two, antum to men, antunna to women. Five to the absent: huwa, “he”; hiya, “she”; humā, “they two”; hum and hunna, “they”, men and women. Ibn Ājurrūm's list writes anta and anti alike: only the vowel, unwritten, tells them apart.":
        "Dua belas kata ganti nama berdiri sendiri. Dua untuk orang yang bercakap: anā, “saya”, dan naḥnu, “kami”. Lima untuk orang yang diajak bercakap: anta untuk lelaki, anti untuk perempuan, antumā untuk dua orang, antum untuk lelaki, antunna untuk perempuan. Lima untuk orang yang tidak hadir: huwa, “dia” (lelaki); hiya, “dia” (perempuan); humā, “mereka berdua”; hum dan hunna, “mereka”, lelaki dan perempuan. Senarai Ibn Ājurrūm menulis anta dan anti dengan cara yang sama: hanya baris, yang tidak ditulis, membezakan kedua-duanya.",
    "Bismi llāhi, rabbi l-ʿālamīna, māliki yawmi l-dīni: al-Fātiḥa is built of iḍāfas. It is how Arabic says “of”, and once you can see the bare first noun and the khafḍ after it, whole chains of “the … of the … of …” fall into place.":
        "Bismi llāhi, rabbi l-ʿālamīna, māliki yawmi l-dīni: al-Fātiḥa terbina daripada iḍāfa. Inilah cara bahasa Arab menyatakan “… bagi …”, dan sebaik sahaja anda dapat melihat isim pertama yang tanpa al- dan tanpa tanwīn serta khafḍ selepasnya, rangkaian “… bagi … bagi …” menjadi jelas.",
    "How to read an iḍāfa":
        "Cara membaca iḍāfa",
    "Find a noun with no al- and no tanwīn, or a dual or plural that has lost its nūn.":
        "Cari isim yang tidak mempunyai al- dan tanwīn, atau muthanna atau jamak yang telah kehilangan nūn.",
    "The noun right after it is what it is annexed to: it is in khafḍ.":
        "Isim yang datang sejurus selepasnya ialah yang disandarkan kepadanya: isim itu dalam keadaan khafḍ.",
    "If that noun is bare too, the chain goes on; every term after the first is in khafḍ.":
        "Jika isim itu juga tanpa al- dan tanpa tanwīn, rangkaian itu berterusan; setiap unsur selepas yang pertama dalam keadaan khafḍ.",
    "Give the first term the state of its own place in the sentence.":
        "Berikan unsur pertama keadaan yang sesuai dengan kedudukannya sendiri dalam ayat.",
    "In iḍāfa a noun is annexed to the noun after it, and that noun is in khafḍ.":
        "Dalam iḍāfa, sesuatu isim disandarkan kepada isim selepasnya, dan isim itu berada dalam keadaan khafḍ.",
    "The first term gives up al-, tanwīn, and the nūn of a dual or plural.":
        "Unsur pertama menggugurkan al-, tanwīn dan nūn bagi muthanna atau jamak.",
    "The first term keeps the state its place gives it; the iḍāfa decides only the second.":
        "Unsur pertama mengekalkan keadaan yang ditentukan oleh kedudukannya; iḍāfa hanya menentukan unsur kedua.",
    "In [[idafa]], a noun is annexed to the noun after it, and that second noun goes into khafḍ. In ghulāmu zaydin, “Zayd's boy”, the first noun, the [[mudaf]], is annexed to the second, the [[mudaf_ilayh]]. Ibn Ājurrūm names it as one of three things that put a noun in khafḍ, with a particle and with following a word in khafḍ. Lesson 7 met iḍāfa as a compound; this is its rule.":
        "Dalam [[idafa]], sesuatu isim disandarkan kepada isim selepasnya, dan isim yang kedua itu menjadi khafḍ. Dalam ghulāmu zaydin, “budak lelaki Zayd”, isim pertama, iaitu [[mudaf]], disandarkan kepada isim kedua, iaitu [[mudaf_ilayh]]. Ibn Ājurrūm menyebutnya sebagai salah satu daripada tiga perkara yang menjadikan isim khafḍ, bersama huruf dan mengikut perkataan yang khafḍ. Pelajaran 7 memperkenalkan iḍāfa sebagai gabungan; inilah kaedahnya.",
    "An iḍāfa stands for an unspoken particle, and that particle gives it its meaning. Ghulāmu zaydin is a boy belonging to Zayd, the sense of li-; thawbu khazzin is a garment made of silk, the sense of min. Ibn Ājurrūm gives these two; Ibn Hishām adds a third, the sense of fī, “in”: makru l-layli, “scheming in the night”.":
        "Sesuatu iḍāfa mewakili huruf yang tidak disebut, dan huruf itu memberikan maknanya. Ghulāmu zaydin bermaksud seorang budak milik Zayd, dengan pengertian li-; thawbu khazzin bermaksud pakaian yang diperbuat daripada sutera, dengan pengertian min. Ibn Ājurrūm memberikan dua contoh ini; Ibn Hishām menambah satu lagi, dengan pengertian fī, “di dalam”: makru l-layli, “bermuslihat pada waktu malam”.",
    "Aṣḥābi l-fīli, “the companions of the elephant”: aṣḥābi is bare, and al-fīli is in khafḍ.":
        "Aṣḥābi l-fīli, “tentera bergajah”: aṣḥābi tanpa al- dan tanpa tanwīn, dan al-fīli dalam keadaan khafḍ.",
    "Mithqāla dharratin, “the weight of an atom”: mithqāla has no tanwīn, and dharratin, in khafḍ, completes it.":
        "Mithqāla dharratin, “berat sebutir zarah”: mithqāla tidak mempunyai tanwīn, dan dharratin, dalam keadaan khafḍ, melengkapkannya.",
    "Everything above is iḍāfa “of meaning”, maʿnawiyya, because it makes the first term definite or specific. When an adjective is annexed to what it governs, as bālighu l-kaʿbati, “reaching the Kaʿba”, Ibn Hishām calls the iḍāfa lafẓiyya, “of form”: it is only for lightness, and does not make the adjective definite, as lesson 6 said.":
        "Semua yang di atas ialah iḍāfa “dari segi makna”, maʿnawiyya, kerana ia menjadikan unsur pertama makrifah atau khusus. Apabila naʿt disandarkan kepada perkataan yang diamalkannya, seperti bālighu l-kaʿbati, “sampai ke Kaʿbah”, Ibn Hishām menamakan iḍāfa itu lafẓiyya, “dari segi lafaz”: ia hanya untuk meringankan, dan tidak menjadikan naʿt itu makrifah, seperti kata pelajaran 6.",
    "Dīnukum, rabbihim, ʿalayhim: “your religion”, “their Lord”, “upon them”. Arabic says “my”, “your” and “their” with a small pronoun joined to the end of a word, and that ending says who is meant. Misread it and you change whose Lord, whose religion.":
        "Dīnukum, rabbihim, ʿalayhim: “agama kamu”, “Tuhan mereka”, “ke atas mereka”. Bahasa Arab menyatakan “-ku”, “-mu” dan “mereka” dengan kata ganti nama kecil yang disambung pada hujung perkataan, dan hujung itulah yang menunjukkan siapa yang dimaksudkan. Tersalah membacanya, dan anda mengubah Tuhan siapa, agama siapa.",
    "How to read a joined pronoun":
        "Cara membaca kata ganti nama yang bersambung",
    "Split it off the end of the word: -ī, -nā, -ka, -ki, -kum, -hu, -hā, -hum and the rest.":
        "Pisahkannya daripada hujung perkataan: -ī, -nā, -ka, -ki, -kum, -hu, -hā, -hum dan selebihnya.",
    "Name its person: -ī and -nā the speaker, a k- form the one spoken to, an h- form someone absent.":
        "Tentukan siapa yang dirujuknya: -ī dan -nā orang yang bercakap, bentuk k- orang yang diajak bercakap, bentuk h- orang yang tidak hadir.",
    "After a noun, or a particle of khafḍ, it is in khafḍ; after a verb it is not.":
        "Selepas isim atau huruf khafḍ, ia berada dalam keadaan khafḍ; selepas fiil, ia tidak.",
    "After an i or a y, read -hi for -hu and -him for -hum.":
        "Selepas i atau y, baca -hi sebagai ganti -hu dan -him sebagai ganti -hum.",
    "A joined pronoun on a noun is what the noun is annexed to, so it is in khafḍ.":
        "Kata ganti nama yang bersambung pada isim ialah tempat isim itu disandarkan, maka kata ganti nama itu dalam keadaan khafḍ.",
    "After a particle of khafḍ it stands where a noun in khafḍ would stand.":
        "Selepas huruf khafḍ, ia berada pada kedudukan isim dalam khafḍ.",
    "The speaker's have -ī or -nā, the one spoken to's a k, the absent's an h.":
        "Kata ganti nama orang yang bercakap ialah -ī atau -nā, orang yang diajak bercakap memakai k, orang yang tidak hadir memakai h.",
    "A [[muttasil]] pronoun, one joined to the word before it, can stand in any of the three states, and Ibn Hishām's three examples show them all. The tāʾ of qumtu, “I stood”, is the doer, in rafʿ; the kāf of akramaka, “he honoured you”, is the one honoured, in naṣb; the hāʾ of ghulāmuhu, “his boy”, is what ghulāmu is annexed to, in khafḍ. This lesson is the third.":
        "Kata ganti nama [[muttasil]], yang bersambung dengan perkataan sebelumnya, boleh berada dalam ketiga-tiga keadaan, dan tiga contoh Ibn Hishām menunjukkan semuanya. Tāʾ dalam qumtu, “saya berdiri”, ialah pelaku, dalam rafʿ; kāf dalam akramaka, “dia memuliakan kamu”, ialah orang yang dimuliakan, dalam naṣb; hāʾ dalam ghulāmuhu, “budak lelakinya”, ialah tempat ghulāmu disandarkan, dalam khafḍ. Pelajaran ini tentang yang ketiga.",
    "The forms, by person":
        "Bentuknya, mengikut orang",
    "Here are the joined pronouns of khafḍ as the Qurʾān writes them, by person. The speaker: -ī, “my”, and -nā, “our”. The one spoken to: -ka and -ki, “your”, to a man and to a woman; -kumā, to two; -kum and -kunna, to men and to women. The absent: -hu, “his”; -hā, “her”; -humā, of two; -hum and -hunna, of men and of women. After i or y, -hu, -hum and -hunna are said -hi, -him and -hinna: bihi, ʿalayhim. The books give the rule, not this table; the table is ours.":
        "Inilah kata ganti nama bersambung bagi khafḍ sebagaimana ditulis dalam al-Qurʾān, mengikut siapa yang dirujuk. Orang yang bercakap: -ī, “-ku”, dan -nā, “kami”. Orang yang diajak bercakap: -ka dan -ki, “-mu”, untuk lelaki dan perempuan; -kumā, untuk dua orang; -kum dan -kunna, untuk lelaki dan perempuan. Orang yang tidak hadir: -hu, “-nya” bagi lelaki; -hā, “-nya” bagi perempuan; -humā, bagi dua orang; -hum dan -hunna, bagi lelaki dan perempuan. Selepas i atau y, -hu, -hum dan -hunna disebut -hi, -him dan -hinna: bihi, ʿalayhim. Kitab-kitab memberikan kaedahnya, bukan jadual ini; jadual ini susunan kami.",
    "Yā qawmi, yā ādamu, yā banī isrāʾīla: the Qurʾān calls out to its listeners again and again. Calling a noun changes its ending in a way no other rule does, and just two outcomes cover every case.":
        "Yā qawmi, yā ādamu, yā banī isrāʾīla: al-Qurʾān menyeru pendengarnya berulang kali. Menyeru isim mengubah hujungnya dengan cara yang tidak dilakukan oleh kaedah lain, dan hanya dua hasil merangkumi semua keadaan.",
    "How to read a called noun":
        "Cara membaca isim yang diseru",
    "Find the noun right after yā.":
        "Cari isim yang tepat selepas yā.",
    "Is it annexed, completed by the word after it, or an indefinite meant for no one? Then it is in naṣb.":
        "Adakah ia disandarkan, dilengkapkan oleh perkataan selepasnya, atau nakirah yang tidak merujuk kepada sesiapa? Maka ia dalam keadaan naṣb.",
    "Is it a proper name on its own, or an indefinite meant for the one in front of you? Then it is built on ḍamma, with no tanwīn.":
        "Adakah ia nama khas yang berdiri sendiri, atau nakirah yang ditujukan kepada orang di hadapan anda? Maka ia mabnī atas ḍamma, tanpa tanwīn.",
    "A kasra at the end, as in yā qawmi, is usually a dropped “my”: annexed, so in naṣb.":
        "Baris kasrah di hujung, seperti dalam yā qawmi, biasanya menandakan “ku” yang digugurkan: disandarkan, maka dalam keadaan naṣb.",
    "The noun called with yā is the munādā.":
        "Isim yang dipanggil dengan yā ialah munādā.",
    "A name on its own, or one particular person addressed, is built on ḍamma.":
        "Nama yang berdiri sendiri, atau seseorang tertentu yang diseru, mabnī atas ḍamma.",
    "An annexed noun, a noun like one, or no one in particular is in naṣb.":
        "Isim yang disandarkan, isim yang seumpamanya, atau yang tidak ditujukan kepada sesiapa, dalam keadaan naṣb.",
    "Whatever is called comes out one of two ways: built on ḍamma, or in naṣb. Which one depends on its kind, and Ibn Ājurrūm sorts the munādā into five: a proper name on its own, yā zaydu; an indefinite noun meant for one particular thing, yā rajulu said to a man in front of you; an indefinite meant for no one in particular; an annexed noun, yā ʿabda llāhi; and a noun like an annexed one, completed by the word after it, yā ṭāliʿan jabalan, “O you climbing a mountain”.":
        "Apa-apa yang diseru keluar dalam salah satu daripada dua bentuk: mabnī atas ḍamma, atau dalam keadaan naṣb. Yang mana bergantung pada jenisnya, dan Ibn Ājurrūm membahagikan munādā kepada lima: nama khas yang berdiri sendiri, yā zaydu; isim nakirah yang ditujukan kepada satu yang tertentu, yā rajulu yang ditujukan kepada lelaki di hadapan anda; isim nakirah yang tidak ditujukan kepada sesiapa; isim yang disandarkan, yā ʿabda llāhi; dan isim yang seumpama isim yang disandarkan, yang dilengkapkan oleh perkataan selepasnya, yā ṭāliʿan jabalan, “Wahai orang yang mendaki gunung”.",
    "Yā abati, “O my father”: annexed to “my”, so in naṣb, said here with kasra.":
        "Yā abati, “Wahai ayahku”: disandarkan kepada “-ku”, maka dalam keadaan naṣb, disebut di sini dengan kasrah.",
    "Bismi llāhi l-raḥmāni l-raḥīmi: three nouns in khafḍ in a row, each for a different reason. Khafḍ endings are everywhere in the Qurʾān, and knowing what caused each one tells you how that word hangs on the word before it.":
        "Bismi llāhi l-raḥmāni l-raḥīmi: tiga isim dalam khafḍ berturut-turut, setiap satunya kerana sebab yang berbeza. Hujung khafḍ terdapat di seluruh al-Qurʾān, dan mengetahui sebab setiap satunya memberitahu anda bagaimana perkataan itu bergantung pada perkataan sebelumnya.",
    "How to say what put a noun in khafḍ":
        "Cara menentukan apa yang menjadikan isim khafḍ",
    "Is there a particle of khafḍ right before it, or joined to its front? Then the particle.":
        "Adakah terdapat huruf khafḍ betul-betul sebelumnya, atau bersambung pada awalnya? Maka itulah hurufnya.",
    "Is the word before it a bare noun, with no al- and no tanwīn, that it completes? Then iḍāfa.":
        "Adakah perkataan sebelumnya isim tanpa al- dan tanpa tanwīn yang dilengkapkannya? Maka itu iḍāfa.",
    "Does it describe a word in khafḍ before it, or is it joined to one by wa-? Then it follows that word.":
        "Adakah ia menerangkan perkataan dalam khafḍ yang sebelumnya, atau disambungkan kepadanya dengan wa-? Maka, ia mengikut perkataan itu.",
    "A noun is in khafḍ after a particle, by iḍāfa, or by following a word in khafḍ.":
        "Isim berada dalam keadaan khafḍ selepas huruf, melalui iḍāfa atau dengan mengikuti perkataan yang berada dalam keadaan khafḍ.",
    "Most particles of khafḍ take a pronoun too; a few take only a noun.":
        "Kebanyakan huruf khafḍ juga boleh diikuti kata ganti nama; beberapa hanya boleh diikuti isim.",
    "A particle with its noun works as one unit, and can be the khabar.":
        "Huruf bersama isimnya berfungsi sebagai satu unit dan boleh menjadi khabar.",
    "A noun is in khafḍ for one of three reasons: after a particle, as the ism of bismi; by iḍāfa, as llāhi in bismi llāhi; or by following a word in khafḍ, as al-raḥmāni follows llāhi. Ibn Ājurrūm names these three. Lessons 8, 9 and 12 taught the last two. This lesson is the first, and its practice asks all three.":
        "Isim berada dalam keadaan khafḍ atas salah satu daripada tiga sebab: selepas huruf, seperti isim bagi bismi; melalui iḍāfa, seperti llāhi dalam bismi llāhi; atau kerana mengikuti perkataan yang berkeadaan khafḍ, seperti al-raḥmāni yang mengikuti llāhi. Ibn Ājurrūm menamakan ketiga-tiganya. Pelajaran 8, 9 dan 12 mengajarkan dua sebab yang terakhir. Pelajaran ini membincangkan sebab yang pertama, dan latihannya merangkumi ketiga-tiganya.",
    "The particles of khafḍ are the ones lesson 1 met, with a few more: min, ilā, ʿan, ʿalā, fī, rubba, bi-, ka- and li-; the particles of oath wa-, bi- and ta-; the wāw that stands for rubba; and mudh and mundhu, “since”. Ibn Ājurrūm lists them all here. The particle with its noun is called al-jārr wa-l-majrūr, “what puts in khafḍ and what is put in it”.":
        "Huruf khafḍ ialah huruf yang ditemui dalam pelajaran 1, dengan beberapa lagi: min, ilā, ʿan, ʿalā, fī, rubba, bi-, ka- dan li-; huruf sumpah wa-, bi- dan ta-; wāw yang menggantikan rubba; serta mudh dan mundhu, “sejak”. Ibn Ājurrūm menyenaraikan semuanya di sini. Huruf bersama isimnya disebut al-jārr wa-l-majrūr, “yang menyebabkan khafḍ dan yang dikenakan khafḍ”.",
    "Most particles of khafḍ take a noun or a pronoun alike, so min gives minhu and ʿalā gives ʿalayhim. A few take only a noun that is seen, never a pronoun: rubba, mudh, mundhu, ka-, ḥattā, and the wāw and tāʾ of oath. That is how Ibn Hishām sorts them.":
        "Kebanyakan huruf khafḍ masuk pada isim atau kata ganti nama, maka min menjadi minhu dan ʿalā menjadi ʿalayhim. Beberapa hanya masuk pada isim yang jelas, tidak pernah pada kata ganti nama: rubba, mudh, mundhu, ka-, ḥattā, serta wāw dan tāʾ sumpah. Begitulah Ibn Hishām mengelaskannya.",
    "Dhālika l-kitābu, “that Book”, opens al-Baqara; wa-hādhā l-baladi l-amīni, “and this safe land”, is sworn by in al-Tīn. Near and far are built into the word itself, and a small kāf at its end is all that tells them apart.":
        "Dhālika l-kitābu, “Kitab itu”, membuka surah al-Baqara; wa-hādhā l-baladi l-amīni, “dan negeri yang aman ini”, dijadikan sumpah dalam surah al-Tīn. Dekat dan jauh sudah ada dalam perkataan itu sendiri, dan hanya kāf kecil di hujungnya yang membezakan kedua-duanya.",
    "How to read a pointing word":
        "Cara membaca kata tunjuk",
    "Set aside a hā- at the front: it only calls attention.":
        "Ketepikan hā- di bahagian hadapan: ia hanya untuk menarik perhatian.",
    "Look at the end: a kāf, often with a lām before it, points far; no kāf points near.":
        "Lihat pada hujungnya: kāf, selalunya didahului lām, menunjukkan yang jauh; tanpa kāf menunjukkan yang dekat.",
    "Read the middle for what it points at: dhā one masculine, dhih or tī one feminine, -āni or -ayni two, ulāʾ many.":
        "Baca bahagian tengah untuk mengetahui apa yang dirujuknya: dhā untuk satu muzakkar, dhih atau tī untuk satu muannas, -āni atau -ayni untuk dua, ulāʾ untuk ramai.",
    "A pointing word is definite and mabnī.":
        "Kata tunjuk ialah makrifah dan mabnī.",
    "Its form changes for one, two or many, and for masculine and feminine.":
        "Bentuknya berubah mengikut bilangan satu, dua atau ramai, serta mengikut muzakkar dan muannas.",
    "A kāf at the end points far; without it, near.":
        "Huruf kāf di hujung menunjukkan jauh; tanpanya, dekat.",
    "Dhālika l-kitābu, “that Book”: a pointing word, definite, before a noun with al-.":
        "Dhālika l-kitābu, “Kitab itu”: kata tunjuk, makrifah, sebelum isim yang mempunyai al-.",
    "The pointing word changes with what it points at. For one masculine thing it is dhā. For one feminine, Ibn Hishām lists five forms, dhī, dhih, tī, tih and tā; hādhihi in 2:35 is built on dhih. For two it is dhāni and tāni, with an alif in rafʿ and a yāʾ in khafḍ and naṣb, as the dual of lesson 5. For many, masculine or feminine, it is ulāʾi.":
        "Kata tunjuk berubah mengikut perkara yang ditunjukkannya. Untuk satu benda muzakkar, bentuknya ialah dhā. Untuk satu benda muannas, Ibn Hishām menyenaraikan lima bentuk: dhī, dhih, tī, tih dan tā; hādhihi dalam 2:35 dibina daripada dhih. Untuk dua, bentuknya ialah dhāni dan tāni, dengan alif dalam rafʿ dan yāʾ dalam khafḍ dan naṣb, seperti muthanna dalam pelajaran 5. Untuk banyak, sama ada muzakkar atau muannas, bentuknya ialah ulāʾi.",
    "Hal atāka ḥadīthu l-ghāshiyati, “Has the story of the Overwhelming come to you?” The Qurʾān often asks, and the question word decides what follows: a particle like hal only asks, while a noun like man or kam also takes a place in the sentence.":
        "Hal atāka ḥadīthu l-ghāshiyati, “Sudahkah sampai kepadamu berita tentang al-Ghāshiya?” Al-Qurʾān kerap bertanya, dan kata tanya menentukan apa yang menyusul: huruf seperti hal hanya bertanya, manakala isim seperti man atau kam turut mengambil kedudukan dalam ayat.",
    "How to class a question word":
        "Cara mengelaskan kata tanya",
    "Hal, or an a- joined to the front? A particle: it only asks.":
        "Hal, atau a- yang bersambung di hadapan? Huruf: ia hanya bertanya.",
    "Man, mā, mādhā, kam, ayy, kayfa, matā, ayna or ayyāna? A noun.":
        "Man, mā, mādhā, kam, ayy, kayfa, matā, ayna atau ayyāna? Isim.",
    "To check a noun, look for the noun's signs: ayy takes khafḍ after min, and kayfa can follow ʿalā.":
        "Untuk mengenal pasti isim, lihat tanda-tandanya: ayy menerima khafḍ selepas min, dan kayfa boleh mengikuti ʿalā.",
    "A question opens with a particle, hal or a-, or with a noun.":
        "Soalan dimulakan dengan huruf, hal atau a-, atau dengan isim.",
    "Man, mā, kam and ayy are nouns, and so, in Mughnī, are kayfa, matā, ayna and ayyāna.":
        "Man, mā, kam dan ayy ialah isim, begitu juga kayfa, matā, ayna dan ayyāna dalam Mughnī.",
    "After kam, the thing counted comes in naṣb.":
        "Selepas kam, benda yang dihitung datang dalam keadaan naṣb.",
    "Mā, “what?”, is the partner of man: Ibn Hishām pairs them as “the two of asking”, and notes that dhā after either of them can be a relative noun: mādhā, “what is it that…?”. Lesson 18 takes up the relatives.":
        "Mā, “apa?”, ialah pasangan man: Ibn Hishām menggandingkan kedua-duanya sebagai “dua kata tanya”, dan menyatakan bahawa dhā selepas salah satu daripadanya boleh menjadi isim mawsul: mādhā, “apakah yang…?”. Pelajaran 18 membincangkan isim mawsul.",
    "Kayfa, “how?”, is a noun too, because a particle of khafḍ can come before it, as in ʿalā kayfa tabīʿu. Qaṭr al-Nadā does not say so; Ibn Hishām's longer book, Mughnī al-Labīb, does. In the same book he calls matā, “when?”, a noun of asking, and counts ayna, “where?”, and ayyāna, “when?”, among the nouns of asking.":
        "Kayfa, “bagaimana?”, juga isim, kerana huruf khafḍ boleh hadir sebelumnya, seperti dalam ʿalā kayfa tabīʿu. Qaṭr al-Nadā tidak menyatakannya; buku Ibn Hishām yang lebih panjang, Mughnī al-Labīb, menyatakannya. Dalam buku yang sama, beliau menyebut matā, “bila?”, sebagai isim istifham, dan menggolongkan ayna, “di mana?”, serta ayyāna, “bila?”, sebagai isim istifham.",
    "Alladhīna anʿamta ʿalayhim, “those whom You have blessed”: al-Fātiḥa asks for the path of people named only by a relative noun and the sentence after it. Relatives are how the Qurʾān describes people by what they do, and each one leans on a sentence to finish it.":
        "Alladhīna anʿamta ʿalayhim, “mereka yang telah Engkau kurniakan nikmat”: al-Fātiḥa memohon jalan orang yang disebut hanya dengan isim mawsul dan ayat selepasnya. Isim mawsul ialah cara al-Qurʾān menggambarkan orang berdasarkan perbuatan mereka, dan setiap satunya bergantung pada ayat untuk melengkapkan maknanya.",
    "How to read a relative noun":
        "Cara membaca isim mawsul",
    "Find the relative: alladhī and its family, or man and mā.":
        "Cari isim mawsul: alladhī dan kelompoknya, atau man dan mā.",
    "Read the sentence after it, the ṣila: the relative is not complete without it.":
        "Baca ayat selepasnya, iaitu ṣila: isim mawsul tidak lengkap tanpanya.",
    "Look in the ṣila for the pronoun that points back, the ʿāʾid; it may be left unsaid.":
        "Cari dalam ṣila kata ganti nama yang merujuk kembali, iaitu ʿāʾid; ia mungkin tidak disebut.",
    "Ask whether the relative has a form for one gender and number, or serves them all.":
        "Tanya sama ada isim mawsul itu mempunyai bentuk untuk satu jantina dan bilangan, atau digunakan untuk semuanya.",
    "A relative noun is definite, and needs a ṣila to complete it.":
        "Isim mawsul ialah makrifah dan memerlukan ṣila untuk melengkapkannya.",
    "Alladhī and its family have a form for each gender and number; man and mā serve for all.":
        "Alladhī dan kelompoknya mempunyai bentuk bagi setiap jantina dan bilangan; man dan mā digunakan untuk semua.",
    "The ṣila holds a pronoun pointing back to the relative, though it may be unsaid.":
        "Ṣila mengandungi kata ganti nama yang merujuk kembali kepada isim mawsul, walaupun ia mungkin tidak disebut.",
    "The [[mawsul]], the relative noun, has a form for each gender and number: alladhī for one masculine, allatī for one feminine, alladhāni and allatāni for two, with an alif in rafʿ and a yāʾ in khafḍ and naṣb; alladhīna for men, with the yāʾ always, and al-ulā; allāʾī and allātī for women. Ibn Hishām lists them among the definite.":
        "[[mawsul]], isim mawsul, mempunyai bentuk bagi setiap jantina dan bilangan: alladhī untuk seorang muzakkar, allatī untuk seorang muannas, alladhāni dan allatāni untuk dua, dengan alif dalam rafʿ dan yāʾ dalam khafḍ dan naṣb; alladhīna untuk lelaki, dengan yāʾ sentiasa, dan al-ulā; allāʾī dan allātī untuk perempuan. Ibn Hishām menyenaraikannya dalam kalangan makrifah.",
    "Three relatives serve for all of them: man, mā and ayy, “with the sense of all of them”, as Ibn Hishām says. The same word serves for one or many, masculine or feminine. Lesson 17 met mā and man asking; here they join a sentence instead.":
        "Tiga isim mawsul digunakan untuk semuanya: man, mā dan ayy, “dengan maksud kesemuanya”, seperti kata Ibn Hishām. Perkataan yang sama digunakan untuk satu atau ramai, muzakkar atau muannas. Dalam Pelajaran 17, kita telah menemui mā dan man untuk bertanya; di sini kedua-duanya menghubungkan ayat.",
    "Anʿamta: the ṣila begins, a verb and its doer telling something about alladhīna.":
        "Anʿamta: ṣila bermula, iaitu fiil dan pelakunya yang menerangkan sesuatu tentang alladhīna.",
    "The past verb":
        "Fiil lampau",
    "Know a past verb by its meaning and its sign, and read what its end is built on: fatḥa, ḍamma before -ū, or sukūn before a doer's -tu, -ta or -nā.":
        "Kenal fiil lampau melalui makna dan tandanya, dan baca akhirnya mabnī atas apa: fatḥa, ḍamma sebelum -ū, atau sukūn sebelum -tu, -ta atau -nā pelaku.",
    "What is each highlighted past verb built on: fatḥa, ḍamma or sukūn?":
        "Setiap fiil lampau yang diserlahkan mabnī atas apa: fatḥa, ḍamma atau sukūn?",
    "Much of the Qurʾān tells what was done, and it tells it with the past verb: khalaqa, “He created”, in the first āyāt revealed, and āmanū wa-ʿamilū l-ṣāliḥāti, “those who believed and did good deeds”, in al-ʿAṣr and many times after. Once you can see a past verb and the doer joined to its end, you can tell who did what in āyāt you already recite.":
        "Banyak bahagian al-Qurʾān menceritakan apa yang telah berlaku, dan ia diceritakan dengan fiil lampau: khalaqa, “Dia telah mencipta”, dalam āyāt yang mula-mula diturunkan, dan āmanū wa-ʿamilū l-ṣāliḥāti, “orang yang beriman dan beramal soleh”, dalam al-ʿAṣr dan berkali-kali selepasnya. Apabila anda dapat melihat fiil lampau dan pelaku yang bersambung di hujungnya, anda dapat tahu siapa melakukan apa dalam āyāt yang sudah biasa anda baca.",
    "How to read a past verb's end":
        "Cara membaca akhir fiil lampau",
    "Is it a past verb? It tells of something already done, and it would take a silent -t for a woman.":
        "Adakah ia fiil lampau? Ia menceritakan sesuatu yang sudah dilakukan, dan boleh menerima -t yang tidak berbaris untuk perempuan.",
    "Take off a fa- or wa- in front. Find the verb's last root letter, before anything joined after it.":
        "Tanggalkan fa- atau wa- di hadapan. Cari huruf akar terakhir fiil itu, sebelum apa-apa yang bersambung selepasnya.",
    "Look at what is joined after it. -ū: that letter takes ḍamma. A doer's -tu, -ta, -nā, -tum or -na: sukūn. Anything else, or nothing: fatḥa.":
        "Lihat apa yang bersambung selepasnya. -ū: huruf itu berbaris ḍamma. -tu, -ta, -nā, -tum atau -na pelaku: sukūn. Selain itu, atau tiada apa-apa: fatḥa.",
    "A pronoun for the one it was done to, like -hu or -hum, does not change it: aṭʿamahum keeps its fatḥa.":
        "Kata ganti nama bagi yang dikenakan perbuatan, seperti -hu atau -hum, tidak mengubahnya: aṭʿamahum kekal dengan fatḥanya.",
    "The past verb tells of an event in a time before you speak of it, and it takes a silent -t when its doer is female.":
        "Fiil lampau menceritakan peristiwa pada masa sebelum anda menyebutnya, dan ia menerima -t yang tidak berbaris apabila pelakunya perempuan.",
    "It is mabnī, built on fatḥa; before -ū it takes ḍamma, and before a doer's -tu, -ta or -nā it takes sukūn.":
        "Ia mabnī atas fatḥa; sebelum -ū ia berbaris ḍamma, dan sebelum -tu, -ta atau -nā pelaku ia berbaris sukūn.",
    "Built for its doer, it opens with fatḥa; when the doer is not named, it opens with ḍamma.":
        "Apabila dibina untuk pelakunya, huruf pertamanya berbaris fatḥa; apabila pelakunya tidak disebut, huruf pertamanya berbaris ḍamma.",
    "A verb for a time before now":
        "Fiil untuk masa sebelum sekarang",
    "A [[fil|verb]] tells of an event and a time. Al-Jurjānī defines the [[madi|past verb]] by its time: it points to a time before the time you tell of it. Khalaqa, “He created”, and faʿala, “He did”, are past. Naʿbudu, “we worship”, is not: it is the present verb, for now and what is to come, and it has its own lesson.":
        "[[fil|Fiil]] menceritakan suatu peristiwa beserta masanya. Al-Jurjānī mentakrifkan [[madi|fiil lampau]] melalui masanya: ia menunjukkan masa sebelum masa anda menceritakannya. Khalaqa, “Dia telah mencipta”, dan faʿala, “Dia telah melakukan”, ialah fiil lampau. Naʿbudu, “kami menyembah”, bukan: ia fiil kini, untuk masa sekarang dan akan datang, dan ada pelajarannya sendiri.",
    "Khalaqa l-insāna min ʿalaqin, “He created man from a clinging clot”: khalaqa, past.":
        "Khalaqa l-insāna min ʿalaqin, “Dia telah mencipta manusia daripada segumpal darah yang melekat”: khalaqa, fiil lampau.",
    "A-lam tara kayfa faʿala rabbuka, “have you not seen how your Lord dealt”: faʿala, past.":
        "A-lam tara kayfa faʿala rabbuka, “tidakkah engkau melihat bagaimana Tuhanmu telah bertindak”: faʿala, fiil lampau.",
    "Iyyāka naʿbudu, “You alone we worship”: naʿbudu, present, not past.":
        "Iyyāka naʿbudu, “hanya Engkau yang kami sembah”: naʿbudu, fiil kini, bukan fiil lampau.",
    "Its sign: a silent -t":
        "Tandanya: -t yang tidak berbaris",
    "Ibn Hishām gives the past verb a sign you met in lesson 1: it takes the -t of the feminine, with no vowel on it, when its doer is female. Tabbat yadā abī lahabin, “perish the hands of Abū Lahab”: yad, “hand”, is feminine, so the verb takes -t. This -t is a sign, not a pronoun; the doer still comes after it.":
        "Ibn Hishām memberi fiil lampau satu tanda yang anda temui dalam pelajaran 1: ia menerima -t muannas yang tidak berbaris apabila pelakunya perempuan. Tabbat yadā abī lahabin, “binasalah kedua-dua tangan Abū Lahab”: yad, “tangan”, ialah muannas, maka fiil itu menerima -t. -t ini hanya tanda, bukan kata ganti nama; pelakunya tetap datang selepasnya.",
    "Tabbat, “perish”: its doer, yadā, “the two hands”, is feminine.":
        "Tabbat, “binasalah”: pelakunya, yadā, “kedua-dua tangan”, ialah muannas.",
    "Fa-ammā man thaqulat mawāzīnuhu, “as for him whose scales are heavy”: thaqulat, its doer mawāzīn, “scales”.":
        "Fa-ammā man thaqulat mawāzīnuhu, “adapun orang yang berat timbangannya”: thaqulat, pelakunya mawāzīn, “timbangan”.",
    "Built on fatḥa":
        "Mabnī atas fatḥa",
    "The past verb is [[mabni]]: its end does not change with the words around it. Al-Jurjānī says it is built on fatḥa, like faʿala, unless the pronoun of a group of men is joined to it. So khalaqa ends in -a, and keeps it when something else is joined after: the -t of a woman in tabbat, or a pronoun for the one it was done to, as in aṭʿamahum, “He fed them”.":
        "Fiil lampau ialah [[mabni]]: akhirnya tidak berubah mengikut perkataan di sekelilingnya. Al-Jurjānī berkata ia mabnī atas fatḥa, seperti faʿala, kecuali apabila kata ganti nama bagi sekumpulan lelaki bersambung dengannya. Maka khalaqa berakhir dengan -a, dan mengekalkannya apabila sesuatu yang lain bersambung selepasnya: -t perempuan dalam tabbat, atau kata ganti nama bagi yang dikenakan perbuatan, seperti dalam aṭʿamahum, “Dia memberi mereka makan”.",
    "Khalaqa, “He created”: fatḥa on the qāf.":
        "Khalaqa, “Dia telah mencipta”: fatḥa pada qāf.",
    "Tabbat: fatḥa on the bāʾ, then the silent -t.":
        "Tabbat: fatḥa pada bāʾ, kemudian -t yang tidak berbaris.",
    "Alladhī aṭʿamahum min jūʿin, “who fed them against hunger”: -hum is who was fed, and the fatḥa stays.":
        "Alladhī aṭʿamahum min jūʿin, “yang memberi mereka makan ketika lapar”: -hum ialah yang diberi makan, dan fatḥa itu kekal.",
    "Ḍamma before -ū, sukūn before -tu":
        "Ḍamma sebelum -ū, sukūn sebelum -tu",
    "Joined to -ū, the wāw of a group of men, the end takes ḍamma: ḍarabū, “they struck”. Joined to a doer's pronoun that carries a vowel, -tu, -ta, -nā, -tum or -na, it falls silent, with sukūn: ḍarabtu, “I struck”, ḍarabna, “they (women) struck”. Ibn Hishām says the same, and names the second kind the moving pronoun of rafʿ, because the doer is in rafʿ.":
        "Apabila bersambung dengan -ū, iaitu wāw sekumpulan lelaki, akhirnya berbaris ḍamma: ḍarabū, “mereka telah memukul”. Apabila bersambung dengan kata ganti nama pelaku yang berbaris, -tu, -ta, -nā, -tum atau -na, akhirnya mati, dengan sukūn: ḍarabtu, “saya telah memukul”, ḍarabna, “mereka (perempuan) telah memukul”. Ibn Hishām berkata perkara yang sama, dan menamakan jenis kedua itu kata ganti nama rafʿ yang berbaris, kerana pelaku berada dalam keadaan rafʿ.",
    "A verb whose last root letter is wāw or yāʾ, like hadā, “He guided”, ends in a long ā, and its fatḥa cannot be seen. Those verbs have their own lesson, so the practice leaves them out.":
        "Fiil yang huruf akar terakhirnya wāw atau yāʾ, seperti hadā, “Dia telah memberi petunjuk”, berakhir dengan ā panjang, dan fatḥanya tidak kelihatan. Fiil seperti itu ada pelajarannya sendiri, jadi latihan ini tidak memasukkannya.",
    "Illā lladhīna āmanū, “except those who believed”: ḍamma on the nūn, before -ū.":
        "Illā lladhīna āmanū, “kecuali orang yang beriman”: ḍamma pada nūn, sebelum -ū.",
    "Anʿamta ʿalayhim, “You have blessed”: sukūn on the mīm, before -ta, “You”.":
        "Anʿamta ʿalayhim, “Engkau telah beri nikmat”: sukūn pada mīm, sebelum -ta, “Engkau”.",
    "Innā anzalnāhu, “We sent it down”: sukūn on the lām before -nā, “We”; -hu after it is what was sent down.":
        "Innā anzalnāhu, “Kami telah menurunkannya”: sukūn pada lām sebelum -nā, “Kami”; -hu selepasnya ialah yang diturunkan.",
    "Laqad khalaqnā l-insāna, “We created man”: khalaqnā. Here the books differ. Ibn Ājurrūm says only that the past verb always ends in -a; al-Jurjānī and Ibn Hishām name these two exceptions. The practice follows them, because the Qurʾān's spelling shows the ḍamma and the sukūn.":
        "Laqad khalaqnā l-insāna, “Kami telah mencipta manusia”: khalaqnā. Di sini kitab-kitab berbeza. Ibn Ājurrūm hanya berkata fiil lampau sentiasa berakhir dengan -a; al-Jurjānī dan Ibn Hishām menyebut dua pengecualian ini. Latihan ini mengikut mereka, kerana ejaan al-Qurʾān menunjukkan ḍamma dan sukūn itu.",
    "Built for its doer":
        "Dibina untuk pelakunya",
    "Every verb in this lesson is active: built for its doer, the one who did it. Al-Jurjānī's mark for this is the first letter, open with fatḥa, as in kharaja, “he went out”, and khalaqa. Ibn Ājurrūm describes the other kind, whose doer is not named: its first letter takes ḍamma, as in kutiba, “it was prescribed”. That is the passive, and it has its own lesson.":
        "Setiap fiil dalam pelajaran ini aktif: dibina untuk pelakunya, iaitu yang melakukannya. Tandanya menurut al-Jurjānī ialah huruf pertama yang berbaris fatḥa, seperti kharaja, “dia telah keluar”, dan khalaqa. Ibn Ājurrūm menghuraikan jenis yang satu lagi, yang pelakunya tidak disebut: huruf pertamanya berbaris ḍamma, seperti kutiba, “telah diwajibkan”. Itulah fiil pasif, dan ia ada pelajarannya sendiri.",
    "Khalaqa: fatḥa on the khāʾ. Who created is known: rabbika, “your Lord”, in the āya before.":
        "Khalaqa: fatḥa pada khāʾ. Yang mencipta diketahui: rabbika, “Tuhanmu”, dalam āya sebelumnya.",
    "Kutiba ʿalaykumu l-ṣiyāmu, “fasting is prescribed for you”: ḍamma on the kāf, and who prescribed it is not said.":
        "Kutiba ʿalaykumu l-ṣiyāmu, “diwajibkan ke atas kamu berpuasa”: ḍamma pada kāf, dan siapa yang mewajibkannya tidak disebut.",
    "Fatḥa: nothing joined to it changes its end.":
        "Fatḥa: tiada apa-apa yang bersambung dengannya mengubah akhirnya.",
    "Ḍamma: the -ū of a group of men is joined to it.":
        "Ḍamma: -ū sekumpulan lelaki bersambung dengannya.",
    "Sukūn: a doer's pronoun with a vowel, like -tu, -ta or -nā, is joined to it.":
        "Sukūn: kata ganti nama pelaku yang berbaris, seperti -tu, -ta atau -nā, bersambung dengannya.",
    "The doer of the past verb, and its negation":
        "Pelaku fiil lampau, dan penafiannya",
    "Find the doer of a past verb, whether it is named after the verb, joined to its end or hidden in it; say whose it is; and read a past made negative by mā or by lam.":
        "Cari pelaku fiil lampau, sama ada disebut selepas fiil, bersambung di hujungnya atau tersembunyi di dalamnya; nyatakan siapa dia; dan baca fiil lampau yang dinafikan dengan mā atau lam.",
    "Whose is the doer of each highlighted past verb: the speaker, the one spoken to, or someone absent?":
        "Siapa pelaku setiap fiil lampau yang diserlahkan: orang yang bercakap, yang diajak bercakap, atau yang tidak hadir?",
    "Anʿamta in al-Fātiḥa, ʿabadtum in al-Kāfirūn, aʿṭaynāka in al-Kawthar: in each, who did it is in the last letters of the verb itself. Read them and you know whether God, the Prophet or the listener is meant, before any other word of the āya. And mā aghnā ʿanhu māluhu in al-Masad shows how the same verb is denied.":
        "Anʿamta dalam al-Fātiḥa, ʿabadtum dalam al-Kāfirūn, aʿṭaynāka dalam al-Kawthar: pada setiap satu, siapa yang melakukannya ada pada huruf-huruf terakhir fiil itu sendiri. Baca huruf-huruf itu dan anda tahu sama ada yang dimaksudkan Allah, Nabi atau pendengar, sebelum perkataan lain dalam āya itu. Dan mā aghnā ʿanhu māluhu dalam al-Masad menunjukkan bagaimana fiil yang sama dinafikan.",
    "How to find a past verb's doer":
        "Cara mencari pelaku fiil lampau",
    "Find the past verb, and set aside a fa-, wa- or mā in front of it.":
        "Cari fiil lampau, dan ketepikan fa-, wa- atau mā di hadapannya.",
    "Look at its end. -tu or -nā after a silent letter: the speaker. -ta, -ti, -tumā, -tum or -tunna: the one spoken to.":
        "Lihat hujungnya. -tu atau -nā selepas huruf yang mati: orang yang bercakap. -ta, -ti, -tumā, -tum atau -tunna: yang diajak bercakap.",
    "-ū, -ā or -na: someone absent, joined to the verb.":
        "-ū, -ā atau -na: yang tidak hadir, bersambung dengan fiil.",
    "Nothing joined? Look after the verb for a noun in rafʿ: that is the doer. If there is none, the doer is hidden in the verb, “he” or “she”.":
        "Tiada yang bersambung? Cari isim dalam keadaan rafʿ selepas fiil: itulah pelakunya. Jika tiada, pelakunya tersembunyi dalam fiil, “dia” lelaki atau perempuan.",
    "The doer is a noun in rafʿ whose verb comes before it, or a pronoun joined to the verb, or a pronoun hidden in it.":
        "Pelaku ialah isim dalam keadaan rafʿ yang fiilnya datang sebelumnya, atau kata ganti nama yang bersambung dengan fiil, atau kata ganti nama yang tersembunyi di dalamnya.",
    "The joined doers say whose: -tu and -nā the speaker, -ta and its kin the one spoken to, -ū, -ā and -na someone absent.":
        "Pelaku yang bersambung menunjukkan siapa: -tu dan -nā orang yang bercakap, -ta dan yang sejenisnya yang diajak bercakap, -ū, -ā dan -na yang tidak hadir.",
    "Before a named doer the verb stays single. Mā denies the past verb and leaves it as it is; lam puts the present verb in jazm and makes it past.":
        "Sebelum pelaku yang disebut, fiil kekal tunggal. Mā menafikan fiil lampau dan membiarkannya seperti asal; lam menjadikan fiil kini jazm dan menjadikannya lampau.",
    "The doer":
        "Pelaku",
    "Ibn Ājurrūm defines the [[faail|doer]], the fāʿil: a noun in rafʿ whose verb is mentioned before it. Idhā jāʾa naṣru llāhi, “when the help of God comes”: jāʾa is the verb, naṣru the doer, in rafʿ with ḍamma. The verb comes first; the doer follows.":
        "Ibn Ājurrūm mentakrifkan [[faail|pelaku]], fāʿil: isim dalam keadaan rafʿ yang fiilnya disebut sebelumnya. Idhā jāʾa naṣru llāhi, “apabila datang pertolongan Allah”: jāʾa fiilnya, naṣru pelakunya, dalam keadaan rafʿ dengan ḍamma. Fiil datang dahulu; pelaku mengikutinya.",
    "Naṣru llāhi, “the help of God”: the doer of jāʾa, in rafʿ.":
        "Naṣru llāhi, “pertolongan Allah”: pelaku jāʾa, dalam keadaan rafʿ.",
    "Kayfa faʿala rabbuka, “how your Lord dealt”: rabbu, the doer of faʿala.":
        "Kayfa faʿala rabbuka, “bagaimana Tuhanmu telah bertindak”: rabbu, pelaku faʿala.",
    "Twelve doers joined to the verb":
        "Dua belas pelaku yang bersambung dengan fiil",
    "The doer can also be a pronoun, and then it is part of the verb. Ibn Ājurrūm lists twelve, all on ḍaraba, “he struck”. For the speaker: ḍarabtu, “I”, and ḍarabnā, “we”. For the one spoken to: ḍarabta to a man, ḍarabti to a woman, ḍarabtumā to two, ḍarabtum to men, ḍarabtunna to women. For someone absent: ḍaraba, “he”, ḍarabat, “she”, ḍarabā, “they two”, ḍarabū, “they”, men, and ḍarabna, “they”, women. Unvowelled, the first and third to fifth all look alike, ضربت; only the vowel tells them apart.":
        "Pelaku boleh juga berupa kata ganti nama, dan ketika itu ia sebahagian daripada fiil. Ibn Ājurrūm menyenaraikan dua belas, semuanya pada ḍaraba, “dia telah memukul”. Untuk orang yang bercakap: ḍarabtu, “saya”, dan ḍarabnā, “kami”. Untuk yang diajak bercakap: ḍarabta kepada seorang lelaki, ḍarabti kepada seorang perempuan, ḍarabtumā kepada dua orang, ḍarabtum kepada lelaki, ḍarabtunna kepada perempuan. Untuk yang tidak hadir: ḍaraba, “dia” lelaki, ḍarabat, “dia” perempuan, ḍarabā, “mereka berdua”, ḍarabū, “mereka”, lelaki, dan ḍarabna, “mereka”, perempuan. Tanpa baris, yang pertama dan yang ketiga hingga kelima kelihatan sama, ضربت; hanya barisnya yang membezakan.",
    "Yā laytanī qaddamtu, “if only I had sent ahead”: -tu, “I”.":
        "Yā laytanī qaddamtu, “alangkah baiknya jika dahulu saya telah mendahulukan”: -tu, “saya”.",
    "Laqad khalaqnā l-insāna, “We created man”: -nā, “We”.":
        "Laqad khalaqnā l-insāna, “Kami telah mencipta manusia”: -nā, “Kami”.",
    "Anʿamta ʿalayhim, “You have blessed”: -ta, “You”.":
        "Anʿamta ʿalayhim, “Engkau telah beri nikmat”: -ta, “Engkau”.",
    "Mā ʿabadtum, “what you worshipped”: -tum, “you”, men.":
        "Mā ʿabadtum, “apa yang kamu sembah”: -tum, “kamu”, lelaki.",
    "Alladhīna āmanū, “those who believed”: -ū, “they”.":
        "Alladhīna āmanū, “orang yang beriman”: -ū, “mereka”.",
    "The doer you cannot see":
        "Pelaku yang tidak kelihatan",
    "In ḍaraba and ḍarabat nothing is written for the doer, yet Ibn Ājurrūm counts them among the twelve: the doer is there, unseen. Ibn Hishām calls such a pronoun [[mustatir]], hidden; his examples are present verbs, aqūmu and taqūmu. In Alladhī khalaqa, “who created”, the doer of khalaqa is hidden in it, “He”. A -t on the verb, as in tabbat, is only the sign of a feminine doer, not the doer.":
        "Pada ḍaraba dan ḍarabat tiada apa yang ditulis untuk pelaku, namun Ibn Ājurrūm memasukkannya dalam dua belas itu: pelakunya ada, cuma tidak kelihatan. Ibn Hishām menamakan kata ganti nama seperti itu [[mustatir]], tersembunyi; contoh-contohnya fiil kini, aqūmu dan taqūmu. Pada Alladhī khalaqa, “yang telah mencipta”, pelaku khalaqa tersembunyi di dalamnya, “Dia”. -t pada fiil, seperti pada tabbat, hanya tanda pelaku muannas, bukan pelakunya.",
    "Khalaqa l-insāna, “He created man”: the doer is hidden, “He”.":
        "Khalaqa l-insāna, “Dia telah mencipta manusia”: pelakunya tersembunyi, “Dia”.",
    "Wa-mā kasaba, “and what he earned”: hidden, “he”, Abū Lahab.":
        "Wa-mā kasaba, “dan apa yang dia usahakan”: tersembunyi, “dia”, Abū Lahab.",
    "The verb stays single before its doer":
        "Fiil kekal tunggal sebelum pelakunya",
    "When the doer is named after the verb, the verb takes no sign of two or of many. Ibn Hishām: you say qāma rajulāni, “two men stood”, and qāma rijālun, “men stood”, as you say qāma rajulun. So qad aflaḥa l-muʾminūna, “the believers have succeeded”: many believers, one aflaḥa. The verb still takes the silent -t of lesson 20 for a feminine doer, and with a plural doer Ibn Hishām allows it or not.":
        "Apabila pelaku disebut selepas fiil, fiil tidak menerima tanda dua atau ramai. Kata Ibn Hishām: anda menyebut qāma rajulāni, “dua lelaki berdiri”, dan qāma rijālun, “lelaki-lelaki berdiri”, sebagaimana anda menyebut qāma rajulun. Maka qad aflaḥa l-muʾminūna, “sungguh berjaya orang yang beriman”: orang berimannya ramai, aflaḥa-nya satu. Fiil masih menerima -t yang tidak berbaris dari pelajaran 20 untuk pelaku muannas, dan untuk pelaku jamak Ibn Hishām membenarkan ia dipakai atau tidak.",
    "Qad aflaḥa l-muʾminūna: al-muʾminūna, plural, is the doer of a singular aflaḥa.":
        "Qad aflaḥa l-muʾminūna: al-muʾminūna, jamak, ialah pelaku bagi aflaḥa yang tunggal.",
    "Qālati l-aʿrābu, “the Bedouin said”: a plural doer, and qālat takes the -t. This is Ibn Hishām's own example.":
        "Qālati l-aʿrābu, “orang-orang Arab Badwi berkata”: pelakunya jamak, dan qālat menerima -t. Ini contoh Ibn Hishām sendiri.",
    "Denying the past: mā and lam":
        "Menafikan masa lampau: mā dan lam",
    "There are two ways to say something was not done. Mā before the past verb: mā aghnā ʿanhu māluhu, “his wealth did not avail him”. Ibn Hishām says that mā, before a verb, does not govern it, so the past verb is unchanged. Or [[lam]] before the present verb: it puts the verb in jazm and turns its time to the past. His example is from al-Ikhlāṣ: lam yalid wa-lam yūlad, “He did not beget, nor was He begotten”.":
        "Ada dua cara menyatakan sesuatu tidak dilakukan. Mā sebelum fiil lampau: mā aghnā ʿanhu māluhu, “tidaklah berguna kepadanya hartanya”. Ibn Hishām berkata mā, apabila sebelum fiil, tidak mengubahnya, maka fiil lampau kekal seperti asal. Atau [[lam]] sebelum fiil kini: ia menjadikan fiil itu jazm dan mengubah masanya kepada lampau. Contohnya dari al-Ikhlāṣ: lam yalid wa-lam yūlad, “Dia tidak beranak dan tidak pula diperanakkan”.",
    "Mā aghnā ʿanhu māluhu: mā denies, and aghnā keeps its form.":
        "Mā aghnā ʿanhu māluhu: mā menafikan, dan aghnā kekal pada bentuknya.",
    "Māluhu, “his wealth”: in rafʿ, the doer of aghnā, with ʿanhu, “him”, between them.":
        "Māluhu, “hartanya”: dalam keadaan rafʿ, pelaku aghnā, dengan ʿanhu, “kepadanya”, di antara kedua-duanya.",
    "Lam yalid, “He did not beget”: a present verb in jazm after lam, telling of the past.":
        "Lam yalid, “Dia tidak beranak”: fiil kini dalam keadaan jazm selepas lam, menceritakan masa lampau.",
    "the doer":
        "pelaku",
    "The noun in rafʿ whose verb comes before it: naṣru in jāʾa naṣru llāhi. It may be a pronoun joined to the verb, -tu, -nā, -ū, or hidden in it.":
        "Isim dalam keadaan rafʿ yang fiilnya datang sebelumnya: naṣru pada jāʾa naṣru llāhi. Ia boleh berupa kata ganti nama yang bersambung dengan fiil, -tu, -nā, -ū, atau tersembunyi di dalamnya.",
    "not (of the past)":
        "tidak (untuk masa lampau)",
    "A particle that puts the present verb in jazm and turns its time to the past: lam yalid, “He did not beget”.":
        "Huruf yang menjadikan fiil kini jazm dan mengubah masanya kepada lampau: lam yalid, “Dia tidak beranak”.",
    "Speaker: -tu, “I”, or -nā, “we”, is joined to it.":
        "Orang yang bercakap: -tu, “saya”, atau -nā, “kami”, bersambung dengannya.",
    "Spoken to: -ta, -ti, -tum, -tumā or -tunna, “you”, is joined to it.":
        "Yang diajak bercakap: -ta, -ti, -tum, -tumā atau -tunna, “engkau” atau “kamu”, bersambung dengannya.",
    "Absent: the doer is -ū, -ā or -na, or a noun named after it, or hidden in the verb.":
        "Tidak hadir: pelakunya -ū, -ā atau -na, atau isim yang disebut selepasnya, atau tersembunyi dalam fiil.",
    "The verbal sentence":
        "Jumlah fi'liyyah",
    "Tell a verbal sentence from a nominal one by its first word, and say whether a noun in rafʿ is the doer of a verb or the mubtadaʾ of its sentence.":
        "Bezakan jumlah fi'liyyah daripada jumlah ismiyyah melalui perkataan pertamanya, dan tentukan sama ada isim dalam keadaan rafʿ ialah pelaku sesuatu fiil atau mubtadaʾ jumlahnya.",
    "Is each highlighted noun in rafʿ the doer of a verb, or the mubtadaʾ of its sentence?":
        "Adakah setiap isim dalam keadaan rafʿ yang diserlahkan itu pelaku sesuatu fiil, atau mubtadaʾ jumlahnya?",
    "Idhā jāʾa naṣru llāhi in al-Naṣr opens with its verb; al-raḥmānu, then ʿallama l-qurʾāna, in al-Raḥmān opens with a noun. Both hold a verb and a noun in rafʿ, yet they are two kinds of sentence, and the noun does a different job in each. Seeing which is the first step in reading any āya that has a verb in it.":
        "Idhā jāʾa naṣru llāhi dalam al-Naṣr bermula dengan fiilnya; al-raḥmānu, kemudian ʿallama l-qurʾāna, dalam al-Raḥmān bermula dengan isim. Kedua-duanya mengandungi fiil dan isim dalam keadaan rafʿ, namun kedua-duanya dua jenis jumlah, dan isimnya memainkan peranan yang berbeza dalam setiap satu. Mengenal jenisnya ialah langkah pertama membaca mana-mana āya yang ada fiil di dalamnya.",
    "How to tell the doer from the mubtadaʾ":
        "Cara membezakan pelaku daripada mubtadaʾ",
    "Find the head of the sentence: look past a particle such as qad, lam, fa- or wa- to the first verb or noun.":
        "Cari pangkal jumlah: langkau huruf seperti qad, lam, fa- atau wa- hingga fiil atau isim yang pertama.",
    "A verb at the head: the sentence is verbal. Its doer is the noun in rafʿ after it, or a pronoun joined to it or hidden in it.":
        "Fiil di pangkal: jumlah itu jumlah fi'liyyah. Pelakunya isim dalam keadaan rafʿ selepasnya, atau kata ganti nama yang bersambung dengannya atau tersembunyi di dalamnya.",
    "A noun in rafʿ at the head: the sentence is nominal, and that noun is the mubtadaʾ, even if a verb comes after it.":
        "Isim dalam keadaan rafʿ di pangkal: jumlah itu jumlah ismiyyah, dan isim itu mubtadaʾ, walaupun selepasnya ada fiil.",
    "A noun in rafʿ further on: read the endings, since a doer can follow the one the verb acts on.":
        "Isim dalam keadaan rafʿ lebih ke belakang: baca baris akhirnya, kerana pelaku boleh datang selepas yang dikenai fiil.",
    "A sentence is named by its head: verbal if a verb, nominal if a noun. A particle in front does not count.":
        "Jumlah dinamakan menurut pangkalnya: jumlah fi'liyyah jika fiil, jumlah ismiyyah jika isim. Huruf di hadapannya tidak dikira.",
    "In a verbal sentence the doer comes after its verb, usually straight after, or is joined to it or hidden in it.":
        "Dalam jumlah fi'liyyah, pelaku datang selepas fiilnya, biasanya terus selepasnya, atau bersambung dengannya atau tersembunyi di dalamnya.",
    "A noun in rafʿ at the head is the mubtadaʾ, even when a verb follows: the doer never comes before its verb.":
        "Isim dalam keadaan rafʿ di pangkal ialah mubtadaʾ, walaupun ada fiil selepasnya: pelaku tidak pernah datang sebelum fiilnya.",
    "Named by its first word":
        "Dinamakan menurut perkataan pertamanya",
    "Ibn Hishām names a sentence by the word at its head. If it is a verb, the sentence is [[jumla_filiyya|verbal]]: qāma zaydun, “Zayd stood”. If it is a noun, it is [[jumla_ismiyya|nominal]], like zaydun qāʾimun, “Zayd is standing”, the sentence of lesson 10.":
        "Ibn Hishām menamakan jumlah menurut perkataan di pangkalnya. Jika perkataan itu fiil, jumlah itu [[jumla_filiyya|jumlah fi'liyyah]]: qāma zaydun, “Zayd telah berdiri”. Jika isim, ia [[jumla_ismiyya|jumlah ismiyyah]], seperti zaydun qāʾimun, “Zayd sedang berdiri”, jumlah dari pelajaran 10.",
    "Tabbat yadā abī lahabin wa-tabba: its head is the verb tabbat. A verbal sentence.":
        "Tabbat yadā abī lahabin wa-tabba: pangkalnya fiil tabbat. Jumlah fi'liyyah.",
    "Allāhu l-ṣamadu, “God, the Eternal”: two nouns, no verb. A nominal sentence.":
        "Allāhu l-ṣamadu, “Allah Yang Maha Kekal”: dua isim, tanpa fiil. Jumlah ismiyyah.",
    "The verb, then its doer":
        "Fiil, kemudian pelakunya",
    "In a verbal sentence the verb comes first and its doer after it. Ibn Ājurrūm's first example of a named doer is the same qāma zaydun: the verb, then zaydun in rafʿ. When the doer is a pronoun, joined or hidden as in lesson 21, the verb carries its own doer: khalaqa, “He created”.":
        "Dalam jumlah fi'liyyah, fiil datang dahulu dan pelakunya selepasnya. Contoh pertama Ibn Ājurrūm bagi pelaku yang disebut ialah qāma zaydun yang sama: fiil, kemudian zaydun dalam keadaan rafʿ. Jika pelakunya kata ganti nama, bersambung atau tersembunyi seperti dalam pelajaran 21, fiil itu membawa pelakunya sendiri: khalaqa, “Dia telah mencipta”.",
    "Idhā jāʾa naṣru llāhi, “when the help of God comes”: jāʾa, then its doer naṣru.":
        "Idhā jāʾa naṣru llāhi, “apabila datang pertolongan Allah”: jāʾa, kemudian pelakunya naṣru.",
    "Wa-akhrajati l-arḍu athqālahā, “and the earth brings out its burdens”: al-arḍu, the doer of akhrajat.":
        "Wa-akhrajati l-arḍu athqālahā, “dan bumi mengeluarkan beban-beban beratnya”: al-arḍu, pelaku akhrajat.",
    "Wa-jāʾa rabbuka, “and your Lord comes”: rabbu, the doer of jāʾa.":
        "Wa-jāʾa rabbuka, “dan datanglah Tuhanmu”: rabbu, pelaku jāʾa.",
    "A particle in front does not count":
        "Huruf di hadapan tidak dikira",
    "Ibn Hishām adds that a particle before the head does not count: qad qāma zaydun, “Zayd has stood”, is still a verbal sentence. Look past qad, lam, fa- or wa- to the first verb or noun.":
        "Ibn Hishām menambah bahawa huruf sebelum pangkal jumlah tidak dikira: qad qāma zaydun, “Zayd sungguh telah berdiri”, tetap jumlah fi'liyyah. Langkau qad, lam, fa- atau wa- hingga fiil atau isim yang pertama.",
    "Qad aflaḥa l-muʾminūna: qad is a particle, so the head is aflaḥa, and al-muʾminūna is its doer.":
        "Qad aflaḥa l-muʾminūna: qad ialah huruf, jadi pangkalnya aflaḥa, dan al-muʾminūna pelakunya.",
    "Wa-qāla l-insānu, “and man says”: past the wa-, the head is qāla; al-insānu is its doer.":
        "Wa-qāla l-insānu, “dan manusia berkata”: selepas wa-, pangkalnya qāla; al-insānu pelakunya.",
    "A noun first: the sentence is nominal":
        "Isim dahulu: jumlah itu jumlah ismiyyah",
    "Ibn Hishām says the doer's verb never comes after it. So when a noun in rafʿ opens the sentence and a verb follows, the noun is not that verb's doer. In al-raḥmānu ʿallama l-qurʾāna, “the Most Merciful taught the Qurʾān”, al-raḥmānu is the [[mubtada]], as in lesson 10. ʿAllama has its own doer hidden in it, “He”, and the verb with its doer is the khabar.":
        "Ibn Hishām berkata fiil tidak pernah datang selepas pelakunya. Maka apabila isim dalam keadaan rafʿ membuka jumlah dan diikuti fiil, isim itu bukan pelaku fiil tersebut. Dalam al-raḥmānu ʿallama l-qurʾāna, “Yang Maha Pemurah telah mengajarkan al-Qur'an”, al-raḥmānu ialah [[mubtada]], seperti dalam pelajaran 10. ʿAllama mempunyai pelakunya sendiri yang tersembunyi di dalamnya, “Dia”, dan fiil bersama pelakunya itulah khabarnya.",
    "Al-raḥmānu: it opens the sentence, so it is the mubtadaʾ.":
        "Al-raḥmānu: ia membuka jumlah, jadi ia mubtadaʾ.",
    "ʿAllama l-qurʾāna: its doer is hidden, “He”. Ibn Ājurrūm counts a verb with its doer among the kinds of khabar.":
        "ʿAllama l-qurʾāna: pelakunya tersembunyi, “Dia”. Ibn Ājurrūm memasukkan fiil bersama pelakunya dalam jenis-jenis khabar.",
    "Al-raḥmānu ʿalā l-ʿarshi stawā, “the Most Merciful rose over the Throne”: again a noun first, then the verb.":
        "Al-raḥmānu ʿalā l-ʿarshi stawā, “Yang Maha Pemurah bersemayam di atas ʿArasy”: sekali lagi isim dahulu, kemudian fiil.",
    "The doer can come later":
        "Pelaku boleh datang kemudian",
    "The doer usually comes straight after its verb, but Ibn Hishām allows it to come after the one the verb acts on: wa-laqad jāʾa āla firʿawna l-nudhuru, “and the warnings came to the people of Pharaoh”. Āla is in naṣb, the one reached; al-nudhuru is in rafʿ, the doer. In wa-idhi btalā ibrāhīma rabbuhu, “and when his Lord tested Ibrāhīm”, he says the doer must come later. Read the endings, not only the order.":
        "Pelaku biasanya datang terus selepas fiilnya, tetapi Ibn Hishām membenarkannya datang selepas yang dikenai fiil: wa-laqad jāʾa āla firʿawna l-nudhuru, “dan sungguh telah datang amaran-amaran kepada kaum Firʿaun”. Āla dalam keadaan naṣb, yang didatangi; al-nudhuru dalam keadaan rafʿ, pelakunya. Pada wa-idhi btalā ibrāhīma rabbuhu, “dan ketika Tuhannya menguji Ibrāhīm”, beliau berkata pelakunya wajib datang kemudian. Baca baris akhirnya, bukan susunannya sahaja.",
    "The practice asks only about a noun right after its verb or at the head of its sentence. A doer that comes later, like these two, is left out, and so is a noun after kāna or after a passive verb: both have their own lessons.":
        "Latihan ini hanya bertanya tentang isim yang terus selepas fiilnya atau di pangkal jumlahnya. Pelaku yang datang kemudian, seperti dua ini, tidak dimasukkan, begitu juga isim selepas kāna atau selepas fiil pasif: kedua-duanya ada pelajarannya sendiri.",
    "Al-nudhuru, “the warnings”: in rafʿ, the doer, after āla.":
        "Al-nudhuru, “amaran-amaran”: dalam keadaan rafʿ, pelakunya, selepas āla.",
    "Ibrāhīma: in naṣb, the one tested.":
        "Ibrāhīma: dalam keadaan naṣb, yang diuji.",
    "Rabbuhu, “his Lord”: in rafʿ, the doer, after ibrāhīma.":
        "Rabbuhu, “Tuhannya”: dalam keadaan rafʿ, pelakunya, selepas ibrāhīma.",
    "the verbal sentence":
        "jumlah fi'liyyah",
    "A sentence whose head is a verb: qāma zaydun, “Zayd stood”. A particle in front of it does not count.":
        "Jumlah yang pangkalnya fiil: qāma zaydun, “Zayd telah berdiri”. Huruf di hadapannya tidak dikira.",
    "the nominal sentence":
        "jumlah ismiyyah",
    "A sentence whose head is a noun: zaydun qāʾimun, “Zayd is standing”.":
        "Jumlah yang pangkalnya isim: zaydun qāʾimun, “Zayd sedang berdiri”.",
    "Doer: it comes straight after its verb, and the verb has no doer written on it.":
        "Pelaku: ia datang terus selepas fiilnya, dan pada fiil itu tiada pelaku yang tertulis.",
    "Mubtadaʾ: it opens the sentence. A doer never comes before its verb.":
        "Mubtadaʾ: ia membuka jumlah. Pelaku tidak pernah datang sebelum fiilnya.",
},
}
