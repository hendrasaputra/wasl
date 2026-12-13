#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
# Wasl - a verifiable nasab. Copyright (C) 2026 Hendra Saputra.
"""Checks for tools/assist.py that need no model and no network, so CI can run them.

The point of assist.py is that a small local model's mistakes cannot get through. So the
checks here are the mistakes: a dropped [[marker]], a changed number, a translated name,
Arabic the model wrote rather than copied, English left untranslated, a quotation that is
not on the page. Each must be REJECTED, and the honest version of each must pass. The
draft-retry-escalate loop is driven by a scripted stand-in for the model.

    python3 test_assist.py
"""
import json, os, shutil, sys, tempfile

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(ROOT, "tools"), ROOT]
import assist

ok = 0


def check(label, cond):
    global ok
    if not cond:
        print(f"  FAIL {label}")
        sys.exit(1)
    ok += 1
    print(f"  ok   {label}")


SRC = ("A noun is known by its signs: the [[khafd]] ending and the article [[al|al-]]. "
       "Al-Fātiḥa has {written} words.")
GOOD = ("Isim dikenal dari tanda-tandanya: akhiran [[khafd]] dan artikel [[al|al-]]. "
        "Al-Fātiḥa memiliki {written} kata.")

print("a faithful translation passes")
check("every check passes on a good Indonesian line", assist.check_translation(SRC, GOOD, "id") == [])

print("\nthe mistakes a small model makes are rejected")
check("a dropped [[marker]]", assist.markup_kept(SRC, GOOD.replace("[[khafd]]", "khafḍ")))
check("a lost {placeholder}", assist.markup_kept(SRC, GOOD.replace("{written}", "29")))
check("a changed number", assist.numbers_kept("Sūra 1, āya 7", "Surah 1, ayat 6"))
check("a transliterated name altered", assist.names_kept("Ibn Ājurrūm says", "Ibn Ajurrum berkata"))
check("Arabic the model wrote itself", assist.arabic_from("isim seperti كتاب", "a noun like al-ḥamdu"))
check("Arabic copied from the source is allowed",
      not assist.arabic_from("seperti ٱلْحَمْدُ", "like ٱلْحَمْدُ here"))
check("English left untranslated", assist.language("A noun is known by the signs of the noun", "id"))
check("a line in the wrong language", assist.language("Le nom est connu par ses signes et le reste", "id"))
check("a runaway answer", assist.length_ok("A short line of the lesson.", "x" * 200))
check("a blank answer to a label", assist.length_ok("particle", " "))
check("a blank answer, language", assist.language("  ", "ms"))
# measured on qwen3.5 Malay: correct one-word labels were escalated as "empty answer"
check("a one-word label passes", not assist.check_translation("The particle", "Huruf", "ms"))
check("a short gloss passes", not assist.check_translation("the article al-", "al-", "ms"))
check("a translated placeholder", assist.markup_kept("Al-Fātiḥa has {written} words.", "Al-Fātiḥa memiliki {tertulis} kata."))
check("a marker's display text may be translated", not assist.markup_kept("an [[lafz|utterance]]", "sebuah [[lafz|ujaran]]"))
check("a marker's key may not", assist.markup_kept("an [[lafz|utterance]]", "sebuah [[lafaz|ujaran]]"))
check("a transliteration the model invented", assist.names_added("the accusative", "yang mansūb"))
check("a known epithet for an English gloss is allowed", not assist.names_added("Abū Bakr the Truthful", "Abū Bakr al-Ṣiddīq"))
check("English grammar left in brackets", assist.english_left("yang manṣūb (accusative)"))
check('"noun" rendered off the class vocabulary', assist.glossary("a noun", "sebuah nama benda"))
check('"noun" as isim passes', not assist.glossary("a noun", "sebuah isim"))

print("\nquotations are checked against the page, not trusted")
# located with nasab.locate, not guessed: Ibn Sa'd 1:31, on Isma'il's mother
check("a real formula is verbatim on its page", assist.in_page("وأمه هاجر، وهي قبطية", "IbnSad", 1, 31) == [])
check("the same formula on the wrong page is rejected", assist.in_page("وأمه هاجر، وهي قبطية", "IbnSad", 1, 90))
check("an invented formula is rejected", assist.in_page("وأمه فاطمة بنت عمرو الخيالية", "IbnSad", 1, 31))
# every shape below is from Ibn Sa'd; the pattern finds, the model only trims a run-on
found = lambda t: [q for q, _ in assist.mothers_in(t)]
check("a formula is found and cut at the end of its lineage",
      found("ابن عبد المطلب. وأمه آمنة بنت وهب بن عبد مناف. وكان") == ["وأمه آمنة بنت وهب بن عبد مناف"])
check("a comma or colon after the word is still the formula",
      found("وأمه، سمية جارية الحارث، وكان") == ["وأمه، سمية جارية الحارث"]
      and found("وأمهم: أم عمرو بنت فلان، و") == ["وأمهم: أم عمرو بنت فلان"])
check("a mother whose name begins with wa- is found", found("ومريم، وأمهما وهبة بنت سليمان. و") == ["وأمهما وهبة بنت سليمان"])
check("a second name for the same woman is kept",
      found("وأمهما الصهباء, وهي أم حبيب بنت ربيعة, وكانت سبية") == ["وأمهما الصهباء, وهي أم حبيب بنت ربيعة"])
check("'full brother' is not the formula", not found("وهو أخو أنس بن مالك لأبيه وأمه، وشهد البراء أحدا"))
check("narrative is not the formula", not found("أتينا على أبي عمار، وعمار, وأمه وهم يعذبون، فقال"))
check("nor an isnad without wa-", not found("عن أبيه، عن أمه عمرة بنت عبد الرحمن قالت"))
check("nor 'his mother, he being her son'", not found("وهي أمه، وهو ابنها"))
check("a statement with no punctuation to stop it is doubtful",
      assist.mothers_in("وأمها قلابة بنت عمرو بن جعونة تزوجها أبو عمرة فولدت له")[0][1])
check("so is a verb the clause list never named", assist.doubtful("وأمها زينب بنت رسول الله صلى الله عليه وسلم وهي صبية"))
check("so is a story with no lineage in it", assist.doubtful("وأمه تبكي وهي تقول"))
check("a nisba and tribe after the lineage are not",
      not assist.doubtful("وأمهم أبية بنت محصن بن فراس بن حارثة بن الأخثم من بني سليم"))
check("nor a second name after an ASCII comma",
      not assist.doubtful("وأمهما الصهباء, وهي أم حبيب بنت ربيعة بن بجير"))
check("nor umm walad, a tribe, or a bare name",
      not any(map(assist.doubtful, ["وأمه أم ولد", "وأمه من بني خطمة", "وأمها عميرة الخولانية"])))
check("the model may answer 'not a mother statement'", assist.trim_ok("وأمه تبكي وهي تقول", "") == [])
check("the mother is the statement without its formula",
      assist.mother_name("وأمهم كلهم خديجة بنت خويلد") == "خديجة بنت خويلد")
check("a trim that is not a prefix is rejected", assist.trim_ok("وأمها قلابة بنت عمرو تزوجها أبو عمرة", "وأمها قلابه بنت عمرو"))
check("a trim that still runs on is rejected", assist.trim_ok("وأمها قلابة بنت عمرو تزوجها أبو عمرة فولدت", "وأمها قلابة بنت عمرو تزوجها أبو عمرة"))
check("a clean trim passes", not assist.trim_ok("وأمها قلابة بنت عمرو تزوجها أبو عمرة", "وأمها قلابة بنت عمرو"))
check("on Ibn Sa'd 3:17 the pattern finds the two the model missed",
      [q for q in found(assist.page_raw("IbnSad", 3, 17)) if "فاطمة" in q] ==
      ["وأمه فاطمة بنت أسد بن هاشم بن عبد مناف بن قصي", "وأمهم فاطمة بنت رسول الله صلى الله عليه وسلم"])

print("\nthe loop: draft, verify, retry with the reasons, else escalate; cache the rest")
tmp = tempfile.mkdtemp()
assist.CACHE = tmp
replies, prompts = [], []


def fake(reply_list):
    def call(prompt):
        prompts.append(prompt)
        return reply_list.pop(0), {"prompt_tokens": 10, "tokens": 5, "seconds": 0.1}
    return call


r = assist.translate(SRC, "id", model_call=fake([json.dumps({"text": GOOD})]))
check("a good first draft passes", r.ok and r.via == "model")
r = assist.translate(SRC, "id", model_call=fake([]))
check("the same request again comes from the cache, with no model call", r.ok and r.via == "cache")

prompts.clear()
r = assist.translate(SRC + " Again.", "id", model_call=fake([
    json.dumps({"text": GOOD.replace("[[khafd]]", "khafḍ") + " Lagi."}),
    json.dumps({"text": GOOD + " Lagi."})]))
check("a bad first draft is retried and the retry passes", r.ok and r.via == "model-retry")
check("the retry is told exactly what failed", "markup changed" in prompts[-1])

r = assist.translate(SRC + " Twice.", "id", model_call=fake([
    json.dumps({"text": "The noun is known."}), json.dumps({"text": "The noun is known."})]))
check("two bad drafts are escalated, not accepted", not r.ok and r.via == "escalated")
esc = [json.loads(l) for l in open(os.path.join(tmp, "escalate.jsonl"), encoding="utf-8")]
check("the escalation carries the source, the draft and the reasons",
      esc[-1]["pack"]["source"].endswith("Twice.") and esc[-1]["draft"] and esc[-1]["errors"])
check("an escalated draft is not cached", assist._cached("translate-id", prompts[-1]) is None)

# a cached draft is re-verified: if the checks have become stricter it is drafted again
assist._store("translate-id", "stale prompt", {"text": "yang mansūb (accusative)"})
r = assist.run("translate-id", "stale prompt", lambda d: assist.check_translation("the accusative", d["text"], "id"),
               model_call=fake([json.dumps({"text": "yang manṣūb"}), json.dumps({"text": "yang manṣūb"})]))
check("a cached draft that fails today's checks is not trusted", r.via != "cache")

r = assist.translate(SRC + " Bad JSON.", "id", model_call=fake(["not json", "still not json"]))
check("an unreadable answer is escalated, never crashes the run", r.via == "escalated")
shutil.rmtree(tmp)

print("\nthe term lexicon: qwen's repeated mistakes, told in the prompt and caught after")
# each is a draft from lesson 5's review that passed every other check
check("a dual made 'jamak' is rejected",
      assist.terms_ok("The dual adds an ending", "Jamak ganda menambah akhiran", "ms"))
check("a broken plural made 'mudaf' is rejected",
      assist.terms_ok("The broken plural", "Jamak mudaf", "id"))
check("a sound masculine plural made 'muannats' is rejected",
      assist.terms_ok("The sound masculine plural", "Jamak muannats", "id"))
check("a term of an iḍāfa made 'istilah' is rejected",
      assist.terms_ok("The second term is in khafḍ", "Istilah kedua dalam keadaan khafḍ", "ms"))
check("'built on ḍamma' rendered without mabnī is rejected",
      assist.terms_ok("It is built on ḍamma", "Ia dibina atas ḍamma", "ms"))
check("a pronoun made 'pronomina' is rejected, a relative pronoun left to its own name",
      assist.terms_ok("It holds a pronoun", "Ia memuat pronomina", "id")
      and not assist.terms_ok("Relative Pronouns", "Isim maushul", "id"))
check("a verse of the Qurʾān made a 'bait' is rejected",
      assist.terms_ok("Ibn Hishām's example is a verse", "Contoh Ibn Hishām ialah bait", "ms"))
check("the right renderings pass",
      not assist.terms_ok("The dual and the broken plural", "Mutsanna dan jamak taksir", "id"))
check("the prompt names the term before the model answers",
      "mutsanna (never jamak)" in assist.lexicon_hint("The dual", "id"))
check("a line with no listed term adds nothing to the prompt", assist.lexicon_hint("Next word", "id") == "")
# calibrated on the reviewed translations: the lexicon must not fault a line a person passed
import learn_i18n
faulted = [en[:50] for lang, tr in learn_i18n.TR.items() for en, out in tr.items()
           if assist.terms_ok(en, out, lang)]
check("no reviewed translation is faulted by the lexicon " + "; ".join(faulted[:3]), not faulted)

print(f"\n{ok} checks passed.")
