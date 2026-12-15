# SPDX-License-Identifier: GPL-3.0-or-later
# Wasl - a verifiable nasab. Copyright (C) 2026 Hendra Saputra.
"""Render the Threads campaign in campaign.py to PNG cards and posts.md.

    python3 marketing/threads/render.py          check, then render every card
    python3 marketing/threads/render.py --check  check only

The art in art/ is Nano Banana background only (prompts in art/prompts.md). All text is set
here, and all Arabic is fetched from the corpus and the lesson data, never typed: an image
model invents letters, and a typed quotation is the error this project exists to prevent.
Cards are drawn by headless Chrome at 1080x1350, the 4:5 portrait Threads shows uncropped.
"""
import html, os, re, subprocess, sys, tempfile

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, ROOT)
import lessons, quran, roots, learn_i18n, nasab          # noqa: E402
from campaign import POSTS, URL, TOPIC, LESSONS_DONE, ROOTS_DONE                   # noqa: E402

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
ID = learn_i18n.TR["id"]
LES = {L["n"]: L for L in lessons.LESSONS}
ARABIC = re.compile("[؀-ۿݐ-ݿﭐ-﷿ﹰ-﻿]")
KIND = {"ism": "isim", "fil": "fiil", "harf": "huruf"}
CASE = {"NOM": "rafʿ", "ACC": "naṣb", "GEN": "khafḍ"}
BOOK = {"Ajrumiyya": "Ibn Ājurrūm, al-Ājurrūmiyya", "QatrNada": "Ibn Hishām, Qaṭr al-Nadā",
        "Miftah": "Miftāḥ", "Maqayis": "Ibn Fāris, Maqāyīs al-Lugha",
        "Mufradat": "al-Rāghib al-Iṣfahānī, al-Mufradāt", "Lisan": "Ibn Manẓūr, Lisān al-ʿArab"}
# the site's mk(): a sign named in prose is followed by its shape, drawn on bāʾ
MARK = {"ḍamma": "بُ", "fatḥa": "بَ", "kasra": "بِ", "sukūn": "بْ", "tanwīn": "بٌ", "shadda": "بّ"}

_W = {}
for _s in quran.segments():
    _W.setdefault(_s["loc"][:3], []).append(_s)


class Bad(Exception):
    pass


def segs(ref):
    p = [int(x) for x in ref.split(":")]
    ws = _W.get(tuple(p[:3]))
    if not ws:
        raise Bad(f"no word at {ref}")
    return [ws[p[3] - 1]] if len(p) == 4 else ws


def ar(ref):
    """Arabic for a ref, from the Quranic Arabic Corpus: sura:aya, sura:aya:word, or a segment."""
    p = [int(x) for x in ref.split(":")]
    if len(p) == 2:
        words = [w for (s, a, w) in sorted(_W) if (s, a) == tuple(p)]
        if not words:
            raise Bad(f"no aya {ref}")
        return " ".join("".join(x["ar"] for x in _W[(p[0], p[1], w)]) for w in words)
    return "".join(x["ar"] for x in segs(ref))


def stem(ref):
    return next((s for s in segs(ref) if s["part"] == "stem"), segs(ref)[-1])


def t(en):
    if en not in ID:
        raise Bad(f"no reviewed Indonesian for: {en[:60]}")
    return ID[en]


def note_for(ref, lesson=None):
    """The reviewed Indonesian note the site shows beside this example."""
    order = ([LES[lesson]] if lesson else []) + lessons.LESSONS
    for L in order:
        for st in L["steps"]:
            for ex in st.get("examples", []):
                if ex[0] == ref:
                    return t(ex[2])
    raise Bad(f"no lesson example for {ref}")


def step(n, title):
    st = next((s for s in LES[n]["steps"] if s["title"] == title), None)
    if not st or not st.get("matn"):
        raise Bad(f"lesson {n} has no step with matn titled {title!r}")
    work, phrase = st["matn"]
    loc = nasab.locate(work, phrase)
    if loc is None:
        raise Bad(f"matn not found in {work}: {phrase[:30]}")
    return work, phrase, loc


# ---------------------------------------------------------------------------- checks

def checks():
    err = []
    src = open(os.path.join(HERE, "campaign.py"), encoding="utf-8").read()
    # the author writes as "saya"; and the stiff lesson phrasing reads as generated on Threads
    for pat in (r"\baku\b", r"\b\w+ku\b", r"keempat"):
        for m in re.finditer(pat, src, re.I):
            if m[0].lower() not in ("baku", "buku", "laku", "kuku", "pelaku", "berlaku"):
                err.append(f"campaign.py: {m[0]!r} - write 'saya', in plain Threads Indonesian")
    if ARABIC.search(src):
        err.append("campaign.py contains Arabic letters; fetch them by reference instead")
    for P in POSTS:
        for key in ("caption", "reply"):
            if P.get(key) and len(P[key]) > 500:
                err.append(f"{P['id']}: {key} is {len(P[key])} characters, Threads allows 500")
        for o in P.get("poll", []):
            if len(o) > 25:
                err.append(f"{P['id']}: poll option over 25 characters: {o}")
        for sl in P["slides"]:
            try:
                slide_html(P, sl, 1, 1)
            except Bad as e:
                err.append(f"{P['id']}: {e}")
            if sl["kind"] == "root":
                for r in sl["refs"]:
                    if stem(r).get("root") != sl["root"]:
                        err.append(f"{P['id']}: {r} is not built on {sl['root']}")
            if sl["kind"] == "word":
                case = CASE.get(stem(sl["ref"]).get("case"))
                if case and not any(case in n for n in sl["notes"]):
                    err.append(f"{P['id']}: notes never name the corpus's case, {case}")
    # numbers stated in the copy, re-counted
    if len(lessons.LESSONS) != LESSONS_DONE:
        err.append(f"copy says {LESSONS_DONE} lessons; lessons.py has {len(lessons.LESSONS)}")
    if len(roots.ROOTS) != ROOTS_DONE:
        err.append(f"copy says {ROOTS_DONE} roots; roots.py has {len(roots.ROOTS)}")
    for m in re.finditer(r"(\d+) (pelajaran|akar)\b", src):
        if int(m[1]) != {"pelajaran": LESSONS_DONE, "akar": ROOTS_DONE}[m[2]]:
            err.append(f"campaign.py says {m[0]!r}; set LESSONS_DONE/ROOTS_DONE and recount")
    return err


# ---------------------------------------------------------------------------- drawing

def e(s):
    return html.escape(s, quote=False)


def prose(s):
    """Escape, then follow each sign name with its shape, as the site does."""
    s = e(s)
    return re.sub(r"\b(ḍamma|fatḥa|kasra|sukūn|tanwīn|shadda)\b",
                  lambda m: f'{m[1]} <span class="ar mk">{MARK[m[1]]}</span>', s)


def A(s, cls=""):
    return f'<div class="ar {cls}" dir="rtl" lang="ar">{e(s)}</div>'


CSS = """
@page{size:1080px 1350px;margin:0}
*{box-sizing:border-box}
html,body{margin:0;width:1080px;height:1350px;overflow:hidden}
body{font-family:"Iowan Old Style","Palatino",Georgia,serif;color:var(--ink);
  background:var(--bg) center/cover no-repeat;position:relative;-webkit-font-smoothing:antialiased}
.day{--ink:#1A2620;--ink2:#4F5E56;--gold:#765C21;--rule:rgba(118,92,33,.28)}
.night{--ink:#F2EADB;--ink2:#B9C9BC;--gold:#C9A55F;--rule:rgba(201,165,95,.35)}
.page{position:absolute;inset:0;padding:104px 96px 150px;display:flex;flex-direction:column}
.kick{font:500 30px/1.3 -apple-system,"Helvetica Neue",sans-serif;color:var(--gold);margin:0 0 26px}
h1{font-weight:600;font-size:66px;line-height:1.12;margin:0 0 34px;letter-spacing:-.01em;text-wrap:balance}
p{font-size:44px;line-height:1.5;margin:0 0 26px;text-wrap:pretty}
.ar{font-family:"DecoType Naskh","Geeza Pro",serif;direction:rtl;unicode-bidi:isolate}
.mk{display:inline-block;font-size:1em;height:.9em;line-height:.9em;vertical-align:-.12em;color:var(--gold)}
.foot{position:absolute;left:96px;right:96px;bottom:64px;display:flex;justify-content:space-between;
  align-items:baseline;font:400 26px -apple-system,"Helvetica Neue",sans-serif;color:var(--ink2)}
.foot .brand{display:flex;gap:14px;align-items:baseline}
.foot .brand .ar{font-size:64px;color:var(--gold);line-height:1}
.hook{font-size:84px;line-height:1.9;color:var(--gold);text-align:right;margin:0 0 10px}
.items{display:flex;flex-direction:column;gap:22px;margin-top:6px}
.item{border-top:2px solid var(--rule);padding-top:12px}
.item .ar{font-size:var(--s,150px);line-height:1.55;text-align:right}
.item p{font-size:38px;margin:4px 0 0}
.quote .ar{font-size:86px;line-height:2;text-align:right;color:var(--ink);
  border-right:5px solid var(--gold);padding-right:34px;margin:6px 0 26px}
.src{font:400 27px/1.4 -apple-system,"Helvetica Neue",sans-serif;color:var(--ink2);margin:0 0 30px}
.tr{font-style:italic}
ul{list-style:none;padding:0;margin:0}
li{font-size:43px;line-height:1.45;margin:0 0 30px;padding-left:44px;position:relative;text-wrap:pretty}
li:before{content:"";position:absolute;left:4px;top:.5em;width:13px;height:13px;background:var(--gold);transform:rotate(45deg)}
.cover .page{justify-content:flex-end}
.cover .big{font-size:200px;line-height:1.6;color:var(--gold);text-align:right;margin-bottom:10px}
.cover h1{font-size:76px}
.cover .sub{font:400 32px/1.4 -apple-system,"Helvetica Neue",sans-serif;color:var(--ink2);margin:0}
.pen .page{justify-content:flex-start}
.pen{--ink:#F6EEDC;--ink2:#E4D6B8;--gold:#E2C27C}
.pen .veil{position:absolute;inset:0;background:linear-gradient(#1d140cdd 0%,#1d140cb0 46%,#1d140c00 70%)}
.pen .big{font-size:120px;line-height:1.9;text-align:right;color:var(--gold);margin:0 0 6px}
.dawn{--ink:#FBF4E4;--ink2:#E6E9DC;--gold:#F1D79A}
.dawn .veil{position:absolute;inset:0;background:linear-gradient(#08301fcc 0%,#08301f99 50%,#08301f22 80%)}
.url{font:600 44px/1.3 -apple-system,"Helvetica Neue",sans-serif;color:var(--gold);margin:16px 0 0}
.word .big{font-size:180px;line-height:1.25;text-align:center;color:var(--ink);margin:0}
.word .ref{text-align:center;font:400 28px -apple-system,sans-serif;color:var(--ink2);margin:52px 0 30px}
.parts{display:flex;flex-direction:row-reverse;justify-content:center;gap:28px;margin:0 0 34px}
.part{border:2px solid var(--rule);border-radius:14px;padding:6px 26px 14px;text-align:center;min-width:180px}
.part .ar{font-size:84px;line-height:1.4}
.part .l{font:500 27px -apple-system,sans-serif;color:var(--gold)}
.facts{display:grid;grid-template-columns:auto 1fr;gap:6px 28px;font-size:38px;line-height:1.5;margin:0 0 30px;align-items:baseline}
.facts .ar{font-size:84px;line-height:1.2;text-align:left;direction:rtl;display:inline-block}
.facts .k{font:500 27px/1.6 -apple-system,sans-serif;color:var(--ink2)}
.root .letters{font-size:230px;line-height:1.3;color:var(--gold);text-align:center;margin:10px 0 0;word-spacing:.25em}
.kin{text-align:center;font-size:44px;font-style:italic;margin:0 0 34px}
.root .items{gap:14px}
.root .item{display:flex;justify-content:space-between;align-items:center;padding-top:10px}
.root .item .ar{font-size:var(--s);line-height:1.35}
.root .item p{font:400 30px -apple-system,sans-serif;color:var(--ink2)}
.count{font:400 29px/1.4 -apple-system,sans-serif;color:var(--ink2);margin-top:24px}
.answer .big{font-size:230px;line-height:1.6;text-align:center;color:var(--gold);margin:6px 0 8px}
.verdict{font-size:76px;font-weight:600;margin:0 0 30px}
.mid .page{justify-content:center}
h1 .ar{font-size:1.5em;font-weight:400;color:var(--gold)}
"""

# Content that runs into the footer paints a red square at the corner; render() fails on it.
GUARD = ("<script>const p=document.querySelector('.page');const last=[...p.children].pop();"
         "if(last&&last.getBoundingClientRect().bottom>1350-118||p.scrollWidth>1080){"
         "const d=document.createElement('div');d.style.cssText='position:fixed;left:0;top:0;"
         "width:24px;height:24px;background:#f00;z-index:9';document.body.append(d)}</script>")

SIZE = {1: 170, 2: 140, 3: 104, 4: 84, 5: 76}   # Arabic size by how many examples share a card

PLATE = {"paper": "paper-day.jpg", "night": "night.jpg", "girih": "girih.jpg",
         "pen": "pen.jpg", "dawn": "dawn.jpg"}
THEME = {"paper": "day", "girih": "day", "night": "night", "pen": "night pen", "dawn": "night dawn"}


def page(plate, body, i, n, extra=""):
    bg = "file://" + os.path.join(HERE, "art", PLATE[plate])
    veil = '<div class="veil"></div>' if plate in ("pen", "dawn") else ""
    count = f"{i}/{n}" if n > 1 else ""
    return (f'<!doctype html><html lang="id"><meta charset="utf-8"><style>{CSS}</style>'
            f'<body class="{THEME[plate]} {extra}" style="--bg:url(\'{bg}\')">{veil}'
            f'<div class="page">{body}</div>'
            f'<div class="foot"><span class="brand">{A("وصل")}<span>wasl.hensap.id/learn</span></span>'
            f'<span>{count}</span></div>{GUARD}</body></html>')


def kick(s):
    return f'<div class="kick">{e(s)}</div>' if s else ""


def slide_html(P, sl, i, n):
    k = sl["kind"]
    L = LES.get(sl.get("lesson") or P.get("lesson"))
    if k == "cover" and L:
        b = (kick(f"Catatan pelajaran {L['n']}") + A(L["title_ar"], "big")
             + f'<h1>{e(t(L["title_en"]))}</h1><p class="sub">dari {e(BOOK[L["book"]])}</p>')
        return page(sl["plate"], b, i, n, "cover")
    if k == "cover":
        b = kick(sl["kicker"]) + A(ar(sl["ar"]), "big") + f'<h1>{e(sl["title"])}</h1><p class="sub">{e(sl["sub"])}</p>'
        return page(sl["plate"], b, i, n, "cover")
    if k == "text":
        body = t(L[sl["field"]]) if sl.get("field") else sl["body"]
        head = f'<h1>{e(sl["heading"])}</h1>' if sl.get("heading") else ""
        # the girih rosette sits top right, where a centred two-line heading lands
        return page("night" if P.get("plate") == "night" else "paper",
                    kick(sl["kicker"]) + head + f"<p>{prose(body)}</p>", i, n, "mid")
    if k == "ex":
        items = "".join(f'<div class="item" style="--s:{SIZE[len(sl["items"])]}px">{A(ar(r))}'
                        f'<p>{prose(nt or note_for(r, sl.get("lesson")))}</p></div>' for r, nt in sl["items"])
        return page("paper", kick(sl["kicker"]) + f'<h1>{e(sl["heading"])}</h1><div class="items">{items}</div>', i, n)
    if k == "quote":
        work, phrase, loc = step(sl["lesson"], sl["step"])
        b = (kick(sl["kicker"]) + f'<h1>{e(sl["heading"])}</h1><div class="quote">{A(phrase)}</div>'
             + f'<div class="src">{e(BOOK[work])}, jilid {loc[0]}, halaman {loc[1]}</div>'
             + f'<p class="tr">{prose(sl["note"])}</p>')
        return page("paper", b, i, n, "mid")
    if k == "recap":
        lis = "".join(f"<li>{prose(x)}</li>" for x in sl.get("lines") or [t(r) for r in L["recap"]])
        return page("night", kick(f"Pelajaran {L['n']}") + f"<h1>Ringkasnya</h1><ul>{lis}</ul>", i, n, "mid")
    if k == "cta":
        b = f'<h1>{e(sl["heading"])}</h1><p>{prose(sl["body"])}</p><div class="url">{e(URL)}</div>'
        return page("dawn", b, i, n)
    if k == "word":
        ref, ws = sl["ref"], segs(sl["ref"])
        st = stem(ref)
        parts = "".join(f'<div class="part">{A(s["ar"])}<div class="l">{KIND[s["kind"]]}</div></div>'
                        for s in ws if s["tag"] != "DET")
        facts = [("Akar", A(quran.root_ar(st["root"]))) if st.get("root") else None,
                 ("Keadaan", e(CASE[st["case"]])) if st.get("case") else None,
                 ("Muncul", f'{len(quran.occurrences(st["root"]))} kata dari akar ini di Al-Qur\'an')
                 if st.get("root") else None]
        fx = "".join(f'<div class="k">{a}</div><div>{b}</div>' for a, b in filter(None, facts))
        notes = "".join(f"<li>{prose(x)}</li>" for x in sl["notes"])
        b = (kick("Kata dari al-Fātiḥa") + A(ar(ref), "big")
             + f'<div class="ref">QS {":".join(ref.split(":")[:2])}, kata ke-{ref.split(":")[2]}</div>'
             + (f'<div class="parts">{parts}</div>' if parts.count('class="part"') > 1 else "")
             + f'<div class="facts">{fx}</div><ul>{notes}</ul>')
        return page("paper", b, i, n, "word")
    if k == "root":
        r = sl["root"]
        occ = quran.occurrences(r)
        items = "".join(f'<div class="item" style="--s:{SIZE[len(sl["refs"]) + 1] - 20}px"><p>QS {":".join(x.split(":")[:2])}</p>{A(ar(x))}</div>'
                        for x in sl["refs"])
        b = (kick("Satu akar, banyak kata") + A(quran.root_ar(r), "letters")
             + f'<div class="kin">{e(", ".join(sl["kin"]))}</div>'
             + f'<div class="items">{items}</div>'
             + f'<div class="count">{len(occ)} kata di Al-Qur\'an dibangun dari akar ini, '
               f'menurut Quranic Arabic Corpus.</div>')
        return page("paper", b, i, n, "root")
    if k == "dict":
        r, w = sl["root"], sl["work"]
        ent = roots.entry(w, roots.pins(r)[w])
        if ent is None:
            raise Bad(f"no {w} entry pinned for {r}")
        b = (kick("Kata kamusnya") + f'<h1>Akar <span class="ar">{e(quran.root_ar(r))}</span></h1>'
             + f'<div class="quote">{A(ent.q)}</div>'
             + f'<div class="src">{e(BOOK[w])}, jilid {ent.vol}, halaman {ent.page}</div>'
             + f'<p class="tr">{prose(sl["tr"])}</p><div class="src">Terjemahan bebas dari saya.</div>')
        return page("paper", b, i, n, "mid")
    if k == "answer":
        notes = "".join(f"<li>{prose(x)}</li>" for x in sl["body"])
        b = (kick("Jawaban") + A(ar(sl["ref"]), "big") + f'<div class="verdict">{e(sl["answer"])}</div><ul>{notes}</ul>')
        return page("night", b, i, n, "answer mid")
    if k == "answer2":
        items = "".join(f'<div class="item" style="--s:{SIZE[len(sl["refs"]) + 1]}px">{A(ar(r))}'
                        f'<p>{prose(nt or note_for(r, ls[0] if ls else sl.get("lesson")))}</p></div>'
                        for r, nt, *ls in sl["refs"])
        b = kick("Jawaban") + f'<div class="verdict">{e(sl["answer"])}</div><div class="items">{items}</div>'
        return page("night", b, i, n, "answer mid")
    raise Bad(f"unknown slide kind {k}")


def alt(h):
    """Alt text: the card's words, tags stripped."""
    h = h.split('<div class="page">', 1)[1].split('<div class="foot">', 1)[0]
    s = re.sub(r"<[^>]+>", " ", h)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def render():
    out = os.path.join(HERE, "out")
    md = ["# Wasl Learn di Threads: kenapa dan bagaimana", "",
          f"Topik untuk setiap post: **{TOPIC}**. Gambar ada di `out/<id>/`, urut sesuai nomornya.",
          "Dibuat oleh `render.py` dari `campaign.py`; jangan edit file ini dengan tangan.", ""]
    tmp, bad = tempfile.mkdtemp(), []
    for P in POSTS:
        d = os.path.join(out, P["id"])
        os.makedirs(d, exist_ok=True)
        for f in os.listdir(d):
            os.remove(os.path.join(d, f))
        md += [f"## Minggu {P['week']}, {P['day']}: {P['series']}", "", f"`{P['id']}`", "",
               "**Caption** " + f"({len(P['caption'])}/500)", "", "```text", P["caption"].strip(), "```", ""]
        if P.get("poll"):
            md += ["**Poll** (pakai fitur poll Threads): " + " / ".join(P["poll"]), ""]
        if P.get("reply"):
            md += [f"**Balasan besok** ({len(P['reply'])}/500), lampirkan gambar jawaban:", "",
                   "```text", P["reply"].strip(), "```", ""]
        n = len(P["slides"])
        md.append("**Gambar dan alt text**")
        md.append("")
        for i, sl in enumerate(P["slides"], 1):
            h = slide_html(P, sl, i, n)
            src = os.path.join(tmp, f"{P['id']}-{i}.html")
            open(src, "w", encoding="utf-8").write(h)
            png = os.path.join(d, f"{i:02d}.png")
            for _ in range(3):   # headless Chrome now and then paints short, leaving white rows
                subprocess.run([CHROME, "--headless=new", "--hide-scrollbars", "--disable-gpu",
                              "--allow-file-access-from-files", "--force-device-scale-factor=1",
                              "--window-size=1080,1350", "--virtual-time-budget=1500",
                              f"--screenshot={png}", "file://" + src],
                             check=True, capture_output=True)
                im = Image.open(png).convert("RGB")
                if im.getpixel((540, 1349)) != (255, 255, 255):
                    break
            else:
                bad.append(f"{P['id']} card {i} (blank strip)")
            if im.getpixel((6, 6)) == (255, 0, 0):
                bad.append(f"{P['id']} card {i}")
            im.save(png[:-4] + ".jpg", quality=90, optimize=True)   # PNG of paper grain: 1.7 MB a card
            os.remove(png)
            md.append(f"{i}. `out/{P['id']}/{i:02d}.jpg`{' (untuk balasan)' if P.get('reply') else ''}: {alt(h)}")
        md.append("")
        print("rendered", P["id"], n)
    open(os.path.join(HERE, "posts.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    if bad:
        sys.exit("FAIL content overflows the card: " + ", ".join(bad))


if __name__ == "__main__":
    errs = checks()
    for x in errs:
        print("FAIL", x)
    if errs:
        sys.exit(1)
    print(f"ok - {len(POSTS)} posts, {sum(len(P['slides']) for P in POSTS)} cards, every Arabic string fetched")
    if "--check" not in sys.argv:
        render()
