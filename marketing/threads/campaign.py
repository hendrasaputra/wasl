# SPDX-License-Identifier: GPL-3.0-or-later
# Wasl - a verifiable nasab. Copyright (C) 2026 Hendra Saputra.
"""A two-week Threads series for learn.html, in Indonesian, in the author's own voice:
why the site was built (three reasons) and how it is built (texts, checks, translation).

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

# Counts and the next topic are read from the site's own data at render time, never typed:
# a lesson count typed into the copy went stale two days after it was written. Re-render
# before posting.
import os, sys                                                          # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
import lessons, roots, learn_i18n                                      # noqa: E402
LESSONS_DONE = len(lessons.LESSONS)
ROOTS_DONE = len(roots.ROOTS)
NEXT_TOPIC = next(learn_i18n.TR["id"][t.en] for t in lessons.CURRICULUM if not t.lessons)
NEXT_TOPIC = NEXT_TOPIC[0].lower() + NEXT_TOPIC[1:]

POSTS = [
# ------------------------------------------------------------------------------ week 1: why
{"id": "w1-1-kenapa", "week": 1, "day": "Senin", "series": "Kenapa saya bikin ini", "plate": "pen",
 "caption":
"""Saya bikin website kecil untuk belajar bahasa Arab. Alasannya ada tiga:

1. Saya mau belajar sesuai kecepatan saya sendiri.
2. Saya paling cepat paham kalau kaidahnya langsung kelihatan di ayat yang sudah saya kenal.
3. Tujuan utamanya: lebih paham Al-Qur'an, dan bisa membaca kitab-kitab ulama dalam bahasa aslinya.

Saya sendiri masih belajar. Dua minggu ini saya cerita kenapa dan bagaimana website ini dibuat.
""" + URL,
 "slides": [
  {"kind": "cover", "plate": "pen", "ar": "96:1", "kicker": "Catatan belajar",
   "title": "Kenapa saya bikin website belajar bahasa Arab",
   "sub": "Tiga alasan, dari orang yang juga masih belajar"},
  {"kind": "text", "kicker": "Alasan 1", "heading": "Belajar sesuai kecepatan sendiri",
   "body": "Tidak ada jadwal kelas dan tidak perlu daftar. Satu pelajaran membahas satu topik, dan bisa dibuka lagi kapan saja."},
  {"kind": "text", "kicker": "Alasan 2", "heading": "Langsung kelihatan di ayat yang sudah dikenal",
   "body": "Saya lebih cepat paham kalau kaidah yang baru dipelajari langsung bisa saya lihat di bacaan sehari-hari. Karena itu contohnya diambil dari al-Fātiḥa dan surah-surah pendek."},
  {"kind": "ex", "kicker": "Contohnya", "heading": "Tiga jenis kata, di al-Fātiḥa",
   "items": [("1:2:1", "Al-ḥamdu, “pujian”: isim, karena menerima al-."),
             ("1:5:2", "Naʿbudu, “kami menyembah”: fiil."),
             ("1:2:2:1", "Li-, “bagi”: huruf.")]},
  {"kind": "text", "kicker": "Alasan 3", "heading": "Memahami Al-Qur'an dan membaca kitab ulama",
   "body": "Kaidahnya saya pelajari dari kitab nahwu yang ditulis ulama, dalam bahasa Arab aslinya. Jadi sambil belajar nahwu, saya juga belajar membaca kitab."},
  {"kind": "cta", "heading": "Silakan ikut belajar",
   "body": "Gratis, tanpa daftar. Kalau ada yang keliru, tolong dikoreksi ya."},
 ]},

{"id": "w1-2-pelan", "week": 1, "day": "Rabu", "series": "Alasan 1: sesuai kecepatan sendiri",
 "caption":
"""Alasan pertama: saya mau belajar sesuai kecepatan sendiri. Tanpa jadwal kelas, tanpa harus mengejar materi.

Jadi setiap pelajaran saya buat pendek dan berdiri sendiri: kenapa topiknya penting, penjelasan langkah demi langkah, kutipan kitabnya, contoh dari ayat, ringkasan, lalu latihan.

Sekarang sudah ada {LESSONS_DONE} pelajaran. Saya tambah satu per satu, sambil saya sendiri mempelajarinya.
""".format(LESSONS_DONE=LESSONS_DONE) + URL,
 "slides": [
  {"kind": "text", "kicker": "Satu pelajaran, satu topik", "heading": "Isi setiap pelajaran",
   "body": "Kenapa topik ini penting. Penjelasan langkah demi langkah. Kutipan dari kitabnya. Contoh dari ayat. Ringkasan. Latihan."},
  {"kind": "text", "kicker": "Urutannya", "heading": f"{LESSONS_DONE} pelajaran, satu per satu",
   "body": "Mulai dari jenis kata dan iʿrāb, lalu gender, jumlah, iḍāfa, kata ganti, akar dan wazan, fiil lampau, dan seterusnya. Pelajaran baru saya tambahkan setelah saya sendiri selesai mempelajarinya."},
 ]},

{"id": "w1-3-ayat", "week": 1, "day": "Jumat", "series": "Alasan 2: langsung kelihatan di ayat",
 "caption":
"""Alasan kedua: saya paling cepat paham kalau kaidah yang baru dipelajari langsung kelihatan di bacaan sehari-hari.

Al-Fātiḥa dibaca di setiap rakaat salat. Jadi contoh pertama hampir selalu dari al-Fātiḥa, lalu dari surah-surah pendek seperti al-Ikhlāṣ dan al-Masad.

Misalnya bismi. Ternyata itu dua kata: bi- (huruf) dan ism (isim). Pelajaran 2 lalu menjelaskan kenapa akhirannya -i.
""" + URL,
 "slides": [
  {"kind": "word", "ref": "1:1:1",
   "notes": ["Bi-, “dengan”: huruf, ditulis menyambung.",
             "Ism, “nama”: isim, dalam keadaan khafḍ karena ada bi- di depannya."]},
  {"kind": "ex", "lesson": 2, "kicker": "Dari bacaan salat", "heading": "Lihat harakat akhirnya",
   "items": [("1:2:1", None), ("1:6:2", None), ("1:2:3", None), ("112:3:2", None)]},
 ]},

{"id": "w1-4-kitab", "week": 1, "day": "Minggu", "series": "Alasan 3: Al-Qur'an dan kitab ulama",
 "caption":
"""Alasan ketiga, dan yang paling utama: saya ingin lebih paham Al-Qur'an, dan bisa membaca kitab-kitab ulama langsung dalam bahasa Arab.

Karena itu kaidahnya saya ambil dari kitab nahwu klasik: al-Ājurrūmiyya karya Ibn Ājurrūm dan Qaṭr al-Nadā karya Ibn Hishām. Teks Arabnya ditampilkan apa adanya, dengan jilid dan halamannya.

Makna kata saya cari di kamus para ulama, misalnya al-Mufradāt karya al-Rāghib al-Iṣfahānī, kamus kata-kata Al-Qur'an.
""" + URL,
 "slides": [
  {"kind": "quote", "lesson": 1, "step": "Three kinds, and no fourth",
   "kicker": "Belajar dari kitabnya", "heading": "Kalimat pertama yang saya pelajari",
   "note": "“Bagiannya ada tiga: isim, fiil, dan huruf yang datang untuk suatu makna.”"},
  {"kind": "dict", "root": "rbb", "work": "Mufradat",
   "tr": "Makna asal al-rabb adalah tarbiyah: menumbuhkan sesuatu sedikit demi sedikit sampai sempurna."},
 ]},

# ------------------------------------------------------------------------------ week 2: how
{"id": "w2-1-teks-kitab", "week": 2, "day": "Senin", "series": "Cara membuatnya: teks kitab",
 "plate": "night",
 "caption":
"""Sekarang cerita cara membuatnya.

Saya tidak mau mengetik ulang teks Arab dari ingatan, karena satu harakat yang salah bisa mengubah makna. Jadi teks kitabnya diambil dari OpenITI, perpustakaan digital terbuka untuk kitab-kitab klasik.

Setiap kutipan mencantumkan kitab, jilid, dan halamannya. Script mengecek ulang setiap kutipan ke halaman itu. Kalau tidak cocok, pengecekannya gagal dan harus saya perbaiki dulu.
""" + URL,
 "slides": [
  {"kind": "cover", "plate": "night", "ar": "96:4", "kicker": "Cara membuatnya",
   "title": "Dari kitab ke layar HP", "sub": "Bagaimana website ini dibangun"},
  {"kind": "text", "kicker": "Teks kitabnya", "heading": "Dari perpustakaan digital terbuka",
   "body": "Teks Arab kitab-kitabnya diambil dari OpenITI. Setiap kitab dikunci pada satu versi dan edisi, supaya nomor halamannya bisa dicek siapa saja."},
  {"kind": "quote", "lesson": 2, "step": "What iʿrāb is",
   "kicker": "Kutipannya", "heading": "Disalin, bukan diketik",
   "note": "Kalimat ini diambil dari teks kitabnya, lalu dicek ulang oleh script setiap kali website dibangun."},
  {"kind": "text", "kicker": "Dicek otomatis", "heading": "Script membaca ulang halamannya",
   "body": "Script membuka halaman yang dikutip di teks kitabnya dan mencari kalimatnya. Kalau tidak ketemu, pengecekannya gagal dan harus saya perbaiki dulu."},
 ]},

{"id": "w2-2-korpus", "week": 2, "day": "Rabu", "series": "Cara membuatnya: contoh ayat",
 "caption":
"""Contoh dari Al-Qur'an juga tidak saya tulis dari ingatan.

Setiap contoh ditulis sebagai rujukan surah:ayat:kata, dan teks Arabnya diambil dari Quranic Arabic Corpus. Korpus ini mencatat jenis, akar, dan keadaan setiap kata di Al-Qur'an.

Kalau saya bilang sebuah kata itu isim dalam keadaan rafʿ, script mengecek apakah korpus juga bilang begitu. Kalau beda, contohnya tidak bisa masuk.
""" + URL,
 "slides": [
  {"kind": "ex", "lesson": 1, "kicker": "Setiap contoh", "heading": "Ditulis sebagai surah:ayat:kata",
   "items": [("1:6:2", None), ("1:5:4", None), ("1:7:8:2", None)]},
  {"kind": "text", "kicker": "Dicocokkan", "heading": "Dengan Quranic Arabic Corpus",
   "body": "Korpus ini menganalisis setiap kata Al-Qur'an. Klaim di setiap contoh (isim atau fiil, rafʿ atau khafḍ) dicek ke analisis itu. Kalau kitab nahwu berpendapat lain, saya ikut kitabnya dan mencatat halamannya."},
 ]},

{"id": "w2-3-kamus", "week": 2, "day": "Jumat", "series": "Cara membuatnya: kamus akar",
 "caption":
"""Bagian lain website ini adalah kamus akar kata.

Kata Arab dibangun dari akar, biasanya tiga huruf. Ilmu, alim, dan ulama semuanya dari ʿain, lām, mīm.

Sekarang ada {ROOTS_DONE} akar. Setiap akar mengutip kamus klasik: Maqāyīs al-Lugha karya Ibn Fāris, al-Mufradāt karya al-Rāghib, dan Lisān al-ʿArab karya Ibn Manẓūr. Kutipannya dipotong langsung dari teks kamusnya, tidak diketik.
""".format(ROOTS_DONE=ROOTS_DONE) + URL,
 "slides": [
  {"kind": "root", "root": "Elm", "kin": ["ilmu", "alim", "ulama", "maklumat"],
   "refs": ["1:2:4", "96:4:2", "96:5:5"]},
  {"kind": "dict", "root": "Elm", "work": "Maqayis",
   "tr": "ʿAin, lām, dan mīm adalah satu akar yang sahih. Maknanya: tanda pada sesuatu yang membedakannya dari yang lain."},
 ]},

{"id": "w2-4-terjemahan", "week": 2, "day": "Minggu", "series": "Terjemahan, dan siapa saya",
 "caption":
"""Terakhir, soal terjemahan dan siapa saya.

Website ini bisa dibaca dalam bahasa Indonesia, Melayu, dan Inggris. Draf terjemahannya dibantu AI, lalu dicek script untuk istilah-istilah nahwu, lalu saya baca dan perbaiki sendiri.

Saya bukan ustaz. Saya membuat ini karena saya sendiri sedang belajar. Kalau ada yang keliru, tolong dikoreksi.

Pelajaran berikutnya yang sedang saya siapkan: {NEXT_TOPIC}.
""".format(NEXT_TOPIC=NEXT_TOPIC) + URL,
 "slides": [
  {"kind": "text", "kicker": "Tiga bahasa", "heading": "Indonesia, Melayu, dan Inggris",
   "body": "Draf terjemahannya dibantu AI. Script mengecek istilah nahwunya, lalu saya baca ulang satu per satu. Kutipan kitabnya tetap ditampilkan dalam bahasa Arab aslinya."},
  {"kind": "text", "kicker": "Masih belajar", "heading": "Koreksi sangat membantu",
   "body": "Saya bukan ustaz, saya juga sedang belajar. Kalau ada penjelasan yang keliru, tolong kabari. Pelajaran berikutnya: " + NEXT_TOPIC + "."},
  {"kind": "cta", "heading": "Silakan dicoba",
   "body": "Gratis, tanpa daftar, enak dibuka di HP."},
 ]},
]
