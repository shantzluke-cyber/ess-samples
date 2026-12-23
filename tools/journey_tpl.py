"""Customer-journey landing page, same look as the Roman & Co. page."""
import html, os, re
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAL = "https://calendar.google.com/calendar/appointments/schedules/AcZssZ07-BcxsUnWzxXQmMcdvmTU-fGP2FWLJDj1BZrCxLLNlr27MoTlc5t7lwv6nKc-3pPoggS1O6xO"
MONTHLY = "https://buy.stripe.com/bJe28r912fdvc0p3XbfMA00"
YEARLY = "https://buy.stripe.com/14A4gz6SU9Tb9ShdxLfMA01"


def e(s):
    return html.escape(s, quote=True)


def head(title):
    src = open(os.path.join(ROOT, "roman-co-pet-spa/start/index.html")).read()
    h = src[:src.index("<body>")]
    return re.sub(r"<title>.*?</title>", f"<title>{e(title)}</title>", h)


def build(j):
    jd = f"../../journey/{j['jdir']}/"
    frames = ""
    for i, (img, alt, cls, cap) in enumerate(j["frames"], 1):
        last = i == len(j["frames"])
        href = "../" if last else jd + img
        frames += (f'\n <div class="frame{" goodf" if last else ""}"><a class="shot" href="{href}" target="_blank">'
                   f'<img src="{jd}{img}" alt="{e(alt)}"></a>\n  <p class="cap {cls}"><span class="num">{i}</span><span>{cap}</span></p></div>')
    doms = "".join(f'<div class="dom">{e(d)}</div>' for d in j["domains"])
    faq_extra = "".join(f"<details><summary>{e(q)}</summary><p>{a}</p></details>" for q, a in j.get("faq", []))
    biz = e(j["biz"])
    body = f"""<body>
<div class="top"><span class="dot"></span>Easy Service Sites</div>
<main>
<div class="hero">
 <div>
  <p class="kicker">Hi {e(j['first'])}</p>
  <h1 class="hi">We built {biz} a website. Here it is.</h1>
  <p class="lead" style="margin-top:0">{j['lead']}</p>
  <div class="pills"><span class="pill">&#10003; Already built</span><span class="pill">&#10003; $0 build fee</span><span class="pill">&#10003; $99/month, cancel anytime</span></div>
  <div class="row"><a class="btn big" href="../" target="_blank" rel="noopener">See your website &rarr;</a><a class="btn ghost" href="{CAL}" target="_blank" rel="noopener">Book a quick call</a></div>
 </div>
 <a class="phone" href="../" target="_blank" rel="noopener"><img src="{jd}{j['frames'][-1][0]}" alt="{biz} sample website on a phone"></a>
</div>

<section class="journey">
<h2>{biz}{"'" if j['biz'].endswith('s') else "'s"} customer journey: what a new customer sees today</h2>
<p class="searched">{e(j['searched'])} Tap any picture to see it full size.</p>
<p class="hint" style="margin-top:-8px">Swipe or scroll sideways &rarr;</p>
<div class="frames">{frames}
</div>
</section>

<div class="box"><h2>What you get</h2>
<div class="grid2">
 <div class="plan"><div class="amt">$99<small>/month</small></div><p class="muted">Cancel anytime. No contract.</p><a class="btn" href="{MONTHLY}" target="_blank" rel="noopener">Go live monthly</a></div>
 <div class="plan best"><div class="amt">$990<small>/year</small></div><p class="muted">Two months free ($82.50/month)</p><a class="btn" href="{YEARLY}" target="_blank" rel="noopener">Go live yearly</a></div>
</div>
<ul style="margin:18px 0 0;padding-left:20px">
 <li>Your website, already built, live on your own web address</li>
 {''.join(f'<li>{x}</li>' for x in j.get('extras', []))}
 <li>Hosting, security and updates, so you never touch the tech side</li>
 <li>Help linking it to your Google and Bing listings</li>
 <li>Changes whenever you want: just message us</li>
</ul>
<p class="muted" style="margin-top:14px">$0 build fee. Prices in Canadian dollars. If you cancel, the site comes down, but your web address and your Google listing stay yours.</p></div>

<h2 style="margin:44px 0 0;font-size:20px;color:#6b7a72">More details</h2>
<div class="stat" style="margin-top:14px">70% of people see a business with no website they can find as less legitimate, and 44% say they'd likely choose a competitor instead.
<small>Hostinger survey of 1,014 US adults, October 2026. <a href="https://www.hostinger.com/blog/how-americans-find-businesses-online/" target="_blank" rel="noopener">Read the study</a></small></div>

<div class="box"><h2>Pick your web address</h2><p class="muted" style="margin-top:-4px">All available as of {e(j['domains_date'])}. The address is yours to keep: if you ever leave, we'll transfer it to you.</p>
{doms}
<p class="muted">Want a change, a different address, or to add your own photos? <a href="mailto:hello@easyservicesites.com?subject={quote(j['biz'] + ' website')}">Email hello@easyservicesites.com</a> or reply to my Facebook message.</p></div>

<div class="box"><h2>Questions</h2>
<details><summary>Is the build really free?</summary><p>Yes. The site is already built. You only pay the monthly or yearly price if you decide to make it live.</p></details>
<details><summary>What if I don't like it?</summary><p>Just say "no thanks" and we'll take it down. No cost, no hard feelings.</p></details>
{faq_extra}
<details><summary>Who owns the web address?</summary><p>You do. If you ever cancel, we transfer it to you, and you keep it.</p></details>
<details><summary>Can I cancel?</summary><p>Anytime. There's no contract. The site comes down, and your Google and Bing listings stay exactly as they are.</p></details>
<details><summary>How fast can it go live?</summary><p>Usually within a day or two of you picking a web address.</p></details>
<details><summary>Free how-to: get on Google and Bing</summary><ol>
 <li><b>Google:</b> search your business on Google Maps. If it shows "Claim this business," click it and follow the steps. If you already manage it, open <b>Edit profile</b>, then <b>Contact</b>, to update your website. More at <a href="https://business.google.com" target="_blank" rel="noopener">business.google.com</a>.</li>
 <li><b>Bing:</b> go to <a href="https://www.bing.com/forbusiness" target="_blank" rel="noopener">bing.com/forbusiness</a>, sign in with your Google account and choose <b>Import from Google Business Profile</b>. ChatGPT and Microsoft Copilot lean on Bing.</li>
</ol></details>
</div>

<p class="muted" style="text-align:center;margin-top:30px">Easy Service Sites &middot; <a href="https://easyservicesites.com">easyservicesites.com</a></p>
</main>
</body>
</html>
"""
    out = os.path.join(ROOT, j["slug"], "start")
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "index.html"), "w").write(head(f"{j['biz']}{chr(39) if j['biz'].endswith('s') else chr(39)+'s'} customer journey | Easy Service Sites") + body)
    return out
