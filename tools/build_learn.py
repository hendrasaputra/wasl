#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
# Wasl - a verifiable nasab. Copyright (C) 2026 Hendra Saputra.
"""Build learn.html, the Arabic learning section, and prove everything it states.

Four parts, one page routed on the hash:
  lessons  tools/lessons.py, each step resting on a phrase of the matn
  terms    the vocabulary of nahw and sarf classes, tools/lessons.py TERMS
  roots    tools/roots.py: three dictionaries per root, plus every Qurʾān occurrence
  sources  the pinned texts, the Qurʾān reader, and the corpus's own licence notice

`check()` is the proof and is also run by validate.py, so a lesson cannot reach the site
unless every matn phrase is on the page it names, every dictionary quotation is inside its
pinned entry, every example's claim matches the Quranic Arabic Corpus's analysis, and every
Qurʾān word converts back to the corpus's own encoding character for character.

What it cannot prove, and the page says so: that our English renders the Arabic fairly, and
that the vowels we put on the TERMS are right. Those are human judgements (CLAUDE.md rule 6).

learn.html is generated and committed, like index.html. It carries only the āyāt the lessons
use, so it stays small; when the library grows past what fits inline, this builder is the one
place that changes to write per-root and per-sūra files instead.

  python3 tools/build_learn.py           check, then write learn.html
  python3 tools/build_learn.py --check   check only (exit 1 on any failure)

Lessons may draw on any sūra: the page carries every sūra a lesson uses (suras_used), and an
example is sura:aya:word[:segment]. Adding a lesson is a content change in tools/lessons.py.
"""
import collections, html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path[:0] = [HERE, ROOT]
import nasab, quran, roots, lessons, entries, learn_i18n
from build import PALETTE, THEME, script_json, rosette

MIN_ANCHOR = 25            # normalised characters: shorter phrases recur and prove nothing

# ------------------------------------------------------------------------- interface strings
# The page's own words, in the site's three languages. Lesson TEXT is English for now; these
# are the buttons and labels around it, which switch with the picker like the rest of Wasl.
UI = {
 "section":    {"en": "Learn Arabic", "id": "Belajar bahasa Arab", "ms": "Belajar bahasa Arab"},
 "nav_lessons": {"en": "Lessons", "id": "Pelajaran", "ms": "Pelajaran"},
 "nav_terms":  {"en": "Terms", "id": "Istilah", "ms": "Istilah"},
 "nav_roots":  {"en": "Roots", "id": "Akar kata", "ms": "Akar kata"},
 "nav_sources": {"en": "Sources", "id": "Sumber", "ms": "Sumber"},
 "home_h":     {"en": "Read the Qurʾān and the books of fiqh in their own Arabic",
                "id": "Membaca Al-Qur'an dan kitab-kitab fikih dalam bahasa Arabnya sendiri",
                "ms": "Membaca al-Quran dan kitab-kitab fiqh dalam bahasa Arabnya sendiri"},
 "home_p":     {"en": "Fifty topics, from the word to the weak verbs, nahw and ṣarf together. Every "
                      "rule is quoted from al-Ājurrūmiyya, Qaṭr al-Nadā or al-Miftāḥ, and every "
                      "example is a real verse.",
                "id": "Lima puluh topik, dari kata hingga fiil yang mu'tal, nahwu dan sharaf "
                      "bersama. Setiap kaidah dikutip dari al-Ājurrūmiyya, Qaṭr al-Nadā atau "
                      "al-Miftāḥ, dan setiap contoh adalah ayat yang sebenarnya.",
                "ms": "Lima puluh topik, daripada perkataan hingga fiil yang muktal, nahu dan saraf "
                      "bersama. Setiap kaedah dipetik daripada al-Ājurrūmiyya, Qaṭr al-Nadā atau "
                      "al-Miftāḥ, dan setiap contoh ialah ayat yang sebenar."},
 "start":      {"en": "Start lesson 1", "id": "Mulai pelajaran 1", "ms": "Mula pelajaran 1"},
 "continue":   {"en": "Continue with lesson {n}", "id": "Lanjutkan pelajaran {n}",
                "ms": "Teruskan pelajaran {n}"},
 "review":     {"en": "Review lesson {n}", "id": "Ulangi pelajaran {n}",
                "ms": "Ulang kaji pelajaran {n}"},
 "path":       {"en": "The path", "id": "Urutan belajar", "ms": "Urutan belajar"},
 "all_terms":  {"en": "All terms", "id": "Semua istilah", "ms": "Semua istilah"},
 "topic_of":   {"en": "Topic {n} of {m}", "id": "Topik {n} dari {m}", "ms": "Topik {n} daripada {m}"},
 "topic_book": {"en": "The book's words", "id": "Kata-kata kitab", "ms": "Kata-kata kitab"},
 "topic_ex":   {"en": "In the Qurʾān", "id": "Dalam Al-Qurʾān", "ms": "Dalam al-Qurʾān"},
 "topic_wip":  {"en": "The lesson on this topic is being written. Its source and its examples are "
                      "ready, each checked: tap a word to look inside it.",
                "id": "Pelajaran untuk topik ini sedang ditulis. Sumber dan contohnya sudah siap, "
                      "masing-masing telah diperiksa: ketuk sebuah kata untuk melihat isinya.",
                "ms": "Pelajaran bagi topik ini sedang ditulis. Sumber dan contohnya sudah sedia, "
                      "setiap satu telah disemak: ketik sesuatu perkataan untuk melihat isinya."},
 "order_from": {"en": "The order of topics follows", "id": "Urutan topik mengikuti",
                "ms": "Urutan topik mengikut"},
 "lesson_of":  {"en": "Lesson {n} of {m}", "id": "Pelajaran {n} dari {m}",
                "ms": "Pelajaran {n} daripada {m}"},
 "coming":     {"en": "Being written", "id": "Sedang ditulis", "ms": "Sedang ditulis"},
 "done":       {"en": "Done", "id": "Selesai", "ms": "Selesai"},
 "from_book":  {"en": "From", "id": "Dari", "ms": "Daripada"},
 "goal":       {"en": "By the end you can", "id": "Di akhir pelajaran Anda dapat",
                "ms": "Di akhir pelajaran anda boleh"},
 "recap_h":    {"en": "In short", "id": "Ringkasnya", "ms": "Ringkasnya"},
 "read_min":   {"en": "About {n} minutes to read", "id": "Sekitar {n} menit membaca",
                "ms": "Kira-kira {n} minit membaca"},
 "try_first":  {"en": "Try the practice first", "id": "Coba latihannya dulu",
                "ms": "Cuba latihannya dahulu"},
 "editorial":  {"en": "Our note, not the book's", "id": "Catatan kami, bukan dari kitab",
                "ms": "Catatan kami, bukan daripada kitab"},
 "practice":   {"en": "Practice", "id": "Latihan", "ms": "Latihan"},
 "ism":        {"en": "Noun", "id": "Isim", "ms": "Isim"},
 "fil":        {"en": "Verb", "id": "Fiil", "ms": "Fiil"},
 "harf":       {"en": "Particle", "id": "Huruf", "ms": "Huruf"},
 "raf":        {"en": "Rafʿ", "id": "Rafʿ", "ms": "Rafʿ"},
 "nasb":       {"en": "Naṣb", "id": "Naṣb", "ms": "Naṣb"},
 "khafd":      {"en": "Khafḍ", "id": "Khafḍ", "ms": "Khafḍ"},
 "jazm":       {"en": "Jazm", "id": "Jazm", "ms": "Jazm"},
 "masc_c":     {"en": "Masculine", "id": "Mudzakkar", "ms": "Muzakkar"},
 "fem_c":      {"en": "Feminine", "id": "Muannats", "ms": "Muannas"},
 "wrong_g":    {"en": "Not this time. It is {k}.", "id": "Belum tepat. Ini {k}.",
                "ms": "Belum tepat. Ini {k}."},
 "wrong_state": {"en": "Not this time. It is in {k}.", "id": "Belum tepat. Ia dalam keadaan {k}.",
                 "ms": "Belum tepat. Ia dalam keadaan {k}."},
 "sing_c":     {"en": "Singular", "id": "Mufrad", "ms": "Mufrad"},
 "dual_c":     {"en": "Dual", "id": "Mutsanna", "ms": "Muthanna"},
 "plur_c":     {"en": "Plural", "id": "Jamak", "ms": "Jamak"},
 "def_c":      {"en": "Definite", "id": "Makrifat", "ms": "Makrifah"},
 "indef_c":    {"en": "Indefinite", "id": "Nakirah", "ms": "Nakirah"},
 "idafa_c":    {"en": "Iḍāfa", "id": "Iḍāfa", "ms": "Iḍāfa"},
 "naat_c":     {"en": "Naʿt", "id": "Naʿt", "ms": "Naʿt"},
 "atf_c":      {"en": "ʿAṭf", "id": "ʿAṭf", "ms": "ʿAṭf"},
 "wrong_p":    {"en": "Not this time. The answer: {k}.", "id": "Belum tepat. Jawabannya: {k}.",
                "ms": "Belum tepat. Jawapannya: {k}."},
 "damm_c":     {"en": "Built on ḍamma", "id": "Mabnī atas ḍamma", "ms": "Mabnī atas ḍamma"},
 "nasb_c":     {"en": "Naṣb", "id": "Naṣb", "ms": "Naṣb"},
 "harf_c":     {"en": "A particle", "id": "Huruf", "ms": "Huruf"},
 "tabi_c":     {"en": "Following", "id": "Tābiʿ", "ms": "Tābiʿ"},
 "near_c":     {"en": "Near", "id": "Dekat", "ms": "Dekat"},
 "far_c":      {"en": "Far", "id": "Jauh", "ms": "Jauh"},
 "spec_c":     {"en": "Its own form", "id": "Bentuk khusus", "ms": "Bentuk khusus"},
 "shared_c":   {"en": "Shared", "id": "Musytarak", "ms": "Musytarak"},
 "faala_c":    {"en": "faʿala", "id": "faʿala", "ms": "faʿala"},
 "faila_c":    {"en": "faʿila", "id": "faʿila", "ms": "faʿila"},
 "faula_c":    {"en": "faʿula", "id": "faʿula", "ms": "faʿula"},
 "md_fath_c":  {"en": "Fatḥa", "id": "Fatḥa", "ms": "Fatḥa"},
 "md_damm_c":  {"en": "Ḍamma", "id": "Ḍamma", "ms": "Ḍamma"},
 "md_sukun_c": {"en": "Sukūn", "id": "Sukūn", "ms": "Sukūn"},
 "rf_fail_c":  {"en": "Doer", "id": "Pelaku", "ms": "Pelaku"},
 "rf_mubt_c":  {"en": "Mubtadaʾ", "id": "Mubtadaʾ", "ms": "Mubtadaʾ"},
 "p1_c":       {"en": "Speaker", "id": "Mutakallim", "ms": "Mutakallim"},
 "p2_c":       {"en": "Spoken to", "id": "Mukhāṭab", "ms": "Mukhāṭab"},
 "p3_c":       {"en": "Absent", "id": "Ghāʾib", "ms": "Ghāʾib"},
 "right":      {"en": "Right", "id": "Benar", "ms": "Betul"},
 "wrong":      {"en": "Not this time. It is a {k}.", "id": "Belum tepat. Ini {k}.",
                "ms": "Belum tepat. Ini {k}."},
 "next":       {"en": "Next word", "id": "Kata berikutnya", "ms": "Perkataan seterusnya"},
 "progress":   {"en": "{n} of {m}", "id": "{n} dari {m}", "ms": "{n} daripada {m}"},
 "score":      {"en": "You sorted {n} of {m} correctly.",
                "id": "Anda benar {n} dari {m}.", "ms": "Anda betul {n} daripada {m}."},
 "again":      {"en": "Practise again", "id": "Latihan lagi", "ms": "Berlatih lagi"},
 "begin":      {"en": "Begin practice", "id": "Mulai latihan", "ms": "Mula latihan"},
 "up_next":    {"en": "Up next", "id": "Berikutnya", "ms": "Seterusnya"},
 "all_lessons": {"en": "All lessons", "id": "Semua pelajaran", "ms": "Semua pelajaran"},
 "tap_hint":   {"en": "Tap any Arabic word to open it.",
                "id": "Ketuk kata Arab mana pun untuk membukanya.",
                "ms": "Ketik mana-mana perkataan Arab untuk membukanya."},
 "lens_parts": {"en": "Its parts", "id": "Bagian-bagiannya", "ms": "Bahagian-bahagiannya"},
 "lens_root":  {"en": "Root", "id": "Akar", "ms": "Akar"},
 "lens_close": {"en": "Close", "id": "Tutup", "ms": "Tutup"},
 "lens_where": {"en": "{s} {a}, word {w}", "id": "{s} {a}, kata ke-{w}",
                "ms": "{s} {a}, perkataan ke-{w}"},
 "lens_key":   {"en": "Root letters are dark, added letters are light, and the case ending is "
                      "gold.",
                "id": "Huruf akar gelap, huruf tambahan terang, dan akhiran iʿrab berwarna emas.",
                "ms": "Huruf akar gelap, huruf tambahan cerah, dan akhiran iʿrab berwarna emas."},
 "terms_h":    {"en": "Terms of the grammar class", "id": "Istilah kelas nahwu dan sharaf",
                "ms": "Istilah kelas nahu dan saraf"},
 "terms_p":    {"en": "The words a teacher of nahw and ṣarf uses, in Arabic and English. Where "
                      "the book defines or names a term, its own words are quoted.",
                "id": "Kata-kata yang dipakai guru nahwu dan sharaf, dalam bahasa Arab dan "
                      "Inggris. Bila kitab mendefinisikan atau menyebut istilahnya, kata-katanya "
                      "dikutip.",
                "ms": "Perkataan yang digunakan guru nahu dan saraf, dalam bahasa Arab dan "
                      "Inggeris. Apabila kitab mentakrif atau menyebut sesuatu istilah, "
                      "kata-katanya dipetik."},
 "terms_vowels": {"en": "The vowels on each term are ours, as a reading aid. The books are "
                        "quoted as printed, without vowels.",
                  "id": "Harakat pada setiap istilah dari kami, sebagai alat bantu baca. "
                        "Kitab dikutip seperti tercetak, tanpa harakat.",
                  "ms": "Baris pada setiap istilah daripada kami, sebagai bantuan membaca. "
                        "Kitab dipetik seperti dicetak, tanpa baris."},
 "in_book":    {"en": "In the book", "id": "Dalam kitab", "ms": "Dalam kitab"},
 "first_met":  {"en": "First met in lesson {n}", "id": "Pertama di pelajaran {n}",
                "ms": "Pertama dalam pelajaran {n}"},
 "roots_h":    {"en": "Roots", "id": "Akar kata", "ms": "Akar kata"},
 "roots_p":    {"en": "Most Arabic words grow from three letters. Each root here has its core "
                      "sense from Ibn Fāris, its Qurʾānic sense from al-Rāghib, and its page in "
                      "Lisān al-ʿArab.",
                "id": "Kebanyakan kata Arab tumbuh dari tiga huruf. Setiap akar di sini memuat "
                      "makna dasar dari Ibn Fāris, makna Qur'ani dari al-Rāghib, dan halamannya "
                      "di Lisān al-ʿArab.",
                "ms": "Kebanyakan perkataan Arab tumbuh daripada tiga huruf. Setiap akar di sini "
                      "memuatkan makna asas daripada Ibn Fāris, makna Qurani daripada al-Rāghib, "
                      "dan halamannya dalam Lisān al-ʿArab."},
 "roots_scope": {"en": "Starting with the {n} roots of al-Fātiḥa.",
                 "id": "Dimulai dengan {n} akar dalam al-Fātiḥah.",
                 "ms": "Bermula dengan {n} akar dalam al-Fatihah."},
 "times":      {"en": "{n} times in the Qurʾān", "id": "{n} kali dalam Al-Qur'an",
                "ms": "{n} kali dalam al-Quran"},
 "core":       {"en": "Core sense", "id": "Makna dasar", "ms": "Makna asas"},
 "quranic":    {"en": "In the Qurʾān", "id": "Dalam Al-Qur'an", "ms": "Dalam al-Quran"},
 "full_entry": {"en": "The full entry", "id": "Entri lengkap", "ms": "Entri lengkap"},
 "lisan_at":   {"en": "Lisān al-ʿArab, vol. {v}, p. {p}", "id": "Lisān al-ʿArab, jil. {v}, hlm. {p}",
                "ms": "Lisān al-ʿArab, jil. {v}, hlm. {p}"},
 "absent":     {"en": "This root has no entry in the pinned text of this book.",
                "id": "Akar ini tidak memiliki entri dalam teks kitab ini yang dipakai.",
                "ms": "Akar ini tiada entri dalam teks kitab ini yang digunakan."},
 "our_gloss":  {"en": "Our English, resting on {w}", "id": "Terjemahan kami, bersandar pada {w}",
                "ms": "Terjemahan kami, bersandar pada {w}"},
 "forms":      {"en": "Words from this root", "id": "Kata dari akar ini",
                "ms": "Perkataan daripada akar ini"},
 "in_lessons": {"en": "In the verses you study", "id": "Dalam ayat yang Anda pelajari",
                "ms": "Dalam ayat yang anda pelajari"},
 "sources_h":  {"en": "The books and the Qurʾān", "id": "Kitab-kitab dan Al-Qur'an",
                "ms": "Kitab-kitab dan al-Quran"},
 "sources_p":  {"en": "Every quotation in this section is re-read from these texts before the "
                      "page is published.",
                "id": "Setiap kutipan di bagian ini dibaca ulang dari teks-teks ini sebelum "
                      "halaman diterbitkan.",
                "ms": "Setiap petikan dalam bahagian ini dibaca semula daripada teks-teks ini "
                      "sebelum halaman diterbitkan."},
 "read_h":     {"en": "Read the sūras word by word", "id": "Baca surah kata demi kata",
                "ms": "Baca surah perkataan demi perkataan"},
 "read_p":     {"en": "The Uthmani text with every vowel, from the Quranic Arabic Corpus.",
                "id": "Teks Utsmani lengkap dengan harakat, dari Quranic Arabic Corpus.",
                "ms": "Teks Uthmani lengkap berbaris, daripada Quranic Arabic Corpus."},
 "the_matn":   {"en": "The passage this lesson teaches", "id": "Bagian yang diajarkan pelajaran ini",
                "ms": "Petikan yang diajar oleh pelajaran ini"},
 "notice":     {"en": "Licence notice, reproduced as the corpus requires",
                "id": "Pemberitahuan lisensi, dimuat sesuai syarat korpus",
                "ms": "Notis lesen, dimuatkan seperti yang dikehendaki korpus"},
 "vol":        {"en": "vol.", "id": "jil.", "ms": "jil."},
 "p":          {"en": "p.", "id": "hlm.", "ms": "hlm."},
 "home":       {"en": "Wasl home", "id": "Beranda Wasl", "ms": "Laman utama Wasl"},
 "lang_note":  {"en": "Lessons are in English for now.",
                "id": "Pelajaran ini diterjemahkan dari bahasa Inggris, yang menjadi teks aslinya.",
                "ms": "Pelajaran ini diterjemah daripada bahasa Inggeris, yang menjadi teks asalnya."},
}

# The name each sūra is shown by. The corpus carries numbers only; a lesson that draws on a
# new sūra must name it here, and check() fails until it does.
SURA_NAMES = {13: "al-Raʿd", 54: "al-Qamar", 1: "al-Fātiḥa", 2: "al-Baqara", 25: "al-Furqān", 26: "al-Shuʿarāʾ", 37: "al-Ṣāffāt", 61: "al-Ṣaff", 92: "al-Layl", 75: "al-Qiyāma", 81: "al-Takwīr", 7: "al-Aʿrāf", 10: "Yūnus", 17: "al-Isrāʾ",
              23: "al-Muʾminūn", 49: "al-Ḥujurāt", 88: "al-Ghāshiya", 3: "Āl ʿImrān",
              12: "Yūsuf", 80: "ʿAbasa", 85: "al-Burūj", 91: "al-Shams", 97: "al-Qadr",
              99: "al-Zalzala", 102: "al-Takāthur", 104: "al-Humaza", 110: "al-Naṣr", 114: "al-Nās",
              28: "al-Qaṣaṣ", 107: "al-Māʿūn", 51: "al-Dhāriyāt", 69: "al-Ḥāqqa", 82: "al-Infiṭār",
              76: "al-Insān", 83: "al-Muṭaffifīn", 87: "al-Aʿlā", 98: "al-Bayyina",
              89: "al-Fajr", 95: "al-Tīn", 113: "al-Falaq",
              19: "Maryam", 21: "al-Anbiyāʾ", 34: "Sabaʾ", 36: "Yā Sīn", 11: "Hūd",
              93: "al-Ḍuḥā", 101: "al-Qāriʿa", 106: "Quraysh", 108: "al-Kawthar", 94: "al-Sharḥ", 20: "Ṭā Hā",
              24: "al-Nūr", 31: "Luqmān", 55: "al-Raḥmān", 71: "Nūḥ", 96: "al-ʿAlaq",
              103: "al-ʿAṣr", 105: "al-Fīl", 109: "al-Kāfirūn", 111: "al-Masad", 112: "al-Ikhlāṣ"}


# ------------------------------------------------------------------------------------ data
def suras_used():
    """Every sūra the lessons practise on, in order: these are read whole in the reader, and
    every root in them is in the library. An example from any other sūra - Ibn Hishām quotes
    10:57 and 49:14 - is carried as an extra āya (extra_ayas), shown and lensed only."""
    return sorted({n for L in lessons.LESSONS for n in L["practice"]["suras"]})


def extra_ayas():
    """{sura: {aya}} for the examples - of lessons and of the curriculum - and the practice's
    chosen āyāt, outside the sūras the lessons practise on whole."""
    used, out = set(suras_used()), collections.defaultdict(set)
    refs = [ex[0] for L in lessons.LESSONS for st in L["steps"] for ex in st["examples"]]
    refs += [ref for t in lessons.CURRICULUM for ref, _ in t.examples]
    refs += [ref for L in lessons.LESSONS for ref in L["practice"].get("ayas", ())]
    for ref in refs:
        r = parse_ref(ref)
        if r.sura not in used:
            out[r.sura].add(r.aya)
    return dict(out)


def aya_data(n, a, ws):
    """One āya's words as the page needs them, with the answers that depend on the words
    around a kalima - definiteness and the compound - decided here with the rest."""
    out = []
    cps = [compound(w, f"{n}:{a}:{wi + 1}") for wi, w in enumerate(ws)]
    vcs = {}
    for wi in range(len(ws)):
        v = vocative(ws, wi, cps)
        if v:   # on the called noun: the word itself, or the one after a free-standing yā
            vcs[wi if any(s["part"] == "stem" and s["tag"] != "VOC" for s in ws[wi]) else wi + 1] = v
    for wi, w in enumerate(ws):
        stem, df, cp = stem_of(w), definite(ws, wi), cps[wi]
        out.append([seg_data(s, w, **({"df": df, "cp": cp} if s is stem else {})) for s in w])
        kh = khafd_why(ws, wi, cp)
        if kh:   # why the noun is in khafḍ (lesson 15)
            next(d for d, s in zip(out[-1], w) if s is stem)["kh"] = kh
        if wi in vcs:
            next(d for d, s in zip(out[-1], w) if s["part"] == "stem" and s["tag"] != "VOC")["vc"] = vcs[wi]
        if rafi(ws, wi):   # a noun in rafʿ: the doer after its verb, or the mubtadaʾ (lesson 22)
            next(d for d, s in zip(out[-1], w) if s is stem)["rf"] = rafi(ws, wi)
        if wi + 1 < len(ws) and cps[wi + 1] == "idafa":
            # the first term of an iḍāfa (lesson 12): the word the next one is annexed to
            next(d for d, s in zip(out[-1], w) if s is stem)["c1"] = "idafa"
    return [a, out]


def seg_data(seg, word, df=None, cp=None):
    """One kalima as the page needs it: no more of the corpus's fields than it shows."""
    keep = [f for f in seg["feat"][1:] if not f.startswith(("POS:", "LEM:", "ROOT:"))]
    d = {"ar": seg["ar"], "t": seg["tag"], "k": seg["kind"], "p": seg["part"], "f": keep}
    for k in ("root", "lemma", "case", "unwritten"):
        if seg.get(k):
            d[k] = seg[k]
    if gender(seg):
        d["g"], d["gs"], d["n"] = gender(seg), gender_sign(seg), number(seg)
        if plural_kind(seg):
            d["pk"] = plural_kind(seg)
    if df:
        d["df"] = df          # definite or indefinite (lesson 6), and why: see definite()
    if cp:
        d["cp"] = cp          # the second word of a compound, and which (lesson 7)
    if person(seg, word):
        d["pp"] = person(seg, word)   # a detached pronoun of rafʿ, and whose (lesson 11)
    if pointing(seg):
        d["dm"] = pointing(seg)        # a demonstrative, near or far (lesson 16)
    if asking(seg):
        d["qa"] = asking(seg)          # a word of asking, noun or particle (lesson 17)
    if relative(seg):
        d["rl"] = relative(seg)        # a relative noun, its own form or shared (lesson 18)
    if bab(seg):
        d["bb"] = bab(seg)             # a bare past verb's pattern by its middle vowel (lesson 19)
    if madi(seg):
        d["md"] = madi(seg)            # what a past verb is built on: a, u or o (lesson 20)
    if madi_doer(seg):
        d["dp"] = madi_doer(seg)       # whose is a past verb's doer: 1, 2 or 3 (lesson 21)
    if attached(seg, word):
        d["pa"] = attached(seg, word)  # a joined pronoun in khafḍ, whose, and why (lesson 13)
    if state(seg, word):
        d["st"] = state(seg, word)    # the practice's answer, decided here once, not in JS
        d["sg"] = sign(word, word.index(seg))
    return d


def counts(n):
    """The numbers a lesson sentence may quote about sūra n: {written}, {kalimat}, {tanwin}.
    An unwritten pronoun is a kalima the grammar counts, so it is counted."""
    words = [w for _, ws in quran.sura(n) for w in ws]
    return {"written": len(words), "kalimat": sum(len(w) for w in words),
            "tanwin": sum(1 for w in words for s in w if re.search("[FNK]", s["bw"])) or "no"}


def root_data(r):
    """One root: letters, our gloss, three dictionaries, and its Qurʾānic occurrences."""
    ents = {}
    for work, pin in roots.pins(r).items():
        e = roots.entry(work, pin)
        ents[work] = None if e is None else {"vol": e.vol, "page": e.page, "q": e.q}
    occ = quran.occurrences(r)
    used = set(suras_used())
    return {"letters": quran.root_ar(r), "gloss": roots.ROOTS[r].gloss,
            "gloss_from": roots.ROOTS[r].gloss_from, "entries": ents, "n": len(occ),
            "lemmas": collections.Counter(l for *_, l in occ).most_common(8),
            "seen": sorted({f"{s}:{a}:{w}" for s, a, w, _ in occ if s in used},
                           key=lambda x: [int(y) for y in x.split(":")])}


def notice():
    """The corpus's copyright block, verbatim: its licence requires it be reproduced."""
    out = []
    for line in open(quran.PATH, encoding="utf-8"):
        if line.startswith("LOCATION"):
            break
        out.append(line.rstrip("\r\n").lstrip("#").rstrip())
    return "\n".join(out).strip("=\n ")


def passage(work, vol, first, last):
    """The pages a lesson teaches, as readable blocks, for the Sources part: the whole passage,
    so the learner can see each quoted phrase in its place. tools/entries.blocks() reads the
    markup; each block is kept if the page its first line sits on is one of these."""
    lines, _ = entries.headings(work)
    return [(k, t) for k, t, i in entries.blocks(work, 0, len(lines))
            if entries.page_at(work, i)[0] == vol and first <= entries.page_at(work, i)[1] <= last]


def at(work, phrase):
    """A quoted phrase with the volume and page it is found on, for the page to cite."""
    loc = nasab.locate(work, phrase)
    return {"work": work, "q": phrase, "vol": loc[0], "page": loc[1]}


def build_data():
    works = {k: v for k, v in nasab.sources().items() if v.get("section") == "learn"}
    les = []
    for L in lessons.LESSONS:
        L = dict(L, steps=[dict(st, matn=at(*st["matn"]) if st["matn"] else None,
                                examples=[[ex[0], ex[1], ex[2]] + ([at(*ex[3])] if len(ex) > 3 else [])
                                          for ex in st["examples"]])
                           for st in L["steps"]])
        vol, p1, p2 = L["pages"]
        L["passage"] = passage(L["book"], vol, p1, p2)
        les.append(L)
    return {
        "suras": {n: [aya_data(n, a, ws) for a, ws in quran.sura(n)] for n in suras_used()},
        "counts": {n: counts(n) for n in suras_used()},
        "lessons": les,
        "curriculum": [{"n": i, "en": t.en, "ar": t.ar, "lessons": list(t.lessons),
                        "matn": at(*t.matn) if t.matn else None,
                        "ex": [[ref, kind, lessons.SHOWS[kind]] for ref, kind in t.examples]}
                       for i, t in enumerate(lessons.CURRICULUM, 1)],
        # the āyāt the curriculum's examples come from, outside the lessons' sūras: shown and
        # lensed, never read in the reader or practised
        "extra": {n: [aya_data(n, a, ws) for a, ws in quran.sura(n) if a in ayas]
                  for n, ayas in extra_ayas().items()},
        "terms": {k: {"g": t.group, "ar": t.ar, "lat": t.lat, "en": t.en, "def": t.definition,
                      **({"book": at(*t.book)} if t.book else {})}
                  for k, t in lessons.TERMS.items()},
        "roots": {r: root_data(r) for r in roots.ROOTS},
        "works": {k: {**{kk: v[kk] for kk in ("title_ar", "title_lat", "author_ar", "author_lat",
                                              "death_ah", "edition", "version_uri")},
                      # a citation names the volume only where the work has more than one;
                      # volume 0 is OpenITI's front matter, not a volume of the book
                      "vols": 0 if k == "QuranicCorpus" else len({m[1] for m in entries.marks(k) if m[1]})}
                  for k, v in works.items()},
        "sura_names": {n: SURA_NAMES[n] for n in suras_used() + sorted(extra_ayas())},
        "notice": notice(),
        "ui": {lang: {k: v[lang] for k, v in UI.items()} for lang in ("en", "id", "ms")},
        "tr": learn_i18n.TR,
    }


# ----------------------------------------------------------------------------------- check
Ref = collections.namedtuple("Ref", "sura aya word seg")


def parse_ref(ref):
    """'1:2', '1:2:3' or '1:2:3:1' as Ref(sura, aya, word or None, segment or None)."""
    p = [int(x) for x in ref.split(":")] + [None, None]
    return Ref(*p[:4])


def unit(ref):
    """(the word's segments, the referenced segments, the segment before them) for a ref, or
    (None, None, None) if it names nothing. For an aya ref the word is the whole verse."""
    r = parse_ref(ref)
    ayas = dict(quran.sura(r.sura))
    if r.aya not in ayas:
        return None, None, None
    if r.word is None:
        segs = [g for w in ayas[r.aya] for g in w]
        return segs, segs, None
    if not 1 <= r.word <= len(ayas[r.aya]):
        return None, None, None
    word = ayas[r.aya][r.word - 1]
    before = ayas[r.aya][r.word - 2][-1] if r.word > 1 else None
    if r.seg is None:
        return word, word, before
    if not 1 <= r.seg <= len(word):
        return None, None, None
    return word, [word[r.seg - 1]], (word[r.seg - 2] if r.seg > 1 else before)


# A pattern (wazn) as a template on the corpus's own spelling: 1, 2, 3 are the root letters.
WAZN = {"faʿala": "1a2a3", "fāʿil": "1aA2i3", "mafʿūl": "ma1o2uw3", "faʿīl": "1a2iy3",
        "afʿal": ">a1o2a3", "faʿʿāl": "1a2~aA3", "mafʿil": "ma1o2i3", "mifʿāl": "mi1o2aA3",
        "faʿila": "1a2i3", "faʿula": "1a2u3"}
FORMS = ("II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X")


def wazn(seg, name):
    """Is the kalima on this pattern? Its root letters go into the template; the case ending,
    a sun letter's shadda after al-, and the Uthmani marks are not part of the pattern."""
    r = seg.get("root") or ""
    if len(r) != 3:
        return False
    bw = END_MARKS.sub("", seg["bw"]).replace("`", "A")
    if bw[1:2] == "~":
        bw = bw[0] + bw[2:]
    t = "".join(re.escape(r[int(c) - 1]) if c.isdigit() else re.escape(c) for c in WAZN[name])
    return bool(re.fullmatch(t + r"(FA|[uaiNKF])?", bw))


def bab(seg):
    """'a', 'i' or 'u' for a bare three-letter past verb (lesson 19): the vowel on its ʿayn, the
    middle root letter, which al-Miftāḥ p. 36 uses to tell faʿala, faʿila and faʿula apart. None
    for a passive, a derived form, or a root that is weak, hamzated or doubled - their ʿayn does
    not show its vowel (qāla, ramā, radda) - and for a stem whose letters do not line up."""
    f = seg.get("feat") or []
    if seg["tag"] != "V" or "PERF" not in f or "PASS" in f or any(x in f for x in (f"({v})" for v in FORMS)):
        return None
    if weak_class(seg.get("root")) != "sahih":
        return None
    r, bw = seg["root"], seg["bw"]
    if bw[1:2] == "~":                       # a sun letter doubled after la- or fa-
        bw = bw[0] + bw[2:]
    m = re.match(re.escape(r[0]) + "a" + re.escape(r[1]) + "([aiu])" + re.escape(r[2]), bw)
    return m.group(1) if m else None


def madi(seg):
    """What an active past verb is built on (lesson 20), by who its doer is: 'u' (ḍamma) before
    the -ū of a group of men, 'o' (sukūn) before a doer's pronoun that carries a vowel (-tu,
    -ta, -nā, -tum, -na), and 'a' (fatḥa) otherwise (al-Miftāḥ p. 53, Qaṭr p. 4). None for a
    passive, and for a root whose last letter is wāw or yāʾ: hadā and aʿṭā hide their fatḥa."""
    f, r = seg["feat"], seg.get("root") or ""
    if seg["tag"] != "V" or "PERF" not in f or "PASS" in f or not r or r[-1] in "wy":
        return None
    p = next((x for x in f if x[:1] in "123"), None)
    return None if p is None else "u" if p == "3MP" else "a" if p[0] == "3" and p != "3FP" else "o"


def madi_doer(seg):
    """Whose is an active past verb's doer (lesson 21): '1' the speaker (-tu, -nā), '2' the one
    spoken to (-ta, -ti, -tumā, -tum, -tunna), '3' someone absent - al-Ājurrūmiyya's twelve
    (p. 11), from the corpus's person tag. Weak roots are kept: -tu and -nā show on ramaytu as
    on khalaqtu."""
    f = seg["feat"]
    if seg["tag"] != "V" or "PERF" not in f or "PASS" in f:
        return None
    p = next((x for x in f if x[:1] in "123"), None)
    return p[0] if p else None


def weak_class(root):
    """The class of a triliteral root by its letters (al-Miftah pp. 35-42): hamzated, doubled,
    mithal (weak first), ajwaf (weak middle), naqis (weak last), lafif (two weak), or sound."""
    if len(root or "") != 3:
        return None
    weak = [c in "wy" for c in root]
    if sum(weak) == 2:
        return "lafif"
    if weak[0]:
        return "mithal"
    if weak[1]:
        return "ajwaf"
    if weak[2]:
        return "naqis"
    if "A" in root:
        return "mahmuz"
    return "mudaaf" if root[1] == root[2] else "sahih"


def word_before(ref):
    """The whole word before a sura:aya:word ref, or None."""
    r = parse_ref(ref)
    ws = dict(quran.sura(r.sura)).get(r.aya, [])
    return ws[r.word - 2] if r.word and r.word > 1 else None


def voc_of(ref):
    """vocative() for the word a ref names, whether yā is on it or stands just before it."""
    ws, i = aya_of(ref)
    cps = [compound(w, f"{parse_ref(ref).sura}:{parse_ref(ref).aya}:{j + 1}") if j in (i, i + 1) else None
           for j, w in enumerate(ws)]
    own = any(s["part"] == "stem" and s["tag"] != "VOC" for s in ws[i])
    return (vocative(ws, i, cps) if own else None) or (vocative(ws, i - 1, cps) if i else None) or ""


def aya_of(ref):
    """(the āya's words, the index of the ref's word) - for answers that look at neighbours."""
    r = parse_ref(ref)
    return dict(quran.sura(r.sura))[r.aya], (r.word or 1) - 1


KANA = ("SP:kaAn", "SP:kaAd")     # kāna, laysa, aṣbaḥa... and kāda: their noun is an ism, not a doer


def rafi(ws, wi):
    """Why a noun is in rafʿ, by word order alone (lesson 22): 'fail' straight after an active
    verb whose doer is not written on it (he or she: 3MS, 3FS) - Ibn Ājurrūm's 'noun in rafʿ
    whose verb is mentioned before it'; 'mubtada' when it opens the āya, since Ibn Hishām says
    the doer's verb never comes after it (Qaṭr p. 13). None otherwise, and for a word with any
    prefix but al-: after wa- it may be joined to what came before.
    ponytail: word order, not syntax - the corpus has no treebank. An āya that opens with the
    khabar of an unwritten mubtadaʾ is labelled mubtada: on the page, nāru llāhi (104:6) and
    dhawātā (55:48), read by hand; all 47 doers were right. So the practice uses hand-read
    āyāt and test_wasl holds a key; a doer after its object (2:124) is missed."""
    w = ws[wi]
    st = stem_of(w)
    if st["kind"] != "ism" or any(s["part"] == "prefix" and s["tag"] != "DET" for s in w):
        return None
    if wi == 0:
        # a pronoun only if it is one of the twelve of rafʿ: iyyāka (1:5) is naṣb, placed first
        return "mubtada" if (st.get("case") == "NOM" or st["tag"] == "DEM" or person(st, w)) \
            and st["tag"] not in ("REL", "INTG") else None
    pv = stem_of(ws[wi - 1])
    pf = pv["feat"]
    if st.get("case") == "NOM" and pv["tag"] == "V" and "PASS" not in pf and "IMPV" not in pf \
            and ("3MS" in pf or "3FS" in pf) and not any(x in pf for x in KANA):
        return "fail"
    return None


def stem_of(word):
    return next((s for s in word if s["part"] == "stem"), word[0])


def shows(kind, word, segs, prev, ref):
    """Does the corpus's analysis bear out what the example claims? A whole āya can only
    claim to be speech; every other claim is about one word or kalima."""
    whole = parse_ref(ref).word is None
    if whole:
        # speech, as far as the analysis can tell: more than one kalima, and a verb or a
        # noun in rafʿ for the sentence to stand on. A nominal sentence opens with a noun in
        # rafʿ (or a pronoun) and has no verb; a verbal one opens with its verb.
        first = next((s for s in segs if s["part"] == "stem"), segs[0])
        return {"sentence": len(segs) > 1 and any(s["kind"] == "fil" or s.get("case") == "NOM"
                                                  for s in segs),
                "nominal": (first.get("case") == "NOM" or first["tag"] == "PRON")
                           and not any(s["kind"] == "fil" for s in segs),
                "verbal": first["kind"] == "fil"}.get(kind, False)
    stem = next((s for s in segs if s["part"] == "stem"), segs[0])
    f = set(stem["feat"])
    before = word_before(ref) if parse_ref(ref).seg is None else None
    bstem = stem_of(before) if before else None
    if kind.startswith("wazn:"):
        return kind[5:] in WAZN and wazn(stem, kind[5:])
    if kind.startswith("form_"):
        return stem["kind"] == "fil" and f"({kind[5:]})" in f if kind[5:] in FORMS else False
    if kind.startswith("root:"):
        return stem.get("root") == kind[5:]
    if kind.startswith("root_"):
        return weak_class(stem.get("root")) == kind[5:]
    if kind in ("kh_harf", "kh_idafa", "kh_tabi"):     # also a branch: compound() calls shows()
        ws, i = aya_of(ref)
        return khafd_why(ws, i, compound(word, ref)) == kind[3:]
    if kind in ("voc_damm", "voc_nasb"):    # here, not in the table below: voc_of() calls
        return voc_of(ref).startswith(kind[4:])   # compound(), which calls shows() for every kind
    return {
        "al": any(s["tag"] == "DET" for s in word),
        "gen": stem.get("case") == "GEN",
        "after_p": prev is not None and prev["tag"] == "P" and stem["kind"] == "ism",
        "pron": stem["tag"] == "PRON",
        "verb": stem["kind"] == "fil",
        "harf": all(s["kind"] == "harf" for s in segs),
        "imperative": stem["kind"] == "fil" and "IMPV" in stem["feat"],
        "two": len(word) == 2,
        "sentence": False,
        "nom": stem.get("case") == "NOM" and stem["tag"] not in MABNI,
        "acc": stem.get("case") == "ACC" and stem["tag"] not in MABNI,
        "ind": stem["kind"] == "fil" and "IMPF" in stem["feat"] and state(stem) == "raf",
        "jus": stem["kind"] == "fil" and state(stem) == "jazm",
        "mabni": stem["tag"] in MABNI,
        # gender and number, from the corpus's own tag (lessons from the IQL sequence on)
        "fem": bool(f & {"F", "FS", "FD", "FP"}),
        "masc": bool(f & {"M", "MS", "MD", "MP"}),
        "single": bool(f & {"M", "F", "MS", "FS"}) and not f & {"MD", "FD", "MP", "FP"},
        "dual": bool(f & {"MD", "FD", "D"}),
        "plural": bool(f & {"MP", "FP"}),
        "def": any(s["tag"] == "DET" for s in word) or stem["tag"] == "PN",
        "indef": "INDEF" in f,
        "pron_free": stem["tag"] == "PRON" and stem["part"] == "stem",
        "pron_suffix": any(s["tag"] == "PRON" and s["part"] == "suffix" for s in word)
                       and stem["kind"] == "ism",
        "dem": stem["tag"] == "DEM", "rel": stem["tag"] == "REL", "intg": stem["tag"] == "INTG",
        "voc": any(s["tag"] == "VOC" for s in word),
        "neg": stem["tag"] == "NEG", "fut": any(s["tag"] == "FUT" for s in word),
        "perf": stem["kind"] == "fil" and "PERF" in f,
        "active": stem["kind"] == "fil" and "PERF" in f and "PASS" not in f,
        "by_speaker": madi_doer(stem) == "1", "by_addressee": madi_doer(stem) == "2",
        "by_absent": madi_doer(stem) == "3",
        "mubtada": rafi(*aya_of(ref)) == "mubtada",
        "madi_fatha": madi(stem) == "a", "madi_damma": madi(stem) == "u", "madi_sukun": madi(stem) == "o",
        "impf": stem["kind"] == "fil" and "IMPF" in f,
        "passive": stem["kind"] == "fil" and "PASS" in f,
        "subj": stem["kind"] == "fil" and stem.get("mood") == "MOOD:SUBJ",
        # al-Miftāḥ: the prohibition is "what is made jussive by lā" - the corpus tags that lā
        # NEG or PRO, so the test is the book's: a jussive straight after lā
        "prohib": stem["kind"] == "fil" and stem.get("mood") == "MOOD:JUS" and prev is not None
                  and END_MARKS.sub("", prev["bw"]) == "laA",
        "act_pcpl": {"ACT", "PCPL"} <= f, "pass_pcpl": {"PASS", "PCPL"} <= f, "vn": "VN" in f,
        # two words that belong together: an adjective agreeing with its noun, a noun joined
        # by wa- in the same state, the second term of an annexation, the doer after its verb
        "naat": stem["tag"] == "ADJ" and bstem is not None and bstem["kind"] == "ism"
                and stem.get("case") == bstem.get("case") is not None,
        "atf": word[0]["tag"] == "CONJ" and bstem is not None and stem["kind"] == "ism"
               and stem.get("case") == bstem.get("case") is not None,
        # a proper name cannot be annexed - it is definite already - so after Allāhi, rabbi
        # describes, it is not annexed (1:2); the first term must be a common noun
        "idafa": stem.get("case") == "GEN" and bstem is not None and bstem["tag"] == "N"
                 and before[-1] is bstem and "INDEF" not in bstem["feat"]
                 and not any(s["tag"] == "DET" for s in before),
        "doer": stem.get("case") == "NOM" and bstem is not None and bstem["kind"] == "fil",
        "rel_specific": relative(stem) == "specific", "rel_shared": relative(stem) == "shared",
        "ask_noun": (asking(stem) or "").startswith("ism"), "ask_harf": (asking(stem) or "").startswith("harf"),
        "dem_near": pointing(stem) == "near", "dem_far": pointing(stem) == "far",
        "pron_annexed": (attached(stem, word) or "").endswith(":i"),
        "pron_after_p": (attached(stem, word) or "").endswith(":p"),
        "speaker": (person(stem, word) or "")[:1] == "1",
        "addressee": (person(stem, word) or "")[:1] == "2",
        "absent": (person(stem, word) or "")[:1] == "3",
        "fem_verb": stem["kind"] == "fil" and bool(f & {"3FS", "3FD", "3FP"}),
        "fem_nosign": gender(stem) == "f" and gender_sign(stem) == "none",
        "fem_taa": gender(stem) == "f" and gender_sign(stem) == "taa",
        "broken": plural_kind(stem) == "b",
        **{k: (definite(*aya_of(ref)) or "") == v
           for k, v in (("def_annexed", "d:annexed"), ("indef_annexed", "n:annexed"), ("indef_nun", "n:nun"))},
        **{"sign_" + k: sign(word, word.index(stem)) == k
           for k in ("damma", "fatha", "kasra", "sukun", "waw", "alif", "ya", "nun", "hadhf",
                     "assumed")},
    }[kind]


MABNI = {"PRON", "REL", "DEM"}      # their endings never change


def state(seg, word=()):
    """Which of the four states a kalima is in, or None if its ending cannot change: a noun by
    its case, a present verb by its mood (none marked is rafʿ: it 'stays in rafʿ until a
    particle of naṣb or jazm comes before it'). Particles, mabnī nouns, the past verb and the
    command have no iʿrāb. A word after yā of calling is left out too: the corpus calls
    ayyuhā rafʿ, the grammarians mabnī, and the vocative is not yet taught. The practice of
    lessons 2 and 3 is scored against this."""
    if seg["tag"] in MABNI or any(x["tag"] == "VOC" for x in word):
        return None
    # a word of asking has no state to ask: man, mā and kam are mabnī (Qaṭr p. 4), and for ayy
    # the corpus's case is not to be trusted - it calls ayyi in min ayyi shayʾin (80:18) rafʿ
    if seg["tag"] == "INTG":
        return None
    if seg["kind"] == "ism":
        return {"NOM": "raf", "ACC": "nasb", "GEN": "khafd"}.get(seg.get("case"))
    if seg["kind"] == "fil" and "IMPF" in seg["feat"]:
        return {"MOOD:SUBJ": "nasb", "MOOD:JUS": "jazm"}.get(seg.get("mood"), "raf")
    return None


# ------------------------------------------------------------------------------- the sign
# The sign that SHOWS the state (al-Ajurrumiyya pp. 6-8): a vowel, a letter, a dropped letter,
# or nothing to be heard. Decided here once, from the corpus's form and analysis, and put in
# the page as `sg`; the lens and the practice say it, never guess it from the last vowel -
# dini, 'my religion', is rafʿ and visibly ends in -i.
END_MARKS = re.compile(r"[\^#:@\"\[\];,.!\-+%\]`]+$")       # Uthmani marks after the last letter
FIVE_NOUNS = {">ab", ">ax", "Ham", "fuw", "*uw"}
FIVE_VERB_SUBJECTS = {"PRON:2MP", "PRON:3MP", "PRON:2D", "PRON:3MD", "PRON:3FD", "PRON:2FS"}
VOWEL_SIGN = {"u": "damma", "N": "damma", "a": "fatha", "F": "fatha", "i": "kasra", "K": "kasra"}


def sign(word, i):
    """The sign of iʿrāb of kalima i of a word, or None if it has no state."""
    s = word[i]
    st = state(s, word)
    if not st:
        return None
    bw, f, lem = END_MARKS.sub("", s["bw"]), s["feat"], s.get("lemma_id", "").rstrip("N")
    nxt = word[i + 1] if i + 1 < len(word) else None
    if s["kind"] == "fil":
        # the subject's own letters (-ūna, -āni, -īna, or -ū, -ā, -ī when the nūn has gone): a
        # person alone is not enough, since tarmī-him, "pelting them", carries an OBJECT -him
        if (nxt and nxt["tag"] == "PRON" and FIVE_VERB_SUBJECTS & set(nxt["feat"])
                and re.fullmatch(r"(w|uw|A|y|iy)(na|ni)?[A`]?", END_MARKS.sub("", nxt["bw"]))):
            return "nun" if st == "raf" else "hadhf"           # the five verbs: nūn, or no nūn
        if st == "jazm":
            return "hadhf" if bw[-1] in "aiuAwyY" else "sukun"  # lam tara: its alif has gone
        return VOWEL_SIGN.get(bw[-1]) if bw[-1] == {"raf": "u", "nasb": "a"}[st] else "assumed"
    if {"MD", "FD", "D"} & set(f):                                       # the dual
        return "alif" if st == "raf" else "ya"
    if "MP" in f and (re.search(r"(uw|iy)na$", bw) or lem.endswith(("uwn", "iyn"))):
        return "waw" if st == "raf" else "ya"                            # the sound masc. plural
    if lem in FIVE_NOUNS and re.search(r"(uw|aA|iY|iy)$", bw):
        return {"raf": "waw", "nasb": "alif", "khafd": "ya"}[st]         # abū, abā, abī
    if "FP" in f and re.search(r"[A`]t[uiaNKF]$", bw):
        return "damma" if st == "raf" else "kasra"                       # -ātu, -āti, -āti
    last = "F" if bw.endswith("FA") else bw[-1]                          # naran: tanwin, then alif
    if last in {"raf": "uN", "nasb": "aF", "khafd": "iK"}[st]:
        return VOWEL_SIGN[last]
    return "fatha" if st == "khafd" and last == "a" else "assumed"      # a diptote; or unheard


# ----------------------------------------------------------------------------- gender
def gender(seg):
    """'m' or 'f' for a noun or adjective the corpus gives a gender, else None. Pronouns,
    demonstratives and relatives are left out (their gender is in their person), and so are
    proper names: Allāh is not to be sorted in a drill."""
    if seg["kind"] != "ism" or seg["tag"] in MABNI or seg["tag"] == "PN":
        return None
    f = set(seg["feat"])
    return "f" if f & {"F", "FS", "FD", "FP"} else "m" if f & {"M", "MS", "MD", "MP"} else None


def gender_sign(seg):
    """How a feminine shows: 'fp' a feminine plural in -āt, 'fd' a feminine dual, 'taa' the tāʾ
    (round, or open before a pronoun: imraʾatu-hu), 'none' no sign at all (nār, 'fire'); and
    'm' for a masculine, which has no sign of its own."""
    if gender(seg) != "f":
        return "m"
    f, bw = set(seg["feat"]), END_MARKS.sub("", seg["bw"])
    if "FP" in f:
        return "fp"
    if "FD" in f:
        return "fd"
    return "taa" if "p" in bw or re.search(r"[aA]t[uaiNKF]?$", bw) else "none"


def plural_kind(seg):
    """For a plural: 'm' sound masculine (-ūna, -īna, or -ū, -ī annexed), 'f' sound feminine
    (-āt), 'b' broken. The same reading of the ending sign() makes."""
    if number(seg) != "p":
        return None
    bw, f = END_MARKS.sub("", seg["bw"]), set(seg["feat"])
    if "MP" in f and re.search(r"(uw|iy)(na)?$", bw):
        return "m"
    return "f" if "FP" in f and re.search(r"[A`]t[uiaNKF]?$", bw) else "b"


def number(seg):
    """'s', 'd' or 'p' for a noun gender() sorts: the corpus gives number with gender (MS, FD,
    MP); a gender alone (M, F) is a single noun. A broken plural is MP or FP like a sound one."""
    if not gender(seg):
        return None
    f = set(seg["feat"])
    return "p" if f & {"MP", "FP"} else "d" if f & {"MD", "FD"} else "s"


def person(seg, word):
    """'1S', '3MP' and so on for one of al-Ājurrūmiyya's twelve pronouns (p. 13): a pronoun
    standing as its own word. Not one after a particle (la-kum), which is attached, and not
    iyyā-, the detached pronoun of naṣb, which those twelve do not include."""
    if seg["tag"] != "PRON" or seg["part"] != "stem" or seg["bw"].startswith("<iy~"):
        return None
    if any(s["tag"] == "P" for s in word):
        return None
    return next((f for f in seg["feat"] if f[:1] in "123"), None)


def attached(seg, word):
    """'2MP:i' and so on for a joined pronoun in khafḍ (lesson 13): the person, then why -
    'i' when the noun before it is annexed to it (dīnu-kum), 'p' when a particle of khafḍ
    governs it (la-kum, ʿalay-him). A joined pronoun on a verb or on inna is not in khafḍ (the
    -ka of akramaka is naṣb) and gets None, as does one the text does not write."""
    if seg["tag"] != "PRON" or seg.get("unwritten"):
        return None
    pers = next((f.replace("PRON:", "") for f in seg["feat"] if f.replace("PRON:", "")[:1] in "123"), None)
    i = word.index(seg)
    if seg["part"] == "suffix" and i:
        host = word[i - 1]
        # a pronoun is never the noun a pronoun is annexed to: the -hum of razaqnā-hum, "We
        # provided them", follows the subject -nā and is the verb's object
        why = "p" if host["tag"] == "P" else "i" if host["kind"] == "ism" and host["tag"] != "PRON" else None
    else:
        why = "p" if seg["part"] == "stem" and any(s["tag"] == "P" for s in word[:i]) else None
    return f"{pers}:{why}" if pers and why else None


def relative(seg):
    """'specific' or 'shared' for a relative noun (lesson 18). Qaṭr p. 9 lists alladhī, allatī,
    alladhāni, allatāni, alladhīna, allāʾī and allātī - a form for each gender and number - and
    then 'with the sense of all of them, man, mā and ayy'. None for the rest the corpus tags
    REL: ulāʾi and hāʾulāʾi, which Qaṭr lists as demonstratives."""
    if seg["tag"] != "REL":
        return None
    lem = seg.get("lemma_id")
    return "specific" if lem in ("{l~a*iY", "{l~a`^_#iY") else "shared" if lem in ("man", "maA") else None


UNCLASSED_INTG = {">an~aY`"}   # annā; see quran.NOUN_INTG


def asking(seg):
    """'ism' or 'harf' for a word of asking (lesson 17): man, mā, mādhā, kam, ayy, kayfa, matā,
    ayna and ayyāna are nouns, hal and the a- of asking particles (quran.NOUN_INTG says why).
    None for annā, which the books in the corpus do not class."""
    if seg["tag"] != "INTG" or seg.get("lemma_id") in UNCLASSED_INTG:
        return None
    which = {"hal": "hal", "man": "man", "kam": "kam", "maA": "ma", "maA*aA": "madha", ">aY~": "ayy",
             "kayof": "kayfa", "mataY`": "mata", ">ayon": "ayna", ">ay~aAn": "ayyana"}
    return seg["kind"] + ":" + which.get(seg.get("lemma_id"), "a")


def pointing(seg):
    """'near' or 'far' for a demonstrative (lesson 16). Qaṭr p. 8: 'the far one is with the
    kāf', so a kāf in the word decides it - dhālika, tilka, ulāʾika, dhālikum. Left out: dhā alone,
    which after mā or man is the relative of lesson 17; hunā, a place; and hākadhā, 'thus'."""
    if seg["tag"] != "DEM" or seg.get("lemma_id") in ("*aA", "hunaA", "ha`ka*aA"):
        return None
    return "far" if "k" in END_MARKS.sub("", seg["bw"]) else "near"


def khafd_why(ws, wi, cp):
    """'harf', 'idafa' or 'tabi' for a noun in khafḍ (lesson 15): al-Ājurrūmiyya's three kinds
    of makhfūḍ (p. 22) - by a particle, by iḍāfa, or following a word in khafḍ (an adjective, or
    a noun joined by ʿaṭf). None where the word is not in khafḍ or the reason is none of these
    three as the earlier lessons decide them: a badal, rabbi after Allāhi, a pronoun."""
    w = ws[wi]
    stem = stem_of(w)
    if stem["kind"] != "ism" or stem["tag"] in MABNI or state(stem, w) != "khafd":
        return None
    i = w.index(stem)
    # the particle is in the word (bi-rabbi, wa-l-samāʾi: the oath's wāw, before al-) or is the
    # whole of the word before (ilā l-ibili), with nothing but al- between
    if any(s["tag"] == "P" for s in w[:i]) or \
            (wi and ws[wi - 1][-1]["tag"] == "P" and all(s["tag"] == "DET" for s in w[:i])):
        return "harf"
    return {"idafa": "idafa", "naat": "tabi", "atf": "tabi"}.get(cp)


def vocative(ws, wi, cps):
    """'damm:alam', 'damm:maqsuda', 'nasb:mudaf' or 'nasb:tanwin' for the noun called by yā
    (lesson 14), or None. Decided by al-Ājurrūmiyya's five kinds (p. 21) from the shape of the
    words, never from the corpus's case: it tags yā qawmi rafʿ forty times and naṣb thirty, and
    yā Mūsā both ways. A proper name alone, and a common noun with a written ḍamma and no
    tanwīn - one particular thing called - are built on ḍamma. Annexed to a word or to a
    pronoun (written, or the unwritten -ī of yā qawmi) it is in naṣb; so is a noun with the
    tanwīn of fatḥa, which may be an indefinite not meant for one or like an annexed one - the
    shape cannot tell those two apart, and both are naṣb. Left out: ayyuhā, whose noun is the
    word after it; allāhumma; and the yā of layta and of a lament."""
    w = ws[wi]
    if not any(s["tag"] == "VOC" for s in w):
        return None
    called = [s for s in w if s["part"] == "stem" and s["tag"] != "VOC"]
    if not called and wi + 1 < len(ws):
        wi, w = wi + 1, ws[wi + 1]
        called = [s for s in w if s["part"] == "stem"]
    if not called or called[0]["tag"] not in ("N", "PN") or called[0].get("lemma_id") in ("Oay~", ">ay~"):
        return None
    stem = called[0]
    if stem.get("lemma_id", "").startswith("{ll~ahum"):     # allāhumma: its -mma stands for the yā
        return None
    annexed = any(s["part"] == "suffix" and s["tag"] == "PRON" for s in w) or \
        (wi + 1 < len(ws) and cps[wi + 1] == "idafa")
    if annexed:
        return "nasb:mudaf"
    bw = END_MARKS.sub("", stem["bw"])
    if stem["tag"] == "PN":
        return "damm:alam"
    if bw.endswith("F"):
        return "nasb:tanwin"
    return "damm:maqsuda" if bw.endswith("u") else None


# --------------------------------------------------------------------------- definiteness
# Al-Ājurrūmiyya p. 14: the definite are five - the pronoun, the proper name, the mubham
# (this, these), the noun with al-, and what is annexed to one of these four; Qaṭr p. 8 adds
# the relative noun, and says the annexed noun is "according to what it is annexed to". The
# answer is the KIND of definite, so the reason can name it.
DEF_KIND = {"PRON": "pron", "DEM": "dem", "REL": "rel", "PN": "name"}


def definite(ws, i):
    """'d:why' or 'n:why' for the noun that is word i of an āya, or None where the books give
    no clean answer. why: pron, dem, rel, name, al, tanwin, nun, annexed. Left out, each because
    the answer turns on what these lessons do not teach: a word after yā, as the state is; a
    pronoun after a particle (la-kum), asked as the particle's noun rather than on its own; a
    kunya, which is a proper name the corpus tags as two common nouns (Abū Lahab, 111:1); ghayr,
    which annexation does not make definite; and a participle or adjective annexed to what it
    governs (ḥammālata l-ḥaṭab), which the grammarians do not count as made definite either."""
    w, stem = ws[i], stem_of(ws[i])
    if stem["kind"] != "ism" or any(s["tag"] == "VOC" for s in w):
        return None
    if i and stem_of(ws[i - 1]).get("lemma") == "أَبٌ" or stem.get("lemma") == "أَبٌ":
        return None
    if stem["tag"] in DEF_KIND:
        return None if stem["tag"] == "PRON" and any(s["tag"] == "P" for s in w) \
            else "d:" + DEF_KIND[stem["tag"]]
    if any(s["tag"] == "DET" for s in w):
        return "d:al"
    if "INDEF" in stem["feat"]:
        return "n:tanwin"
    if not gender(stem):
        return None
    if re.search(r"(uw|iy|aA|ayo)n[ai]$", END_MARKS.sub("", stem["bw"])) and number(stem) != "s":
        return "n:nun"        # a dual or plural that keeps its nūn is not annexed, and has no al-
    if stem.get("lemma") == "غَيْر" or stem["tag"] == "ADJ" or "PCPL" in stem["feat"]:
        return None
    if any(s["tag"] == "PRON" and s["part"] == "suffix" for s in w):
        return "d:annexed"
    nxt = definite(ws, i + 1) if i + 1 < len(ws) and stem_of(ws[i + 1]).get("case") == "GEN" else None
    return nxt[0] + ":annexed" if nxt else None


def compound(word, ref):
    """Which incomplete compound a word closes with the word before it, as shows() reads it:
    'idafa', 'naat' or 'atf', or None."""
    segs = word
    return next((k for k in ("idafa", "naat", "atf") if shows(k, word, segs, None, ref)), None)


WEAK = set("اويىءأإآؤئ")


def about_root(q, r, work):
    """Is the quotation about this root at all? A quotation can be on the pinned page and still
    belong to the wrong entry - al-Raghib's text sets some headings inside the previous entry,
    and pinning the wrong one put a line about hot water (hamim) under hamd. So some word must
    carry the root's strong letters in order (al-hamd for h-m-d; weak letters vary and are
    skipped). Ibn Faris names the letters instead of using a word - 'al-ha wa-l-mim wa-l-dal' -
    so for him the letters must run in order across his first three words.

    It catches a quotation about ANOTHER root, not every misplaced one: a stray passage that
    happens to use a word of the right root still passes (pinning al-Raghib's ضل#1 does, because
    the tail it lands in says bi-idlalihim). Pins stay a human judgement, read before writing."""
    strong = [c for c in quran.root_ar(r).split() if c not in WEAK]
    strong = [c for i, c in enumerate(strong) if i == 0 or c != strong[i - 1]]   # r-b-b is r-b

    def has(word):
        it = iter(word)
        return all(c in it for c in strong)
    words = nasab.normalise(q).split()
    return has("".join(words[:3])) if work == "Maqayis" else any(has(w) for w in words)


def check_conversion():
    """Every Qurʾān word the page shows converts back to the corpus's own spelling."""
    return [f"conversion is not exact at {s['loc']}"
            for n in suras_used() for _, ws in quran.sura(n) for w in ws for s in w
            if quran.buckwalter(s["ar"]) != s["bw"]]


def anchor_errors(where, work, phrase, pages=None):
    """A quoted phrase must be long enough to be distinctive, be in the work, and - where the
    caller names pages - be on them."""
    err = []
    if len(nasab.normalise(phrase)) < MIN_ANCHOR:
        err.append(f"{where}: phrase under {MIN_ANCHOR} characters")
    loc = nasab.locate(work, phrase)
    if loc is None:
        err.append(f"{where}: phrase not in {work}: {phrase[:40]}")
    elif pages and not (loc[0] == pages[0] and pages[1] <= loc[1] and loc[2] <= pages[2]):
        err.append(f"{where}: phrase is on {loc}, outside the lesson's pages")
    return err


def check_lessons():
    """Every step's matn on the lesson's pages, every term and count it names known, every
    example's claim borne out by the corpus, every example anchor in its book."""
    err, terms = [], set(lessons.TERMS)
    for L in lessons.LESSONS:
        P = L["practice"]
        fills = set(counts(P["suras"][0] if P["suras"] else parse_ref(P["ayas"][0]).sura))
        for i, st in enumerate(L["steps"], 1):
            where = f"lesson {L['n']} step {i}"
            if st["matn"]:
                work, ar = st["matn"]
                err += anchor_errors(where, work, ar, L["pages"] if work == L["book"] else None)
            text = st["en"] + st.get("note", "")
            err += [f"{where}: unknown term [[{k}]]" for k in re.findall(r"\[\[([a-z_]+)", text)
                    if k not in terms]
            err += [f"{where}: unknown count {{{k}}}" for k in re.findall(r"\{([a-z]+)\}", text)
                    if k not in fills]
            for ex in st["examples"]:
                ref, kind = ex[0], ex[1]
                word, segs, prev = unit(ref)
                if word is None:
                    err.append(f"{where}: example {ref} names no word")
                elif kind not in lessons.SHOWS:
                    err.append(f"{where}: example {ref} claims unknown '{kind}'")
                elif not shows(kind, word, segs, prev, ref):
                    err.append(f"{where}: the corpus does not bear out that {ref} "
                               f"{lessons.SHOWS[kind]}")
                if len(ex) > 3:
                    err += anchor_errors(f"{where} example {ref}", *ex[3])
        err += frame_errors(L, fills, terms)
    return err


def frame_errors(L, fills, terms):
    """Every lesson carries a why, a how and a recap; they are ours, so they may only re-say what
    the steps teach: no term the learner has not met by this lesson, no digit (a number belongs
    in a {count}), and every {count} one the builder can fill."""
    have = [k for k in ("why", "how", "recap") if L.get(k)]
    where = f"lesson {L['n']}"
    if len(have) < 3:
        return [f"{where}: needs why, how and recap; has {', '.join(have) or 'none'}"]
    met = {k for M in lessons.LESSONS if M["n"] <= L["n"] for st in M["steps"]
           for k in re.findall(r"\[\[([a-z_]+)", st["en"] + st.get("note", ""))}
    err = []
    for part, text in [("why", L["why"]), ("how", L["how"]["title"])] + \
            [("how", t) for t in L["how"]["steps"]] + [("recap", t) for t in L["recap"]]:
        err += [f"{where} {part}: term [[{k}]] not taught by this lesson"
                for k in re.findall(r"\[\[([a-z_]+)", text) if k not in terms or k not in met]
        err += [f"{where} {part}: unknown count {{{k}}}" for k in re.findall(r"\{([a-z]+)\}", text)
                if k not in fills]
        if re.search(r"\d", text):
            err.append(f"{where} {part}: a digit in our own prose: {text[:50]!r}")
    return err


# what each practice mode asks of a kalima, as aya_data() put it in the page
PRACTICE = {"kind": lambda d: d["k"], "state": lambda d: d.get("st"), "gender": lambda d: d.get("g"),
            "number": lambda d: d.get("n"), "definite": lambda d: (d.get("df") or "")[:1] or None,
            "compound": lambda d: d.get("cp"), "person": lambda d: (d.get("pp") or "")[:1] or None,
            "attached": lambda d: (d.get("pa") or "")[:1] or None,
            "vocative": lambda d: (d.get("vc") or ":").split(":")[0] or None,
            "khafd": lambda d: d.get("kh"), "pointing": lambda d: d.get("dm"),
            "asking": lambda d: (d.get("qa") or ":").split(":")[0] or None,
            "relative": lambda d: d.get("rl"), "bab": lambda d: d.get("bb"),
            "madi": lambda d: d.get("md"), "doer": lambda d: d.get("dp"), "rafi": lambda d: d.get("rf")}


def practice_items(L):
    """[(ref, answer)] for a lesson's practice, as the page will ask it: the whole sūras, then
    the chosen āyāt; only written kalimāt with an answer, and only `only` compounds if set."""
    P, out = L["practice"], []
    units = [(n, a, ws) for n in P["suras"] for a, ws in quran.sura(n)]
    for ref in P.get("ayas", ()):
        r = parse_ref(ref)
        units += [(r.sura, r.aya, dict(quran.sura(r.sura))[r.aya])]
    for n, a, ws in units:
        for wi, w in enumerate(aya_data(n, a, ws)[1], 1):
            for gi, d in enumerate(w, 1):
                ans = PRACTICE[P["mode"]](d)
                if ans and not d.get("unwritten") and (not P.get("only") or P["only"] in (d.get("cp"), d.get("c1"))):
                    out.append((f"{n}:{a}:{wi}:{gi}", ans))
    return out


def check_practice():
    """Every practice: a mode the page knows, chosen āyāt that exist outside its whole sūras
    and are named, and enough kalimāt to be worth the name."""
    err = []
    for L in lessons.LESSONS:
        P, where = L["practice"], f"lesson {L['n']} practice"
        if P["mode"] not in PRACTICE:
            err.append(f"{where}: unknown mode {P['mode']}")
            continue
        for ref in P.get("ayas", ()):
            r = parse_ref(ref)
            if r.word is not None or r.aya not in dict(quran.sura(r.sura)):
                err.append(f"{where}: {ref} is not an āya")
            elif r.sura in P["suras"]:
                err.append(f"{where}: {ref} is in a sūra it already practises whole")
        if P.get("only") not in (None, "idafa", "naat", "atf"):
            err.append(f"{where}: unknown filter {P['only']}")
        if len(practice_items(L)) < 8:
            err.append(f"{where}: only {len(practice_items(L))} kalimāt to ask")
    return err


def check_terms():
    """Every term's book phrase is in its book."""
    return [e for k, t in lessons.TERMS.items() if t.book
            for e in anchor_errors(f"term {k}", *t.book)]


def check_roots():
    """Every root of the lessons' sūras is in the library, every pin resolves, every quotation
    is at its pinned entry and is about the root, and every gloss rests on a real entry."""
    err, used = [], set(suras_used())
    for r, row in roots.ROOTS.items():
        if row.gloss_from not in roots.BOOKS or roots.pins(r)[row.gloss_from] is None:
            err.append(f"root {r}: gloss rests on {row.gloss_from}, which has no entry")
        if not quran.occurrences(r):
            err.append(f"root {r}: not a root of the Qurʾān")
        for work, pin in roots.pins(r).items():
            try:
                e = roots.entry(work, pin)
            except LookupError as x:
                err.append(f"root {r}: {x}")
                continue
            if e is None:
                continue
            bad = roots.entry_ok(work, e)
            if bad:
                err.append(f"root {r}: {work} {bad}")
            if not about_root(e.q, r, work):
                err.append(f"root {r}: {work} quotation does not mention the root - is the pin "
                           f"on the right entry? {e.q[:50]}")
    err += [f"sūra {n} is used by a lesson but has no name in SURA_NAMES"
            for n in sorted(used | set(extra_ayas())) if n not in SURA_NAMES]
    missing = {s["root"] for n in used for _, ws in quran.sura(n) for w in ws for s in w
               if s.get("root")} - set(roots.ROOTS)
    if missing:
        err.append(f"roots of the lessons' sūras missing from the library: {sorted(missing)}")
    return err


def check_curriculum():
    """Every topic of the curriculum: its matn on a page of its book, every example's claim
    borne out by the corpus, every written lesson it names real, and every lesson placed."""
    err, written = [], {L["n"] for L in lessons.LESSONS}
    for i, t in enumerate(lessons.CURRICULUM, 1):
        where = f"topic {i} ({t.en})"
        if t.matn:
            err += anchor_errors(where, *t.matn)
        elif not t.lessons:
            err.append(f"{where}: neither a matn nor a written lesson")
        err += [f"{where}: names lesson {n}, which is not written" for n in t.lessons if n not in written]
        for ref, kind in t.examples:
            word, segs, prev = unit(ref)
            if word is None:
                err.append(f"{where}: example {ref} names no word")
            elif kind not in lessons.SHOWS:
                err.append(f"{where}: example {ref} claims unknown '{kind}'")
            elif not shows(kind, word, segs, prev, ref):
                err.append(f"{where}: the corpus does not bear out that {ref} {lessons.SHOWS[kind]}")
        err += [f"{where}: sūra of {ref} has no name in SURA_NAMES"
                for ref, _ in t.examples if parse_ref(ref).sura not in SURA_NAMES]
    placed = [n for t in lessons.CURRICULUM for n in t.lessons]
    err += [f"lesson {n} is in no topic of the curriculum" for n in written - set(placed)]
    return err


def check_i18n():
    """Every committed translation is of a line the section still has, and passes the same
    checks a draft must pass. A missing line falls back to English; a stale one fails."""
    import assist, learn_i18n
    live, err = assist.learn_strings(), []
    for lang, tr in learn_i18n.TR.items():
        for en, out in tr.items():
            if en not in live:
                err.append(f"{lang}: no longer in the lessons, re-translate: {en[:60]!r}")
            for e in assist.check_translation(en, out, lang, draft=False):
                err.append(f"{lang}: {e}: {en[:60]!r}")
            # a practice explanation's {slots} are filled in the page: a lost one shows as "{name}"
            if sorted(re.findall(r"{\w+}", en)) != sorted(re.findall(r"{\w+}", out)):
                err.append(f"{lang}: slots differ from the English: {en[:60]!r}")
    return err


def check_unique_keys():
    """No dict literal in this file or lessons.py names a key twice. Python keeps the last one
    silently: lesson 20's `damm_c` once replaced the vocative's label this way."""
    import ast
    err = []
    for path in (__file__, lessons.__file__, os.path.join(HERE, "learn_i18n.py")):
        for node in ast.walk(ast.parse(open(path, encoding="utf-8").read())):
            if isinstance(node, ast.Dict):
                keys = [k.value for k in node.keys if isinstance(k, ast.Constant)]
                err += [f"{os.path.basename(path)} line {node.lineno}: key {k!r} given twice"
                        for k in sorted({k for k in keys if keys.count(k) > 1}, key=str)]
    return err


def check():
    """Every failure, as a list of strings. Empty means the section may be published."""
    return (check_conversion() + check_lessons() + check_practice() + check_terms() + check_roots()
            + check_curriculum() + check_i18n() + check_unique_keys())


# ----------------------------------------------------------------------------------- write
def main():
    err = check()
    for e in err:
        print("FAIL", e)
    if err:
        return 1
    print("ok - every lesson phrase, term, dictionary quotation and example checked")
    if "--check" in sys.argv:
        return 0
    data = build_data()
    tpl = open(os.path.join(HERE, "learn_template.html"), encoding="utf-8").read()
    out = (tpl.replace("{{DATA}}", script_json(data, ensure_ascii=False))
              .replace("{{ROSETTE}}", rosette())
              .replace("{{THEME}}", THEME)
              .replace("{{CSSVARS}}", "".join(f"--{k}:{v};" for k, v in PALETTE.items())))
    open(os.path.join(ROOT, "learn.html"), "w", encoding="utf-8").write(out)
    print(f"wrote learn.html  {os.path.getsize(os.path.join(ROOT, 'learn.html')) // 1024} KB  "
          f"{len(data['lessons'])} lessons, {len(data['terms'])} terms, {len(data['roots'])} roots")
    return 0


if __name__ == "__main__":
    sys.exit(main())
