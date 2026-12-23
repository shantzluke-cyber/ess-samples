"""Sample-site template for Easy Service Sites. Usage: from site import build; build(dict(...))"""
import html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = "https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;600;700&family=Fraunces:wght@500;700&family=Inter:wght@400;500;600&display=swap"


def esc(s):
    return html.escape(s, quote=True)


def build(b):
    dark, light, accent = b["colors"]
    tel = "tel:" + "".join(c for c in b["phone"] if c.isdigit())
    maps = "https://www.google.com/maps/search/?api=1&query=" + b["addr"].replace(" ", "+")
    book = b.get("book_url") or tel
    ext = ' target="_blank" rel="noopener"' if b.get("book_url") else ""
    img = f"../img/{b['imgdir']}/"
    schema = {"@context": "https://schema.org", "@type": b["type"], "name": b["name"], "telephone": b["phone"],
              "address": {"@type": "PostalAddress", "streetAddress": b["addr"].split(",")[0],
                          "addressLocality": b["town"], "addressRegion": "ON", "addressCountry": "CA"}}
    if b.get("email"):
        schema["email"] = b["email"]

    prices = ""
    if b.get("prices"):
        rows = "".join(f'<li><span>{esc(n)}</span><span class="dots"></span><b>{esc(p)}</b></li>' for n, p in b["prices"])
        prices = f'''<section id="prices"><div class="wrap narrow"><h2>{esc(b.get("prices_h","Services & prices"))}</h2>
<ul class="prices">{rows}</ul><p class="muted">{esc(b.get("prices_note",""))}</p>
<p><a class="btn" href="{book}"{ext}>{esc(b["cta"])}</a></p></div></section>'''

    cards = "".join(f'<div class="card"><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for t, d in b["services"])
    gallery = "".join(f'<figure><img src="{img}{f}" alt="{esc(c)}" ><figcaption>{esc(c)}</figcaption></figure>'
                      for f, c in b["gallery"])
    ba = ""
    if b.get("ba"):
        bf, af, cap = b["ba"]
        ba = f'''<section class="alt"><div class="wrap narrow"><h2>{esc(b.get("ba_h","Before & after"))}</h2><p class="muted">Drag the slider to compare.</p>
<div class="ba" style="--p:50%"><img src="{img}{af}" alt="After"><img class="b4" src="{img}{bf}" alt="Before"><span class="lb l">Before</span><span class="lb r">After</span>
<input type="range" min="0" max="100" value="50" oninput="this.parentNode.style.setProperty('--p',this.value+'%')" aria-label="Before and after slider"></div>
<p class="muted" style="margin-top:10px">{esc(cap)}</p></div></section>'''
    email = f'<p><a href="mailto:{b["email"]}">{esc(b["email"])}</a></p>' if b.get("email") else ""
    logo = f'<img src="{img}{b["logo"]}" alt="{esc(b["name"])} logo">' if b.get("logo") else f'<span style="font-family:{b["font"]};font-size:26px;font-weight:700;color:var(--dark)">{esc(b["name"])}</span>'

    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>{esc(b['name'])} | {esc(b['town'])}, Ontario</title>
<meta name="description" content="{esc(b['tag'])}. {esc(b['sub'])}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="{FONTS}" rel="stylesheet">
<script type="application/ld+json">{json.dumps(schema)}</script>
<style>
:root{{--dark:{dark};--light:{light};--accent:{accent}}}
*{{box-sizing:border-box}}body{{margin:0;font-family:Inter,system-ui,sans-serif;color:#2a2a2a;background:#fff;line-height:1.6}}
h1,h2,h3{{font-family:{b['font']};line-height:1.15;margin:0 0 .5em;color:var(--dark)}}
a{{color:var(--accent)}}
.preview{{background:#111;color:#fff;font-size:14px;text-align:center;padding:9px 16px}}.preview b{{color:#ffd77a}}
header{{display:flex;justify-content:space-between;align-items:center;padding:10px 5vw;background:#fff;position:sticky;top:0;z-index:5;box-shadow:0 1px 0 #eee;gap:12px}}
header .brand img{{height:58px;display:block}}header .brand{{text-decoration:none}}
nav{{display:flex;align-items:center;gap:22px}}nav a{{text-decoration:none;font-weight:500;font-size:15px;color:var(--dark)}}
.btn{{display:inline-block;background:var(--accent);color:#fff!important;padding:13px 26px;border-radius:40px;text-decoration:none;font-weight:600}}
.btn.ghost{{background:transparent;border:2px solid #fff}}
.hero{{min-height:80vh;display:flex;align-items:center;padding:60px 5vw;color:#fff;background:linear-gradient(90deg,rgba(25,18,30,.78) 0%,rgba(25,18,30,.45) 45%,rgba(0,0,0,.05) 80%),url({img}{b['hero']}) {b.get('hero_pos','center')}/cover}}
.hero h1{{color:#fff;font-size:clamp(34px,5vw,60px);max-width:680px}}
.hero p{{font-size:19px;max-width:560px;margin:0 0 28px}}
.btns{{display:flex;gap:12px;flex-wrap:wrap}}
.badge{{display:inline-block;background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.4);padding:6px 14px;border-radius:30px;font-size:14px;margin-bottom:18px}}
section{{padding:80px 5vw}}
.wrap{{max-width:1150px;margin:auto}}.narrow{{max-width:760px}}
.about{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:48px;align-items:center;max-width:1150px;margin:auto}}
.about img{{width:100%;border-radius:18px;aspect-ratio:4/5;object-fit:cover}}
h2{{font-size:clamp(28px,3.4vw,42px)}}
.alt{{background:var(--light)}}
.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:20px;margin-top:28px}}
.card{{background:#fff;border-radius:16px;padding:26px;border-top:4px solid var(--accent)}}.card p{{margin:0;color:#555}}
.prices{{list-style:none;padding:0;margin:24px 0}}.prices li{{display:flex;align-items:baseline;gap:10px;padding:9px 0;font-size:17px}}
.dots{{flex:1;border-bottom:1px dotted #bbb;transform:translateY(-4px)}}
.muted{{color:#777;font-size:14px}}.ba{{position:relative;border-radius:16px;overflow:hidden;aspect-ratio:3/4;max-width:520px}}.ba img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}.ba .b4{{clip-path:inset(0 calc(100% - var(--p)) 0 0)}}.ba input{{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:ew-resize;margin:0}}.ba::after{{content:'';position:absolute;top:0;bottom:0;left:var(--p);width:3px;background:#fff;box-shadow:0 0 8px rgba(0,0,0,.4);pointer-events:none}}.lb{{position:absolute;top:12px;background:rgba(0,0,0,.6);color:#fff;font-size:13px;padding:4px 10px;border-radius:20px;pointer-events:none}}.lb.l{{left:12px}}.lb.r{{right:12px}}
.gallery{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px;margin-top:28px}}
.gallery figure{{margin:0}}.gallery img{{width:100%;aspect-ratio:1;object-fit:cover;border-radius:14px;display:block}}
.gallery figcaption{{font-size:14px;color:#666;margin-top:6px}}
.visit{{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:40px;max-width:1150px;margin:auto}}
.owner{{background:#fffbea;border:1px dashed #e0c25a;border-radius:12px;padding:18px 20px;font-size:15px;color:#5a4a10}}
footer{{background:var(--dark);color:#fff;padding:40px 5vw;text-align:center}}footer a{{color:#fff}}
.small{{font-size:13px;opacity:.75;margin-top:14px}}
@media(max-width:700px){{nav a:not(.btn){{display:none}}header .brand img{{height:46px}}.hero{{min-height:70vh;background-position:{b.get('hero_pos_m','center')}}}}}
</style></head><body>
<div class="preview">This is a <b>free preview</b> built for {esc(b['name'])} by Easy Service Sites. It isn't public or listed on Google.</div>
<header><a class="brand" href="#">{logo}</a>
<nav><a href="#about">About</a>{('<a href="#prices">'+("Menu" if b["type"]=="CafeOrCoffeeShop" else "Prices")+'</a>') if b.get("prices") else ""}<a href="#work">Work</a><a href="#visit">Visit</a><a class="btn" style="padding:9px 18px" href="{book}"{ext}>{esc(b['cta'])}</a></nav></header>
<div class="hero"><div><span class="badge">{esc(b['badge'])}</span>
<h1>{esc(b['tag'])}</h1><p>{esc(b['sub'])}</p>
<div class="btns"><a class="btn" href="{book}"{ext}>{esc(b['cta'])}</a>{(f'<a class="btn ghost" href="{tel}">{esc(b.get("call_label","Call or text"))} {esc(b["phone"])}</a>') if b["phone"] else ""}</div></div></div>
<section id="about"><div class="about"><div><h2>{esc(b['about_h'])}</h2>{''.join(f'<p>{esc(p)}</p>' for p in b['about'])}
<div class="cards" style="grid-template-columns:1fr 1fr">{cards}</div></div><img src="{img}{b['about_img']}" alt="{esc(b['name'])} client"></div></section>
<div class="alt">{prices}</div>{ba}
<section id="work"><div class="wrap"><h2>{esc(b.get('gallery_h','Recent work'))}</h2><div class="gallery">{gallery}</div></div></section>
<section id="visit" class="alt"><div class="visit"><div><h2>Visit</h2>
<h3>Address</h3><p>{esc(b['addr'])}<br><a href="{maps}" target="_blank" rel="noopener">Open in Google Maps</a></p>
{(f'<h3>Contact</h3><p><a href="{tel}">{esc(b["phone"])}</a></p>') if b["phone"] else ""}{email}
<p><a class="btn" href="{book}"{ext}>{esc(b['cta'])}</a></p></div>
<div><h3>Hours</h3><div class="owner"><b>For the owner:</b> {esc(b['note'])}</div></div></div></section>
<footer><p style="font-family:{b['font']};font-size:22px">{esc(b['name'])}</p><p>{esc(b['addr'])}{(' · <a href="'+tel+'">'+esc(b['phone'])+'</a>') if b['phone'] else ''}</p>
<p class="small">Preview site by Easy Service Sites, built from your public Facebook, Google and booking info. {b.get("photo_note","Photos are from your page, touched up, and anything can be changed.")}</p></footer>
</body></html>"""
    out = os.path.join(ROOT, b["slug"])
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "index.html"), "w").write(page)
    return out
