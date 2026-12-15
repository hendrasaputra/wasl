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
"""Saya sedang belajar bahasa Arab Al-Qur'an pakai kitab nahwu dasar: al-Ājurrūmiyya dan Qaṭr al-Nadā.

Catatan belajarnya saya rapikan jadi website. Gratis, tidak perlu daftar, enak dibuka di HP.

Kaidahnya saya kutip langsung dari kitab, lengkap dengan halamannya. Contohnya kata-kata dari Al-Qur'an, dan analisisnya dicocokkan dengan Quranic Arabic Corpus. Mulainya dari al-Fātiḥa, karena sudah hafal.

Saya juga masih belajar. Kalau ada yang salah, tolong dikoreksi ya.
""" + URL,
 "slides": [
  {"kind": "cover", "plate": "pen", "ar": "1:2", "kicker": "Catatan belajar",
   "title": "Belajar bahasa Arab Al-Qur'an, mulai dari al-Fātiḥa",
   "sub": "Catatan saya selama belajar nahwu"},
  {"kind": "ex", "kicker": "Mulai dari yang sudah hafal",
   "heading": "Setiap kata punya jenis",
   "items": [("1:2:1", "Al-ḥamdu, “pujian”: isim, karena menerima al-."),
             ("1:5:2", "Naʿbudu, “kami menyembah”: fiil."),
             ("1:2:2:1", "Li-, “bagi”: huruf.")]},
  {"kind": "quote", "lesson": 1, "step": "Three kinds, and no fourth",
   "kicker": "Dari kitabnya langsung",
   "heading": "Kaidahnya dikutip dari kitab",
   "note": "Teks aslinya ditampilkan di setiap pelajaran, lengkap dengan nomor halamannya."},
  {"kind": "text", "kicker": "Contoh dari Al-Qur'an",
   "heading": "Setiap contoh dicocokkan dengan korpus",
   "body": "Contohnya ditulis sebagai surah:ayat:kata. Script kecil mengecek apakah klaimnya (isim atau fiil, rafʿ atau khafḍ) sama dengan analisis Quranic Arabic Corpus. Kalau tidak sama, contohnya tidak ditampilkan."},
  {"kind": "text", "kicker": "Isinya",
   "heading": "19 pelajaran dan kamus akar kata",
   "body": "Mulai dari jenis kata sampai akar dan wazan. Setiap pelajaran ada latihannya. Bisa dibaca dalam bahasa Indonesia, Melayu, dan Inggris."},
  {"kind": "cta", "heading": "Silakan dicoba",
   "body": "Gratis, tidak perlu daftar. Kalau ada yang salah, kabari saya ya."},
 ]},

{"id": "w1-2-kata-bismi", "week": 1, "day": "Rabu", "series": "Kata dari al-Fātiḥa",
 "plate": "paper",
 "caption":
"""Kata pertama al-Fātiḥa, bismi, sebenarnya terdiri dari dua kata.

Bi- artinya “dengan”, termasuk huruf. Ism artinya “nama”, termasuk isim. Ditulis menyambung, tapi ahli nahwu menghitungnya dua.

Istilah “isim” yang kita pakai juga berasal dari kata ism ini.

Pelajaran 1: """ + URL,
 "slides": [
  {"kind": "word", "ref": "1:1:1",
   "notes": ["Bi-, “dengan”: huruf, ditulis menyambung.",
             "Ism, “nama”: isim, dalam keadaan khafḍ karena ada bi- di depannya."]},
 ]},

{"id": "w1-3-tebak-ihdina", "week": 1, "day": "Jumat", "series": "Coba tebak",
 "poll": ["Isim", "Fiil", "Huruf", "Fiil + isim"],
 "caption":
"""Tebak dulu sebelum buka catatan 😄

Ihdinā (“tunjukilah kami”), al-Fātiḥa ayat 6. Termasuk isim, fiil, atau huruf?

Jawabannya saya tulis besok di balasan.""",
 "reply":
"""Jawabannya fiil + isim.

Ihdi (“tunjukilah”) itu fiil perintah. -nā (“kami”) itu kata ganti, dan kata ganti termasuk isim. Jadi satu tulisan isinya dua kata.

Yang sering bikin keliru: fiil perintah tidak bisa diberi qad, sa-, atau sawfa seperti fiil lainnya.

Pelajaran 1: """ + URL,
 "slides": [
  {"kind": "answer", "ref": "1:6:1", "answer": "Fiil + isim",
   "body": ["Ihdi, “tunjukilah”: fiil perintah.",
            "-nā, “kami”: kata ganti, jadi isim."]},
 ]},

{"id": "w1-4-akar-elm", "week": 1, "day": "Minggu", "series": "Satu akar, banyak kata",
 "plate": "paper",
 "caption":
"""Ilmu, alim, ulama, maklumat, dan alam berasal dari akar yang sama: ʿain, lām, mīm.

Bahasa Arab membentuk kata dari tiga huruf akar yang dimasukkan ke sebuah pola (wazan). Di al-Fātiḥa, akar ini ada di al-ʿālamīna, “seluruh alam”.

Lumayan banyak kosakata bahasa Indonesia yang berasal dari akar ini.

Pelajaran 19: """ + URL,
 "slides": [
  {"kind": "root", "root": "Elm", "kin": ["ilmu", "alim", "ulama", "maklumat", "alam"],
   "refs": ["1:2:4", "96:4:2", "96:5:5"]},
  {"kind": "dict", "root": "Elm", "work": "Maqayis",
   "tr": "ʿAin, lām, dan mīm adalah satu akar yang sahih. Maknanya: tanda pada sesuatu yang membedakannya dari yang lain."},
 ]},

# ------------------------------------------------------------------------------ week 2
{"id": "w2-1-pelajaran-1", "week": 2, "day": "Senin", "series": "Catatan pelajaran",
 "lesson": 1, "plate": "night",
 "caption":
"""Catatan pelajaran 1: kalam dan jenis-jenis kata.

Menurut al-Ājurrūmiyya, kata dalam bahasa Arab hanya ada tiga jenis: isim, fiil, dan huruf.

Yang perlu dibiasakan: satu kata yang ditulis bisa berisi dua atau tiga kata. Bismi itu dua kata, wa-iyyāka juga dua.

Latihannya pakai al-Fātiḥa: """ + URL,
 "slides": [
  {"kind": "cover", "plate": "night", "lesson": 1},
  {"kind": "text", "lesson": 1, "kicker": "Kenapa mulai dari sini",
   "body": "Hampir semua pembahasan nahwu dimulai dari menentukan apakah sebuah kata itu isim, fiil, atau huruf. Untuk latihannya cukup pakai al-Fātiḥa yang sudah kita hafal."},
  {"kind": "quote", "lesson": 1, "step": "Three kinds, and no fourth",
   "kicker": "Dari al-Ājurrūmiyya", "heading": "Jenis kata ada tiga",
   "note": "“Bagiannya ada tiga: isim, fiil, dan huruf yang datang untuk suatu makna.”"},
  {"kind": "ex", "lesson": 1, "kicker": "Contohnya", "heading": "Ketiganya ada di al-Fātiḥa",
   "items": [("1:6:2", None), ("1:5:4", None), ("1:7:8:2", None)]},
  {"kind": "recap", "lesson": 1, "lines": [
   "Kalam adalah ucapan yang maknanya sudah lengkap.",
   "Jenis kata ada tiga: isim, fiil, dan huruf.",
   "Isim dan fiil punya tanda masing-masing. Huruf tidak bisa menerima tanda isim maupun tanda fiil.",
   "Satu kata yang ditulis bisa berisi dua atau tiga kata."]},
  {"kind": "cta", "heading": "Coba latihannya", "body": "Tebak jenis setiap kata di al-Fātiḥa."},
 ]},

{"id": "w2-2-kata-rabbi", "week": 2, "day": "Rabu", "series": "Kata dari al-Fātiḥa",
 "plate": "paper",
 "caption":
"""Rabbi l-ʿālamīna, “Tuhan seluruh alam”.

Rabbi berakhiran -i, artinya dalam keadaan khafḍ, karena mengikuti kata sebelumnya, li-llāhi.

Rabbi juga tidak pakai al-, tapi tetap makrifat (tertentu) karena disandarkan ke al-ʿālamīna. Namanya iḍāfa, nanti ada pelajarannya sendiri.

""" + URL,
 "slides": [
  {"kind": "word", "ref": "1:2:3",
   "notes": ["Isim, dalam keadaan khafḍ: berakhiran kasra.",
             "Tidak pakai al- dan tanwīn karena disandarkan ke al-ʿālamīna."]},
 ]},

{"id": "w2-3-tebak-allahi", "week": 2, "day": "Jumat", "series": "Coba tebak",
 "poll": ["Artinya beda", "Beda qiraat", "Posisinya di kalimat", "Biar enak dibaca"],
 "caption":
"""Di al-Fātiḥa tertulis li-llāhi. Di al-Ikhlāṣ, Allāhu aḥad.

Katanya sama, tapi akhirannya beda: -i dan -u. Kenapa ya?

Jawabannya besok.""",
 "reply":
"""Jawabannya: karena posisinya di kalimat berbeda.

Kata Allāh sendiri tidak berubah. Setelah li- (“bagi”), akhirannya jadi -i (khafḍ). Di al-Ikhlāṣ akhirannya -u (rafʿ).

Perubahan akhiran seperti ini namanya iʿrāb. Harakat terakhir menunjukkan posisi kata dalam kalimat.

Pelajaran 2: """ + URL,
 "slides": [
  {"kind": "answer2", "refs": [("1:2:2", "Li-llāhi: setelah li-, Allāhi dalam keadaan khafḍ."),
                               ("112:1:3", "Di al-Ikhlāṣ: Allāhu, rafʿ.")],
   "answer": "Posisinya di kalimat"},
 ]},

{"id": "w2-4-akar-rhm", "week": 2, "day": "Minggu", "series": "Satu akar, banyak kata",
 "plate": "paper",
 "caption":
"""Rahmat, rahim, Rahman, silaturahmi. Semuanya dari akar rāʾ, ḥāʾ, mīm.

Dalam kamus Maqāyīs al-Lugha, Ibn Fāris menjelaskan makna akar ini: kelembutan, kasih, dan belas kasihan.

“Rahim” dalam arti kandungan juga dari akar yang sama.

Setiap membaca basmalah, kita menyebut dua kata dari akar ini: al-raḥmān dan al-raḥīm. """ + URL,
 "slides": [
  {"kind": "root", "root": "rHm", "kin": ["rahmat", "rahim", "Rahman", "silaturahmi"],
   "refs": ["1:1:3", "1:1:4"]},
  {"kind": "dict", "root": "rHm", "work": "Maqayis",
   "tr": "Rāʾ, ḥāʾ, dan mīm adalah satu akar yang maknanya kelembutan, kasih, dan belas kasihan."},
 ]},

# ------------------------------------------------------------------------------ week 3
{"id": "w3-1-pelajaran-2", "week": 3, "day": "Senin", "series": "Catatan pelajaran",
 "lesson": 2, "plate": "night",
 "caption":
"""Catatan pelajaran 2: iʿrāb, atau kenapa akhiran kata bisa berubah.

Harakat terakhir sebuah kata menunjukkan posisinya dalam kalimat. Keadaannya ada empat: rafʿ, naṣb, khafḍ, dan jazm. Isim tidak bisa jazm, fiil tidak bisa khafḍ.

Contoh-contohnya diambil dari al-Fātiḥa dan al-Ikhlāṣ. """ + URL,
 "slides": [
  {"kind": "cover", "plate": "night", "lesson": 2},
  {"kind": "text", "lesson": 2, "kicker": "Kenapa perlu dipelajari",
   "body": "Kata Allāh dibaca Allāhi di al-Fātiḥa dan Allāhu di al-Ikhlāṣ. Katanya tetap sama. Yang berbeda adalah kata sebelumnya dan posisinya dalam kalimat."},
  {"kind": "ex", "lesson": 2, "kicker": "Empat keadaan", "heading": "Lihat harakat akhirnya",
   "items": [("1:2:1", None), ("1:6:2", None), ("1:2:3", None), ("112:3:2", None)]},
  {"kind": "quote", "lesson": 2, "step": "What iʿrāb is",
   "kicker": "Dari al-Ājurrūmiyya", "heading": "Apa itu iʿrāb",
   "note": "“Iʿrāb adalah berubahnya akhir kata karena berbedanya unsur yang masuk mengaturnya, terlihat atau secara taqdir.”"},
  {"kind": "recap", "lesson": 2, "lines": [
   "Iʿrāb: akhir kata berubah karena ada yang mengaturnya.",
   "Keadaannya empat: rafʿ, naṣb, khafḍ, jazm.",
   "Isim tidak bisa jazm. Fiil tidak bisa khafḍ.",
   "Kata mabnī akhirannya tetap, di posisi mana pun."]},
  {"kind": "cta", "heading": "Coba latihannya", "body": "Tentukan keadaan setiap kata, dibantu petunjuk langkah demi langkah."},
 ]},

{"id": "w3-2-kata-sirat", "week": 3, "day": "Rabu", "series": "Kata dari al-Fātiḥa",
 "plate": "paper",
 "caption":
"""Ihdinā l-ṣirāṭa l-mustaqīma.

Al-ṣirāṭa berakhiran -a, keadaannya naṣb, karena ia objek dari ihdi (“tunjukilah”).

Al-mustaqīma juga berakhiran -a dan juga pakai al-, karena ia naʿt (sifat) yang mengikuti al-ṣirāṭa. Letaknya setelah kata yang disifati, sama seperti dalam bahasa Indonesia.

""" + URL,
 "slides": [
  {"kind": "word", "ref": "1:6:2",
   "notes": ["Isim dengan al-, dalam keadaan naṣb: berakhiran fatḥa.",
             "Al-mustaqīma setelahnya juga naṣb, karena naʿt mengikuti isimnya."]},
 ]},

{"id": "w3-3-tebak-tabbat", "week": 3, "day": "Jumat", "series": "Coba tebak",
 "poll": ["Fiil lampau", "Yad itu muannats", "Ada istrinya", "Variasi bacaan"],
 "caption":
"""Tabbat yadā abī lahab, “binasalah kedua tangan Abū Lahab”.

-t pada tabbat itu tanda muannats (perempuan), padahal Abū Lahab laki-laki. Kenapa ya?

Jawabannya besok.""",
 "reply":
"""Jawabannya: karena yad (“tangan”) itu muannats.

Pelaku tabbat adalah yadā, “kedua tangan”, bukan Abū Lahab. Yad termasuk muannats meskipun tidak ada tandanya, makanya fiilnya pakai -t.

Dengan memperhatikan gender, kita bisa tahu kata mana yang berhubungan dalam satu ayat.

Pelajaran 4: """ + URL,
 "slides": [
  {"kind": "answer2", "refs": [("111:1:1", None), ("111:1:2", None)],
   "lesson": 4, "answer": "Yad itu muannats"},
 ]},

{"id": "w3-4-akar-ebd", "week": 3, "day": "Minggu", "series": "Satu akar, banyak kata",
 "plate": "paper",
 "caption":
"""Ibadah, abdi, Abdullah. Akarnya sama: ʿain, bāʾ, dāl.

Ibn Fāris dalam Maqāyīs al-Lugha menyebut akar ini punya dua asal makna yang kelihatannya berlawanan. Yang pertama tentang kelembutan dan merendahkan diri, yang kedua tentang kekerasan dan kekasaran.

Di al-Fātiḥa ada iyyāka naʿbudu, “hanya kepada-Mu kami menyembah”. Di surah al-Kāfirūn, akar ini muncul di empat dari enam ayat.

""" + URL,
 "slides": [
  {"kind": "root", "root": "Ebd", "kin": ["ibadah", "abdi", "Abdullah"],
   "refs": ["1:5:2", "109:2:2", "109:3:3"]},
  {"kind": "dict", "root": "Ebd", "work": "Maqayis",
   "tr": "ʿAin, bāʾ, dan dāl adalah dua akar yang sahih dan kelihatannya berlawanan. Yang pertama bermakna lembut dan merendah, yang kedua keras dan kasar."},
 ]},

# ------------------------------------------------------------------------------ week 4
{"id": "w4-1-pelajaran-4", "week": 4, "day": "Senin", "series": "Catatan pelajaran",
 "lesson": 4, "plate": "night",
 "caption":
"""Catatan pelajaran 4: mudzakkar dan muannats.

Dalam bahasa Arab, setiap isim punya gender, termasuk benda. Nār (“api”) muannats walaupun tanpa tanda. Ḥabl (“tali”) mudzakkar.

Fiil dan sifat menyesuaikan gender isimnya. Jadi dari gender, kita bisa melihat kata mana saja yang saling berhubungan dalam satu ayat.

Contohnya dari surah al-Masad. """ + URL,
 "slides": [
  {"kind": "cover", "plate": "night", "lesson": 4},
  {"kind": "text", "lesson": 4, "kicker": "Kenapa perlu dipelajari",
   "body": "Kenapa tabbat yadā pakai -t, padahal tidak ada perempuan di kalimat itu? Karena yad (“tangan”) muannats, dan fiil mengikuti gender pelakunya."},
  {"kind": "ex", "lesson": 4, "kicker": "Contoh dari al-Masad", "heading": "Gendernya tidak selalu kelihatan",
   "items": [("111:3:2", None), ("111:5:3", None), ("111:4:1", None)]},
  {"kind": "ex", "lesson": 4, "kicker": "Sifat ikut isimnya", "heading": "Sifat menyesuaikan isimnya",
   "items": [("111:3:3", None), ("1:6:3", None)]},
  {"kind": "recap", "lesson": 4, "lines": [
   "Setiap isim itu mudzakkar atau muannats. Biasanya hanya muannats yang punya tanda.",
   "Ada muannats tanpa tanda, dan ada nama laki-laki yang pakai tanda muannats.",
   "Fiil biasanya pakai -t kalau pelakunya muannats.",
   "Naʿt mengikuti gender isimnya."]},
  {"kind": "cta", "heading": "Coba latihannya", "body": "Tentukan gender setiap isim di surah al-Masad."},
 ]},

{"id": "w4-2-kata-maghdubi", "week": 4, "day": "Rabu", "series": "Kata dari al-Fātiḥa",
 "plate": "paper",
 "caption":
"""Ghayri l-maghḍūbi ʿalayhim, “bukan (jalan) mereka yang dimurkai”.

Al-maghḍūbi memakai wazan mafʿūl, pola untuk makna “yang di-…”. Akarnya gh-ḍ-b (marah), lalu polanya menambahkan ma- di depan dan -ū- di tengah.

Kalau sudah kenal pola ini, kata lain jadi mudah ditebak: maktūb (“yang ditulis”), maʿlūm (“yang diketahui”). Kata “maklum” dalam bahasa Indonesia berasal dari maʿlūm.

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

Kenapa rabbi di sini tidak pakai al- dan tidak pakai tanwīn?

Jawabannya besok.""",
 "reply":
"""Jawabannya: karena iḍāfa.

Rabbi disandarkan ke al-ʿālamīna, “Tuhan (dari) seluruh alam”. Dalam iḍāfa, isim pertama tidak pakai al- dan tanwīn, dan isim kedua dalam keadaan khafḍ.

Di al-Fātiḥa ada beberapa iḍāfa: bismi llāhi, rabbi l-ʿālamīna, māliki yawmi l-dīni.

Pelajaran 12: """ + URL,
 "slides": [
  {"kind": "answer2", "refs": [("1:2:3", None), ("1:2:4", None, 5)], "lesson": 12,
   "answer": "Karena iḍāfa"},
 ]},

{"id": "w4-4-akar-rbb", "week": 4, "day": "Minggu", "series": "Satu akar, banyak kata",
 "plate": "paper",
 "caption":
"""Rabb, rabbani, Rabbul ʿālamīn. Akarnya rāʾ, bāʾ, bāʾ.

Kata rabb muncul lebih dari 900 kali di Al-Qur'an.

Dalam al-Mufradāt, al-Rāghib al-Iṣfahānī menulis bahwa makna asal rabb adalah tarbiyah: menumbuhkan sesuatu sedikit demi sedikit sampai sempurna.

Ini post terakhir untuk bulan ini. Terima kasih sudah ikut belajar. Pelajaran berikutnya sedang saya siapkan. """ + URL,
 "slides": [
  {"kind": "root", "root": "rbb", "kin": ["Rabb", "rabbani"],
   "refs": ["1:2:3", "114:1:3"]},
  {"kind": "dict", "root": "rbb", "work": "Mufradat",
   "tr": "Makna asal al-rabb adalah tarbiyah: menumbuhkan sesuatu sedikit demi sedikit sampai sempurna. Orang berkata rabbahu, rabbāhu, dan rabbabahu."},
 ]},
]
