"""Makes the printable alphabet: public/downloads/print/hewrami-alphabet-<language>-<size>.pdf
Run it after changing a letter, word, picture or translation: python3 scripts/print.py
Needs Node, Python Playwright with Chromium. A4, A5 and ISO B4 have the same shape, so one design is scaled."""
import json, pathlib, re, subprocess
from html import escape
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "public/downloads/print"
SIZES = {"a4": (210, 297), "a5": (148, 210), "b4": (250, 353)}
TITLE = {"hac": "hewrami", "en": "The Hawrami alphabet", "ckb": "ئەلفوبێی هەورامی", "fa": "الفبای هورامی", "ar": "الأبجدية الهورامية"}
SUB = {"hac": "elfbay latini pey hewrami", "en": "38 letters, no capitals", "ckb": "٣٨ پیت، پیتی گەورە نییە", "fa": "۳۸ حرف، بدون حرف بزرگ", "ar": "38 حرفًا، بلا حروف كبيرة"}

data = json.loads(subprocess.run(["node", "--input-type=module", "-e", f"""
const a = await import("{(ROOT / 'src/alphabet.ts').as_uri()}"), r = await import("{(ROOT / 'src/layout-rows.ts').as_uri()}");
console.log(JSON.stringify({{ letters: a.alphabet.map((l) => ({{ ...l, slug: a.slug(l.word), vowel: a.vowels.has(l.letter) }})), special: r.special }}))"""],
    capture_output=True, text=True, check=True).stdout)
uri = lambda p: (ROOT / p).as_uri()
fonts = "".join(f'@font-face{{font-family:H;font-weight:{w};src:url({uri(f"src/fonts/hewrami-poppins-{k}-{w}.woff2")});unicode-range:{r}}}'
    for w in (400, 500, 600, 700) for k, r in (("latin", "U+0000-00FF,U+02C6"), ("latin-ext", "U+0100-02BA")))
fonts += f'@font-face{{font-family:S;font-weight:700;src:url({uri("node_modules/@fontsource/scheherazade-new/files/scheherazade-new-arabic-700-normal.woff2")})}}'
fonts += f'@font-face{{font-family:V;font-weight:100 900;src:url({uri("node_modules/@fontsource-variable/vazirmatn/files/vazirmatn-arabic-wght-normal.woff2")});unicode-range:U+0600-06FF,U+200C-200F,U+FB50-FEFC}}'
fonts += "".join(f'@font-face{{font-family:I;src:url({uri(f"node_modules/@fontsource/andika/files/andika-{k}-400-normal.woff2")});unicode-range:{r}}}'
    for k, r in (("latin", "U+0000-00FF"), ("latin-ext", "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF"), ("extra", "U+030A-0320")))
CSS = """
*{box-sizing:border-box;margin:0;padding:0}html{-webkit-print-color-adjust:exact}
body{width:210mm;height:297mm;font-family:H,V,sans-serif;color:#10263a;background:#fff;overflow:hidden}
.sheet{width:210mm;height:297mm;padding:9mm;display:flex;flex-direction:column;gap:3mm}
header{position:relative;height:41mm;background:#4fb9f2;overflow:hidden;flex:none}
header img{position:absolute;left:0;top:2.5mm;width:100%;height:38.6mm;object-fit:cover;object-position:0 0}
header svg{position:absolute;width:27mm;height:27mm;left:113mm;top:4mm;fill:#febd11}
h1{position:absolute;left:6mm;top:4mm;font-size:25.5pt;font-weight:600;letter-spacing:-.035em;line-height:1.15}
[dir=rtl] h1{letter-spacing:0;font-weight:800;font-size:25pt}
header p{position:absolute;left:6.5mm;top:17mm;font-size:10.5pt;font-weight:500}
main{flex:1;display:grid;grid-template-columns:repeat(6,1fr);grid-template-rows:repeat(7,1fr);gap:1.8mm;direction:ltr;min-height:0}
.c{border:.25mm solid #b9c9d2;display:flex;flex-direction:column;min-height:0;overflow:hidden}
.t{display:flex;justify-content:space-between;align-items:center;padding:0 2mm 0 2.2mm;height:12.8mm;flex:none;background:#a6dcfa}.v .t{background:#ffdd6e}
.t b{font-size:27pt;font-weight:600;line-height:1}.t img{width:10.8mm;height:10.8mm;object-fit:contain}
.b{flex:1;display:flex;flex-direction:column;justify-content:center;padding:0 2.2mm .6mm}
.w{display:flex;justify-content:space-between;align-items:baseline;gap:1mm;line-height:1.15;white-space:nowrap}
.w b{font-size:12pt;font-weight:600}.w.l{gap:.5mm;margin-inline:-.6mm}.w.l b{font-size:10.4pt}.w b i,.p i{font-style:normal;color:#0b7a43}.w span{font:700 14pt/1 S}.w.l span{font-size:11.6pt}
.p{display:flex;justify-content:space-between;align-items:center;font:8.8pt/1.2 I;color:#3c5060;height:4.6mm;margin-top:.5mm}.p span{font:700 12pt/4.6mm S;color:#10263a}
.g{font-size:9pt;line-height:1.2;margin-top:.5mm}.g.r{direction:rtl;font-family:V;text-align:right;line-height:1.35}.g.l{font-size:7.4pt;line-height:1.1;margin-top:1.1mm}.g.r.l{font-size:7.6pt;line-height:1.2}
.k{grid-column:span 4;background:#0f4a2c;color:#fff;padding:3mm 4mm;display:flex;flex-direction:column;justify-content:center;gap:2mm}
.k h2{font-size:12.5pt;font-weight:600;line-height:1.3}.k div{display:grid;grid-template-columns:repeat(6,1fr);gap:1.6mm 2mm;direction:ltr}
.k span{font-size:12pt;white-space:nowrap}.k span b{color:#ffd02e;font-weight:600;font-size:14.5pt}
footer{display:flex;justify-content:space-between;align-items:baseline;font-size:7.6pt;color:#3c5060;flex:none;height:4mm}footer b{font-size:10.5pt;font-weight:600;color:#10263a}
"""
sun = re.search(r'<path d="([^"]+)" /><circle', (ROOT / "src/components/Voice.astro").read_text())[1]
mark = lambda word, letter: escape(word).replace(letter, f"<i>{letter}</i>", 1)

def card(l, lang, t):
    gloss = "" if lang == "hac" else f'<p class="g{" r" if lang != "en" else ""}{" l" if len(l["gloss"][lang]) > 14 else ""}">{escape(l["gloss"][lang])}</p>'
    return f'''<div class="c{" v" if l["vowel"] else ""}"><div class="t"><b>{l["letter"]}</b><img src="{uri(f"public/images/words/{l['slug']}.svg")}"></div>
<div class="b"><p class="w{" l" if len(l["word"] + l["script"]) > 10 else ""}"><b>{mark(l["word"], l["letter"])}</b><span>{l["script"]}</span></p><p class="p">/{escape(l["ipa"])}/ <span>{l["arabic"] or ""}</span></p>{gloss}</div></div>'''

def page(lang):
    t = json.loads((ROOT / f"src/i18n/{lang}.json").read_text())
    rtl = lang in ("ckb", "fa", "ar")
    pairs = "".join(f"<span>{a}{a} → <b>{b}</b></span>" for a, b in data["special"].items())
    return f'''<!doctype html><html lang="{lang}" dir="{"rtl" if rtl else "ltr"}"><meta charset="utf-8"><title>{TITLE[lang]}</title><style>{fonts}{CSS}</style>
<body><div class="sheet"><header><svg viewBox="-100 -100 200 200"><path d="{sun}"/><circle r="59"/></svg><img src="{uri("public/images/mountains.svg")}"><h1>{TITLE[lang]}</h1><p>{SUB[lang]}</p></header>
<main>{"".join(card(l, lang, t) for l in data["letters"])}<div class="k" dir="{"rtl" if rtl else "ltr"}"><h2>{t["pairsTitle"]}</h2><div>{pairs}</div></div></main>
<footer dir="ltr"><b>hawrami.org</b></footer></div></body></html>'''

OUT.mkdir(parents=True, exist_ok=True)
tmp = ROOT / ".print.html"
with sync_playwright() as p:
    b = p.chromium.launch()
    for lang in TITLE:
        tmp.write_text(page(lang), encoding="utf8")
        g = b.new_page(viewport={"width": 794, "height": 1123})
        g.goto(tmp.as_uri()); g.evaluate("document.fonts.ready")
        over = g.evaluate("""()=>{const o=[];for(const c of document.querySelectorAll('.b,.w,.k,.p,.t'))if(c.scrollWidth>c.clientWidth+1)o.push('wide '+c.innerText);for(const c of document.querySelectorAll('.b')){const q=c.getBoundingClientRect(),k=c.children,a=k[0].getBoundingClientRect(),z=k[k.length-1].getBoundingClientRect();if(a.top<q.top-1||z.bottom>q.bottom)o.push('tall '+c.innerText)}
return o}""")
        if over: print(lang, "too big:", over)
        g.screenshot(path=str(OUT / f"{lang}.jpg"), type="jpeg", quality=80)
        for size, (w, h) in SIZES.items():
            g.pdf(path=str(OUT / f"hewrami-alphabet-{lang}-{size}.pdf"), width=f"{w}mm", height=f"{h}mm", scale=min(w / 210, h / 297), print_background=True, page_ranges="1")
        g.close()
    b.close()
tmp.unlink()
# scripts/check.mjs compares this with the alphabet, so an old sheet is noticed.
(OUT / "made-from.json").write_text(json.dumps({l["letter"]: "|".join([l["word"], l["script"], l["ipa"], l["arabic"], *l["gloss"].values()]) for l in data["letters"]}, ensure_ascii=False, indent=1), encoding="utf8")
