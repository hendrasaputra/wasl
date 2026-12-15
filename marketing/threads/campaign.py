# SPDX-License-Identifier: GPL-3.0-or-later
# Wasl - a verifiable nasab. Copyright (C) 2026 Hendra Saputra.
"""A four-week Threads campaign for learn.html, in Indonesian, in the author's own voice.

This file holds NO Arabic. Every Arabic string on a card is fetched by render.py from the
data the site already checks: a Qurʾān reference (Quranic Arabic Corpus), a lesson's matn
(re-read by validate.py), a dictionary entry pinned in tools/roots.py. render.py fails if a
single Arabic letter is typed here. Indonesian lesson text is fetched from the reviewed
learn_i18n by its English, so a card cannot drift from the page.

Slide kinds (render.py draws them):
  cover   kicker, ar, title, sub, plate
  text    kicker, ar?, heading, body
  ex      kicker, heading, items: [(ref, note)]      a note of None takes the lesson's own
  quote   kicker, lesson, step, heading, note        the step's matn, with its source
  recap   kicker, lesson                             the lesson's "In short"
  word    ref, root, notes                           one word of al-Fātiḥa
  root    root, kin, refs                            one root
  answer  ref, answer, body
  cta     heading, body
"""

URL = "wasl.hensap.id/learn.html"
TOPIC = "Belajar Bahasa Arab"      # Threads allows one topic per post

POSTS = [
# ------------------------------------------------------------------------------ week 1
{"id": "w1-1-launch", "week": 1, "day": "Senin", "series": "Pembuka", "plate": "pen",
 "caption":
"""Aku lagi belajar bahasa Arab Al-Qur'an, pelan-pelan, dari kitab nahwu dasar: al-Ājurrūmiyya dan Qaṭr al-Nadā.

Catatan belajarku aku rapikan jadi website. Gratis, tanpa daftar, bisa dibuka di HP.

Yang aku jaga: tiap kaidah dikutip langsung dari kitabnya, dan tiap contoh adalah kata asli dari Al-Qur'an, dicek ke Quranic Arabic Corpus. Mulainya dari al-Fātiḥa, yang sudah kita hafal.

Aku juga masih belajar, jadi kalau ada yang keliru, tolong koreksi ya.
""" + URL,
 "slides": [
  {"kind": "cover", "plate": "pen", "ar": "1:2", "kicker": "Catatan belajar",
   "title": "Belajar bahasa Arab Al-Qur'an, mulai dari al-Fātiḥa",
   "sub": "Sambil aku sendiri belajar"},
  {"kind": "ex", "kicker": "Mulai dari yang sudah hafal",
   "heading": "Tiap kata punya jenis",
   "items": [("1:2:1", "Al-ḥamdu, “pujian”: isim, karena menerima al-."),
             ("1:5:2", "Naʿbudu, “kami menyembah”: fiil."),
             ("1:2:2:1", "Li-, “bagi”: huruf.")]},
  {"kind": "quote", "lesson": 1, "step": "Three kinds, and no fourth",
   "kicker": "Dikutip dari kitabnya",
   "heading": "Kaidahnya tidak aku karang",
   "note": "Tiap pelajaran menampilkan kalimat aslinya dari kitab, dengan halamannya."},
  {"kind": "text", "kicker": "Dicek, bukan diingat",
   "heading": "Contohnya kata asli Al-Qur'an",
   "body": "Setiap contoh ditulis sebagai rujukan surah:ayat:kata. Sebuah script mencocokkan klaimnya (isim atau fiil, rafʿ atau khafḍ) dengan analisis Quranic Arabic Corpus. Yang tidak cocok tidak ikut tampil."},
  {"kind": "text", "kicker": "Isinya",
   "heading": "Sembilan belas pelajaran, satu kamus akar kata",
   "body": "Dari jenis kata sampai akar dan wazan. Tiap pelajaran ada latihannya, dan semuanya bisa dibaca dalam bahasa Indonesia, Melayu, atau Inggris."},
  {"kind": "cta", "heading": "Belajar bareng, yuk",
   "body": "Gratis, tanpa daftar. Kalau ada yang keliru, kasih tahu aku."},
 ]},

{"id": "w1-2-kata-bismi", "week": 1, "day": "Rabu", "series": "Kata dari al-Fātiḥa",
 "plate": "paper",
 "caption":
"""Kata pertama di al-Fātiḥa ternyata bukan satu kata.

Bismi = bi- (“dengan”), sebuah huruf, + ism (“nama”), sebuah isim. Ahli nahwu menghitungnya dua kata, walaupun ditulis tanpa spasi.

Ism inilah asal istilah “isim” yang kita pakai.

Catatan lengkapnya di pelajaran 1: """ + URL,
 "slides": [
  {"kind": "word", "ref": "1:1:1",
   "notes": ["Bi-, “dengan”: huruf, ditulis menyambung.",
             "Ism, “nama”: isim, dalam keadaan khafḍ karena bi- di depannya."]},
 ]},

{"id": "w1-3-tebak-ihdina", "week": 1, "day": "Jumat", "series": "Coba tebak",
 "poll": ["Isim", "Fiil", "Huruf", "Fiil + isim"],
 "caption":
"""Coba tebak dulu, jangan buka catatan 😄

Ihdinā, “tunjukilah kami”, di al-Fātiḥa ayat 6. Kata ini isim, fiil, atau huruf?

Jawabannya besok di balasan.""",
 "reply":
"""Jawabannya: fiil + isim.

Ihdi, “tunjukilah”, adalah fiil perintah. -nā, “kami”, adalah kata ganti, dan kata ganti termasuk isim. Satu tulisan, dua kata.

Yang bikin aku kaget: perintah tidak menerima satu pun tanda fiil yang biasa (qad, sa-, sawfa). Makanya gampang ketipu.

Pelajaran 1: """ + URL,
 "slides": [
  {"kind": "answer", "ref": "1:6:1", "answer": "Fiil + isim",
   "body": ["Ihdi, “tunjukilah”: fiil perintah.",
            "-nā, “kami”: kata ganti, jadi isim."]},
 ]},

{"id": "w1-4-akar-elm", "week": 1, "day": "Minggu", "series": "Satu akar, banyak kata",
 "plate": "paper",
 "caption":
"""Ilmu, alim, ulama, maklumat. Bahkan “alam”.

Semuanya dari satu akar Arab: ʿain, lām, mīm. Bahasa Arab membangun kata dengan cara ini: tiga huruf akar, dituangkan ke dalam pola (wazan).

Di al-Fātiḥa akar ini muncul di al-ʿālamīna, “seluruh alam”.

Aku baru sadar betapa banyak bahasa Indonesia yang sebenarnya sudah “kenal” akar Arab. Pelajaran 19: """ + URL,
 "slides": [
  {"kind": "root", "root": "Elm", "kin": ["ilmu", "alim", "ulama", "maklumat", "alam"],
   "refs": ["1:2:4", "96:4:2", "96:5:5"]},
  {"kind": "dict", "root": "Elm", "work": "Maqayis",
   "tr": "ʿAin, lām, dan mīm adalah satu akar yang sahih: menunjukkan suatu tanda pada sesuatu, yang membedakannya dari yang lain."},
 ]},

# ------------------------------------------------------------------------------ week 2
{"id": "w2-1-pelajaran-1", "week": 2, "day": "Senin", "series": "Catatan pelajaran",
 "lesson": 1, "plate": "night",
 "caption":
"""Catatan pelajaran 1: kalam dan tiga jenisnya.

Setiap kata dalam bahasa Arab cuma punya tiga kemungkinan: isim, fiil, atau huruf. Tidak ada jenis keempat.

Yang paling membuka mataku: satu tulisan bisa berisi dua atau tiga kata. Bismi itu dua. Wa-iyyāka juga dua.

Geser untuk ringkasannya. Latihannya pakai al-Fātiḥa: """ + URL,
 "slides": [
  {"kind": "cover", "plate": "night", "lesson": 1},
  {"kind": "text", "lesson": 1, "kicker": "Kenapa ini penting", "field": "why"},
  {"kind": "quote", "lesson": 1, "step": "Three kinds, and no fourth",
   "kicker": "Dari al-Ājurrūmiyya", "heading": "Tiga jenis, dan tidak ada yang keempat",
   "note": "“Bagiannya ada tiga: isim, fiil, dan huruf yang datang untuk suatu makna.”"},
  {"kind": "ex", "lesson": 1, "kicker": "Contohnya", "heading": "Tiga jenis di al-Fātiḥa",
   "items": [("1:6:2", None), ("1:5:4", None), ("1:7:8:2", None)]},
  {"kind": "recap", "lesson": 1},
  {"kind": "cta", "heading": "Coba latihannya", "body": "Tebak jenis tiap kata al-Fātiḥa, langsung di HP."},
 ]},

{"id": "w2-2-kata-rabbi", "week": 2, "day": "Rabu", "series": "Kata dari al-Fātiḥa",
 "plate": "paper",
 "caption":
"""Rabbi l-ʿālamīna, “Tuhan seluruh alam”.

Rabbi berakhiran -i: keadaan khafḍ. Kenapa? Karena kata sebelumnya, li-llāhi, dan rabbi mengikutinya.

Rabbi juga tidak memakai al-, tapi tetap makrifat (tertentu), karena disandarkan ke al-ʿālamīna. Ini namanya iḍāfa, nanti ada pelajarannya sendiri.

""" + URL,
 "slides": [
  {"kind": "word", "ref": "1:2:3",
   "notes": ["Isim, dalam keadaan khafḍ: berakhiran kasra.",
             "Tanpa al- dan tanpa tanwīn, karena disandarkan ke al-ʿālamīna."]},
 ]},

{"id": "w2-3-tebak-allahi", "week": 2, "day": "Jumat", "series": "Coba tebak",
 "poll": ["Artinya beda", "Beda qiraat", "Posisinya di kalimat", "Biar enak dibaca"],
 "caption":
"""Di al-Fātiḥa: li-llāhi. Di al-Ikhlāṣ: Allāhu aḥad.

Kata yang sama, akhirnya beda: -i dan -u. Kenapa?

Jawabannya besok.""",
 "reply":
"""Jawabannya: posisinya di kalimat.

Kata Allāh-nya tidak berubah. Yang berubah adalah apa yang ada sebelumnya dan perannya di kalimat. Setelah li-, “bagi”, ia jadi Allāhi (khafḍ). Di al-Ikhlāṣ ia Allāhu (rafʿ).

Perubahan akhir kata ini namanya iʿrāb, dan ini yang membuat harakat terakhir jadi “keterangan” posisi kata.

Pelajaran 2: """ + URL,
 "slides": [
  {"kind": "answer2", "refs": [("1:2:2", "Li-llāhi: setelah li-, Allāhi dalam keadaan khafḍ."),
                               ("112:1:3", "Di al-Ikhlāṣ: Allāhu, rafʿ.")],
   "answer": "Posisinya di kalimat"},
 ]},

{"id": "w2-4-akar-rhm", "week": 2, "day": "Minggu", "series": "Satu akar, banyak kata",
 "plate": "paper",
 "caption":
"""Rahmat, rahim, Rahman, silaturahmi.

Satu akar: rāʾ, ḥāʾ, mīm. Ibn Fāris di kamus Maqāyīs al-Lugha menulis bahwa akar ini satu, maknanya kelembutan, kasih, dan belas kasihan.

Dan “rahim” (kandungan) juga dari akar yang sama. Kasih sayang dan rahim ibu, satu akar.

Setiap bismillah kita mengucapkan dua kata dari akar ini. """ + URL,
 "slides": [
  {"kind": "root", "root": "rHm", "kin": ["rahmat", "rahim", "Rahman", "silaturahmi"],
   "refs": ["1:1:3", "1:1:4"]},
  {"kind": "dict", "root": "rHm", "work": "Maqayis",
   "tr": "Rāʾ, ḥāʾ, dan mīm adalah satu akar yang menunjukkan kelembutan, kasih, dan belas kasihan."},
 ]},

# ------------------------------------------------------------------------------ week 3
{"id": "w3-1-pelajaran-2", "week": 3, "day": "Senin", "series": "Catatan pelajaran",
 "lesson": 2, "plate": "night",
 "caption":
"""Catatan pelajaran 2: iʿrāb, kenapa akhir kata berubah.

Dulu aku kira harakat terakhir cuma soal bacaan. Ternyata itu informasi: -u, -a, -i, atau mati memberi tahu posisi kata di kalimat.

Ada empat keadaan: rafʿ, naṣb, khafḍ, dan jazm. Isim tidak pernah jazm, fiil tidak pernah khafḍ.

Geser untuk contohnya dari al-Fātiḥa dan al-Ikhlāṣ. """ + URL,
 "slides": [
  {"kind": "cover", "plate": "night", "lesson": 2},
  {"kind": "text", "lesson": 2, "kicker": "Kenapa ini penting", "field": "why"},
  {"kind": "ex", "lesson": 2, "kicker": "Empat keadaan", "heading": "Dengar harakat terakhirnya",
   "items": [("1:2:1", None), ("1:6:2", None), ("1:2:3", None), ("112:3:2", None)]},
  {"kind": "quote", "lesson": 2, "step": "What iʿrāb is",
   "kicker": "Dari al-Ājurrūmiyya", "heading": "Apa itu iʿrāb",
   "note": "“Iʿrāb adalah berubahnya akhir kata karena berbedanya unsur yang masuk mengaturnya, terlihat atau secara taqdir.”"},
  {"kind": "recap", "lesson": 2},
  {"kind": "cta", "heading": "Coba latihannya", "body": "Tentukan keadaan tiap kata, dengan petunjuk langkah demi langkah."},
 ]},

{"id": "w3-2-kata-sirat", "week": 3, "day": "Rabu", "series": "Kata dari al-Fātiḥa",
 "plate": "paper",
 "caption":
"""Ihdinā l-ṣirāṭa l-mustaqīma.

Al-ṣirāṭa berakhiran -a: naṣb. Ia objek dari ihdi, “tunjukilah”.

Dan lihat al-mustaqīma setelahnya: ikut berakhiran -a, ikut memakai al-. Itu naʿt (sifat). Sifat dalam bahasa Arab datang setelah isimnya, sama seperti bahasa Indonesia, dan menyalin akhirannya.

""" + URL,
 "slides": [
  {"kind": "word", "ref": "1:6:2",
   "notes": ["Isim dengan al-, dalam keadaan naṣb: berakhiran fatḥa.",
             "Al-mustaqīma setelahnya ikut naṣb: naʿt yang mengikuti isimnya."]},
 ]},

{"id": "w3-3-tebak-tabbat", "week": 3, "day": "Jumat", "series": "Coba tebak",
 "poll": ["Fiil lampau", "Yad itu muannats", "Ada istrinya", "Variasi bacaan"],
 "caption":
"""Tabbat yadā abī lahab, “binasalah kedua tangan Abū Lahab”.

-t di tabbat adalah tanda muannats (perempuan). Padahal Abū Lahab laki-laki. Kenapa?

Jawabannya besok.""",
 "reply":
"""Jawabannya: karena yad, “tangan”, itu muannats.

Pelaku tabbat adalah yadā, “kedua tangan”, bukan Abū Lahab. Yad muannats walaupun tanpa tanda, jadi fiilnya menerima -t.

Ini yang aku suka dari gender dalam bahasa Arab: ia menunjukkan kata mana yang saling terkait dalam satu ayat.

Pelajaran 4: """ + URL,
 "slides": [
  {"kind": "answer2", "refs": [("111:1:1", None), ("111:1:2", None)],
   "lesson": 4, "answer": "Yad itu muannats"},
 ]},

{"id": "w3-4-akar-ebd", "week": 3, "day": "Minggu", "series": "Satu akar, banyak kata",
 "plate": "paper",
 "caption":
"""Ibadah, abdi, Abdullah.

Satu akar: ʿain, bāʾ, dāl. Yang menarik, Ibn Fāris menulis bahwa akar ini punya dua asal yang seolah berlawanan: satu tentang kelembutan dan kerendahan diri, satu lagi tentang kekerasan dan kekasaran.

Di al-Fātiḥa: iyyāka naʿbudu, “hanya kepada-Mu kami menyembah”. Di surah al-Kāfirūn, akar ini muncul di empat dari enam ayatnya.

""" + URL,
 "slides": [
  {"kind": "root", "root": "Ebd", "kin": ["ibadah", "abdi", "Abdullah"],
   "refs": ["1:5:2", "109:2:2", "109:3:3"]},
  {"kind": "dict", "root": "Ebd", "work": "Maqayis",
   "tr": "ʿAin, bāʾ, dan dāl adalah dua akar yang sahih, seolah berlawanan: yang pertama menunjukkan kelembutan dan kerendahan, yang lain kekerasan dan kekasaran."},
 ]},

# ------------------------------------------------------------------------------ week 4
{"id": "w4-1-pelajaran-4", "week": 4, "day": "Senin", "series": "Catatan pelajaran",
 "lesson": 4, "plate": "night",
 "caption":
"""Catatan pelajaran 4: mudzakkar dan muannats.

Setiap isim dalam bahasa Arab punya gender, termasuk benda. Nār, “api”, muannats tanpa tanda apa pun. Ḥabl, “tali”, mudzakkar.

Yang bikin aku senang: gender ini seperti benang. Fiil dan sifat mengikuti gender isimnya, jadi kita bisa melihat kata mana yang “satu keluarga” dalam satu ayat.

Contohnya dari surah al-Masad. """ + URL,
 "slides": [
  {"kind": "cover", "plate": "night", "lesson": 4},
  {"kind": "text", "lesson": 4, "kicker": "Kenapa ini penting", "field": "why"},
  {"kind": "ex", "lesson": 4, "kicker": "Tanda bukan jenisnya", "heading": "Gender tidak selalu kelihatan",
   "items": [("111:3:2", None), ("111:5:3", None), ("111:4:1", None)]},
  {"kind": "ex", "lesson": 4, "kicker": "Sifat mengikuti isimnya", "heading": "Satu ayat, satu benang",
   "items": [("111:3:3", None), ("1:6:3", None)]},
  {"kind": "recap", "lesson": 4},
  {"kind": "cta", "heading": "Coba latihannya", "body": "Tentukan gender tiap isim di surah al-Masad."},
 ]},

{"id": "w4-2-kata-maghdubi", "week": 4, "day": "Rabu", "series": "Kata dari al-Fātiḥa",
 "plate": "paper",
 "caption":
"""Ghayri l-maghḍūbi ʿalayhim, “bukan jalan mereka yang dimurkai”.

Al-maghḍūbi mengikuti wazan mafʿūl: pola untuk “yang di-…”. Huruf akarnya gh-ḍ-b, “marah”, dan polanya menambahkan ma- dan -ū-.

Begitu kenal pola mafʿūl, banyak kata langsung terbaca: maktūb, “yang ditulis”, maʿlūm, “yang diketahui” (dari situ kata “maklum”!).

""" + URL,
 "slides": [
  {"kind": "word", "ref": "1:7:6", "wazn": True,
   "notes": ["Isim dengan al-, dalam keadaan khafḍ.",
             "Wazan mafʿūl: “yang dikenai” perbuatan."]},
 ]},

{"id": "w4-3-tebak-rabbi", "week": 4, "day": "Jumat", "series": "Coba tebak",
 "poll": ["Karena iḍāfa", "Karena nama Allah", "Karena jamak", "Karena tanda waqaf"],
 "caption":
"""Rabbi l-ʿālamīna.

Rabbi di sini tidak memakai al- dan tidak memakai tanwīn. Kenapa?

Jawabannya besok.""",
 "reply":
"""Jawabannya: karena iḍāfa.

Rabbi disandarkan ke al-ʿālamīna: “Tuhan (dari) seluruh alam”. Dalam iḍāfa, isim pertama melepas al- dan tanwīn, dan isim kedua masuk keadaan khafḍ.

Al-Fātiḥa penuh iḍāfa: bismi llāhi, rabbi l-ʿālamīna, māliki yawmi l-dīni. Sekali kelihatan, rangkaian “… dari …” jadi jelas.

Pelajaran 12: """ + URL,
 "slides": [
  {"kind": "answer2", "refs": [("1:2:3", None), ("1:2:4", None, 5)], "lesson": 12,
   "answer": "Karena iḍāfa"},
 ]},

{"id": "w4-4-akar-rbb", "week": 4, "day": "Minggu", "series": "Satu akar, banyak kata",
 "plate": "paper",
 "caption":
"""Rabb, rabbani, Rabbul ʿālamīn.

Akar rāʾ, bāʾ, bāʾ. Kata rabb sendiri muncul lebih dari sembilan ratus kali di Al-Qur'an.

Al-Rāghib al-Iṣfahānī di al-Mufradāt menulis bahwa rabb pada asalnya bermakna tarbiyah: menumbuhkan sesuatu tahap demi tahap sampai sempurna. Jadi menurut beliau, Rabb dan tarbiyah berangkat dari makna yang sama.

Penutup bulan pertama. Terima kasih sudah belajar bareng. Pelajaran berikutnya sedang aku siapkan. """ + URL,
 "slides": [
  {"kind": "root", "root": "rbb", "kin": ["Rabb", "rabbani"],
   "refs": ["1:2:3", "114:1:3"]},
  {"kind": "dict", "root": "rbb", "work": "Mufradat",
   "tr": "Al-rabb pada asalnya adalah tarbiyah: menumbuhkan sesuatu tahap demi tahap sampai sempurna. Dikatakan rabbahu, rabbāhu, dan rabbabahu."},
 ]},
]
