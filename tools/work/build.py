#!/usr/bin/env python3
"""Writes /work/index.html and /work/<case>/index.html from cases.py.

Run from the repo root:  python3 tools/work/build.py
The output is plain static HTML, committed like the rest of the site (Cloudflare Pages has no build step).
"""
import hashlib
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.dirname(__file__))
from cases import CASES  # noqa: E402
from prices import PACKAGES, FOUNDING, NOTES  # noqa: E402
from urllib.parse import quote  # noqa: E402

SITE = "https://hillo.co.za"
WA = "https://wa.me/27825249297"


def ver(path):
    with open(os.path.join(ROOT, path.lstrip("/")), "rb") as f:
        return hashlib.sha1(f.read()).hexdigest()[:8]


def bi(s):
    """<i>word</i> in content becomes the Bodoni connector word."""
    return re.sub(r"<i>(.*?)</i>", r'<span class="bi">\1</span>', s)


def plain(s):
    return re.sub(r"<[^>]+>", "", s).replace("&nbsp;", " ").replace("&amp;", "&")


WM = '<span class="wm" aria-hidden="true">h<span class="i">ı</span>llo</span>'
FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%2314213d'/%3E"
           "%3Cpath d='M10.5 7.5v17M10.5 17.5a5.2 5.2 0 0 1 10.4 0v7' fill='none' stroke='%23fff' stroke-width='3.6' stroke-linecap='round'/%3E"
           "%3Ccircle cx='24.4' cy='9' r='2.6' fill='%232f7de1'/%3E%3C/svg%3E")


def head(title, desc, path, og, extra="", current="/work/"):
    def cur(href):
        return ' aria-current="page"' if href == current else ""
    css = f"/work/work.css?v={ver('/work/work.css')}"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Hillo">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{SITE}{path}">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:ital,wght@0,400;0,500;0,600;1,500&family=Bodoni+Moda:ital,opsz,wght@1,6..96,400..600&family=Funnel+Display:wght@400;600&display=swap">
<link rel="stylesheet" href="{css}">
{extra}<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<a class="sr" href="#main">Skip to content</a>
<header class="wrap">
  <div class="top">
    <a class="logo" href="/" aria-label="hillo, home">{WM}</a>
    <nav class="nav" aria-label="Main"><a href="/work/"{cur("/work/")}>Work</a><a class="hide-s" href="/#services">Services</a><a class="hide-s" href="/receptionist/">Receptionist</a><a class="hide-s" href="/prices/"{cur("/prices/")}>Prices</a><a class="hide-s" href="/#about">About</a><a class="say" href="{WA}" aria-label="Say hillo on WhatsApp"><span aria-hidden="true">Say</span> {WM}</a></nav>
  </div>
</header>
"""


FOOT = f"""
<section class="say dark" aria-labelledby="say-h">
  <div class="wrap in">
    <span class="label sp">Your business next</span>
    <h2 id="say-h">Want one <span class="bi">for</span> your business?</h2>
    <p>A site that looks like your work, and an assistant that books while you’re busy.</p>
    <div class="ctas"><a class="btn white" href="{WA}" target="_blank" rel="noopener">Message on WhatsApp <span aria-hidden="true">→</span></a><a class="btn white" style="background:transparent;color:#fff;box-shadow:inset 0 0 0 1px rgba(255,255,255,.35)" href="/receptionist/">See Hillo Receptionist</a></div>
  </div>
</section>
<footer>
  <div class="wrap">
    <div class="grid fcols">
      <p class="lead">A higher view <span class="bi">for</span> local businesses.</p>
      <div><span class="label">Get in touch</span><ul><li><a href="/#contact">Say hillo</a></li><li><a href="{WA}" target="_blank" rel="noopener">WhatsApp</a></li></ul></div>
      <div><span class="label">See more</span><ul><li><a href="/work/">Work</a></li><li><a href="/#services">Services</a></li><li><a href="/receptionist/">Receptionist</a></li><li><a href="/prices/">Prices</a></li><li><a href="/#about">About</a></li></ul></div>
    </div>
    <div class="fbase"><span>Hillo · Design studio, Garden Route</span><span><a href="/privacy/">Privacy policy</a> · <a href="/terms/">Terms</a> · © 2026 Hillo Studio&nbsp;(Pty)&nbsp;Ltd</span></div>
  </div>
</footer>
"""

JS = """<script>
/* chats appear as they come into view (no motion when reduced); the site scrolls itself inside the phone until someone touches it */
(function(){
  var rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){
      if(!e.isIntersecting)return;
      var w=e.target;io.unobserve(w);
      if(rm){w.classList.add('on');return}
      var items=w.querySelectorAll('.msgs > *');
      items.forEach(function(el,i){el.style.transitionDelay=(i*0.35)+'s'});
      w.classList.add('on');
    })},{threshold:.25});
    document.querySelectorAll('.wa').forEach(function(w){io.observe(w)});
  }else{document.querySelectorAll('.wa').forEach(function(w){w.classList.add('on')})}
  var s=document.querySelector('.scroller');
  if(!s||rm)return;
  var on=false,stop=false,raf=0,last=0;
  function step(t){
    if(stop||!on){raf=0;return}
    var dt=last?Math.min(t-last,50):16;last=t;
    s.scrollTop+=dt*0.045;
    if(s.scrollTop+s.clientHeight>=s.scrollHeight-1){setTimeout(function(){if(!stop){s.scrollTop=0}},1800)}
    raf=requestAnimationFrame(step);
  }
  ['wheel','touchstart','pointerdown','keydown'].forEach(function(ev){s.addEventListener(ev,function(){stop=true},{passive:true})});
  new IntersectionObserver(function(es){on=es[0].isIntersecting;if(on&&!raf&&!stop){last=0;raf=requestAnimationFrame(step)}},{threshold:.5}).observe(s);
})();
</script>"""


def chat_html(c):
    out = [f'<figure class="wa" style="--c-av:{c["av"]};--c-avt:{c["avt"]};--c-acc:{c["acc"]}" aria-label="Example WhatsApp conversation with {plain(c["chat_who"])}">',
           f'<div class="hd"><span class="av" aria-hidden="true">{c["chat_av"]}</span><span><b>{c["name"]}</b><small>{c["chat_who"]}</small></span></div>',
           '<ol class="msgs">']
    for item in c["chat"]:
        kind = item[0]
        if kind == "day":
            out.append(f'<li class="day">{item[1]}</li>')
            continue
        if kind == "sys":
            out.append(f'<li class="sys">{item[1]}</li>')
            continue
        _, t, blocks = item
        who = "You" if kind == "me" else c["assistant"]
        parts = []
        for b in blocks:
            if b[0] == "p":
                parts.append(f"<p>{b[1]}</p>")
            elif b[0] == "opts":
                lis = "".join(f'<li><b>{x}</b>' + (f'<small>{y}</small>' if y else '') + '</li>' for x, y in b[1])
                plain_cls = "" if any(y for _, y in b[1]) else " plain"
                parts.append(f'<ul class="opts{plain_cls}">{lis}</ul>')
            elif b[0] == "times":
                parts.append('<ul class="times">' + "".join(f"<li>{x}</li>" for x in b[1]) + "</ul>")
            elif b[0] == "card":
                parts.append(f'<div class="card"><b>{b[1]}</b><small>{b[2]}</small></div>')
            elif b[0] == "link":
                parts.append(f'<span class="link">{b[1]}</span>')
            elif b[0] == "stop":
                parts.append(f'<p class="stop">{b[1]}</p>')
        cls = "m me" if kind == "me" else "m"
        out.append(f'<li class="{cls}"><span class="sr">{who}: </span>{"".join(parts)}<time>{t}</time></li>')
    out.append("</ol></figure>")
    return "\n".join(out)


def phone_img(slug, alt="", eager=False, w=780, h=1688, sizes="300px"):
    lazy = "" if eager else ' loading="lazy"'
    fp = ' fetchpriority="high"' if eager else ""
    return f'<div class="phone"><img src="/work/img/{slug}/m.webp?v={ver(f"/work/img/{slug}/m.webp")}" width="{w}" height="{h}" alt="{alt}"{lazy}{fp} decoding="async"></div>'


def case_card(c, h="h3", eager=False):
    s, mode = c["slug"], c.get("hero", "duo")
    lz = "" if eager else ' loading="lazy"'
    def im(k, w, hh):
        return f'<img src="/work/img/{s}/{k}.webp?v={ver(f"/work/img/{s}/{k}.webp")}" width="{w}" height="{hh}" alt=""{lz} decoding="async">'
    desk = f'<span class="desk">{im("d", 1600, 1000)}</span>'
    if mode == "phones":
        inner = "".join(f'<div class="phone">{im(k, 780, 1688)}</div>' for k in c["hero_imgs"])
    elif mode == "photo":
        k = c["hero_imgs"][0]
        inner = f'<span class="pic">{im(k, *SIZES[k])}</span>' + phone_img(s, eager=eager)
    elif mode == "browser":
        inner = desk
    else:
        inner = desk + phone_img(s, eager=eager)
    return f"""<a class="case k-{mode}" href="/work/{s}/" style="--c-bg:{c['bg']}">
  <div class="stage"><span class="tag">Concept</span>{inner}</div>
  <div class="meta"><span class="label">{c['kind']} · {c['town']}</span><{h}><span>{c['name']}</span><span class="arrow" aria-hidden="true">→</span></{h}><p class="hook">{c['hook']}</p></div>
</a>"""


def img(slug, name, w, h, alt="", eager=False):
    lazy = ' fetchpriority="high"' if eager else ' loading="lazy"'
    return f'<img src="/work/img/{slug}/{name}.webp?v={ver(f"/work/img/{slug}/{name}.webp")}" width="{w}" height="{h}" alt="{alt}"{lazy} decoding="async">'


SIZES = {"m": (780, 1688), "p-suites": (780, 1688), "p-book": (780, 1688), "p-menu": (780, 1688),
         "night": (1536, 864), "room": (1536, 1024)}


def hero(c):
    s, n = c["slug"], plain(c["name"])
    desk = (f'<figure class="desk"><div class="bar" aria-hidden="true"><i></i><i></i><i></i><span>{c["host"]}</span></div>'
            f'{img(s, "d", 1600, 1000, f"The {n} concept site on a laptop: the home page", eager=True)}</figure>')
    if c["hero"] == "phones":
        ph = "".join(f'<div class="phone">{img(s, k, *SIZES[k], alt=f"{n} on a phone: " + ("home page" if k == "m" else k[2:] + " page"), eager=True)}</div>' for k in c["hero_imgs"])
        return f'<div class="c-hero v-phones">{ph}</div>'
    if c["hero"] == "photo":
        k = c["hero_imgs"][0]
        return (f'<div class="c-hero v-photo"><figure class="shot">{img(s, k, *SIZES[k], alt="A photo from the " + n + " concept site", eager=True)}</figure>'
                f'<div class="mob">{phone_img(s, alt=f"The {n} home page on a phone", eager=True)}</div></div>')
    if c["hero"] == "browser":
        return f'<div class="c-hero v-browser">{desk}</div>'
    return (f'<div class="c-hero v-duo">{desk}<div class="mob">{phone_img(s, alt=f"The {n} home page on a phone", eager=True)}</div></div>')


def sec_problem(c):
    return f"""<div class="wrap"><section class="sec grid problem" aria-labelledby="pr-h">
      <h2 class="label sp" id="pr-h">The problem</h2>
      <p class="big">{c['problem']}</p>
    </section></div>"""


def sec_chat(c, chat):
    flip = " flip" if c.get("flip") else ""
    return f"""<section class="rx{flip}" id="chat" aria-labelledby="rx-h">
    <div class="wrap grid in">
      <div class="txt">
        <span class="label sp">The conversation</span>
        <h2 id="rx-h">{bi(c['rx_h'])}</h2>
        <p class="frame">{c['rx_frame']}</p>
        {f'<p class="dev"><b>In development.</b> {c["dev"]}</p>' if c["dev"] else ""}
      </div>
      <div class="chatcol">
        {chat}
        <p class="note">Example conversation. {c['assistant']} is an automated assistant, and says so.</p>
      </div>
    </div>
  </section>"""


def sec_ident(c):
    if c["ident"] == "compact":
        dots = "".join(f'<li><b style="background:{hx}" title="{n} {hx}"></b><span>{n}</span></li>' for n, hx in c["swatches"])
        tp = " + ".join(f'<span style="font-family:\'{fam}\'">{label}</span>' for fam, label, _ in c["type"])
        return f"""<div class="wrap"><section class="sec ident-c" aria-labelledby="id-h">
      <h2 class="label sp" id="id-h">The identity</h2>
      <ul class="dots" aria-label="Colours">{dots}</ul>
      <p class="tp">{tp}</p>
      <p class="dv">{c['device']}</p>
    </section></div>"""
    sw = "".join(f'<li><b style="background:{hx}"></b><span>{n}</span><small>{hx}</small></li>' for n, hx in c["swatches"])
    tp = "".join(f'<div><span class="aa" style="font-family:\'{fam}\'" aria-hidden="true">Aa</span><b>{label}</b><span>{why}</span></div>' for fam, label, why in c["type"])
    return f"""<div class="wrap"><section class="sec ident" aria-labelledby="id-h">
      <div class="grid shead"><span class="label sp">The identity</span><h2 id="id-h">Its own look, <span class="bi">from</span> scratch.</h2></div>
      <div class="grid cols">
        <ul class="sw" aria-label="Colours">{sw}</ul>
        <div class="type">{tp}</div>
        <div class="device"><span class="label">The one device</span><p>{c['device']}</p></div>
      </div>
    </section></div>"""


def sec_site(c):
    pages = "".join(f"<li>{p}</li>" for p in c["pages"])
    open_link = (f'<p><a class="pill" href="{c["url"]}" target="_blank" rel="noopener">Open it on your phone <span aria-hidden="true">↗</span></a></p>' if c["url"] else "")
    return f"""<div class="wrap"><section class="sec grid site" aria-labelledby="site-h">
      <div class="txt">
        <span class="label sp">The site</span>
        <h2 id="site-h">Every page, made <span class="bi">for</span> the phone.</h2>
        <ul class="pages" aria-label="Pages">{pages}</ul>
        {open_link}
      </div>
      <div class="stage">
        <div class="scroller" tabindex="0" role="region" aria-label="The whole {plain(c['name'])} home page on a phone. Scroll to look through it.">
          <img src="/work/img/{c['slug']}/scroll.webp?v={ver(f"/work/img/{c['slug']}/scroll.webp")}" alt="The full {plain(c['name'])} home page, top to bottom" loading="lazy" decoding="async">
        </div>
        <p class="hint">Scroll inside the phone</p>
      </div>
    </section></div>"""


def case_page(i, c):
    from stories import STORIES
    nxt = CASES[(i + 1) % len(CASES)]
    path = f"/work/{c['slug']}/"
    title = f"{c['name']} · {c['title']} · Hillo concept"
    desc = f"Concept case study: {plain(c['sub'])}"
    faces = "".join(
        f'@font-face{{font-family:"{fam}";src:url("/work/fonts/{f}") format("woff2");font-weight:{wt};font-style:{st};font-display:swap}}'
        for f, fam, wt, st in c["fonts"])
    extra = f"<style>{faces}</style>\n"
    body_style = (f'--c-bg:{c["bg"]};--c-ink:{c["ink"]};--c-acc:{c["acc"]};--c-disp:\'{c["type"][0][0]}\';--c-body:\'{c["type"][1][0]}\''
                  + (";--c-hint:rgba(255,255,255,.72)" if c["dark"] else ""))
    live = (f'<a class="btn" href="{c["url"]}" target="_blank" rel="noopener">Open the concept site <span aria-hidden="true">↗</span></a>'
            if c["url"] else '<span class="btn ghost" aria-disabled="true">Concept site going live soon</span>')
    chat = chat_html(c)
    parts = {"problem": lambda: sec_problem(c), "story": lambda: STORIES[c["slug"]](c, chat),
             "chat": lambda: sec_chat(c, chat), "ident": lambda: sec_ident(c), "site": lambda: sec_site(c)}
    body = "\n".join(parts[k]() for k in c["order"])
    return head(title, desc, path, f"/work/img/{c['slug']}/og.jpg", extra).replace("<body>", f'<body class="cs-{c["slug"]}" style="{body_style}">') + f"""
<main id="main">
  <div class="wrap">
    <div class="grid c-head">
      <a class="pill back" href="/work/">← All work</a>
      <p class="meta"><span class="tag">Concept</span><span class="label">{c['name']} · {c['kind']} · {c['town']} · {c['assistant']} on WhatsApp</span></p>
      <h1>{bi(c['h1'])}</h1>
      <p class="sub">{c['sub']}</p>
      <div class="ctas">{live}</div>
    </div>
    {hero(c)}
  </div>
{body}
  <div class="wrap">
    <div class="honest"><p>{c['name']} is {c['fictional']}: a concept Hillo designed and built to show what we’d make for a real {c['kind'].lower()}. {'The site works and you can open it; the' if c['url'] else 'The site is built and goes live soon; the'} conversations are examples. Concept sites are hidden from search so they never pass for a real business.</p></div>
    <a class="next" href="/work/{nxt['slug']}/" style="--n-bg:{nxt['bg']}">
      <span class="t"><span class="label">Next concept · {nxt['kind']} · {nxt['town']}</span><span>{bi(nxt['h1'])} →</span></span>
      <span class="thumb" aria-hidden="true">{img(nxt['slug'], 'd', 1600, 1000)}</span>
    </a>
  </div>
</main>
{FOOT}
{JS}
</body>
</html>
"""


def work_index():
    cards = "\n".join(f"<li{' class=\"wide\"' if i in (0, 3, 6) else ''}>{case_card(c, 'h2', eager=i < 2)}</li>" for i, c in enumerate(CASES))
    desc = "Seven concept sites for Garden Route businesses, each with Hillo Receptionist booking on WhatsApp. Fictional businesses, real working sites."
    return head("Work · Concept sites for Garden Route businesses · Hillo", desc, "/work/", "/work/img/og.jpg") + f"""
<main id="main">
  <div class="wrap">
    <div class="grid w-head">
      <span class="label sp">Work</span>
      <h1>Seven trades. Seven sites <span class="bi">that</span> book.</h1>
      <p>Concept sites for fictional Garden Route businesses. Each one is real, works on your phone, and shows Hillo Receptionist taking bookings on WhatsApp.</p>
    </div>
    <ul class="grid cases">
{cards}
    </ul>
  </div>
</main>
{FOOT}
</body>
</html>
"""


def prices_page():
    def pkg(p):
        has = "".join(f"<li>{h}</li>" for h in p["has"])
        plus = f'<span class="plus">{p["plus"]}</span>' if p.get("plus") else ""
        pick = '<span class="tag">Best value</span>' if p.get("pick") else ""
        wa = f'{WA}?text={quote("Hi Hillo, I would like to ask about the " + plain(p["name"]) + " package.")}'
        return f"""<li class="pk{' pick' if p.get('pick') else ''}" id="{p['id']}">
  <div class="pk-top">{pick}<h2>{bi(p['name'])}</h2><p>{p['line']}</p></div>
  <p class="amt"><span class="unit">{p['unit']}</span><b>{p['price']}</b>{plus}</p>
  <ul class="has">{has}</ul>
  <a class="btn{'' if p.get('pick') else ' ghost'}" href="{wa}" target="_blank" rel="noopener">Ask about this <span aria-hidden="true">→</span></a>
</li>"""
    cards = "\n".join(pkg(p) for p in PACKAGES)
    notes = "".join(f"<div><dt>{q}</dt><dd>{a}</dd></div>" for q, a in NOTES)
    f = FOUNDING
    fwa = f"{WA}?text={quote(f['wa_text'])}"
    desc = "What a Hillo website and Hillo Receptionist cost: a site designed from scratch, an assistant that books on WhatsApp, or both together."
    return head("Prices · Websites and Hillo Receptionist · Hillo", desc, "/prices/", "/work/img/og.jpg", current="/prices/") + f"""
<main id="main">
  <div class="wrap">
    <div class="grid w-head">
      <span class="label sp">Prices</span>
      <h1>Clear prices, <span class="bi">in</span> rands.</h1>
      <p>One site, one assistant, or both. You know the number before we start.</p>
    </div>
    <ul class="pks">
{cards}
    </ul>
    <section class="founding" aria-labelledby="f-h">
      <span class="label sp">{f['label']}</span>
      <h2 id="f-h">{bi(f['title'])}</h2>
      <p>{f['text']}</p>
      <a class="btn" href="{fwa}" target="_blank" rel="noopener">{f['cta']} <span aria-hidden="true">→</span></a>
    </section>
    <dl class="pnotes grid">{notes}</dl>
    <p class="see">See what this buys: <a href="/work/">seven concept sites</a> and <a href="/receptionist/">Hillo Receptionist</a>.</p>
  </div>
</main>
{FOOT}
</body>
</html>
"""


def main():
    os.makedirs(os.path.join(ROOT, "work"), exist_ok=True)
    with open(os.path.join(ROOT, "work", "index.html"), "w") as f:
        f.write(work_index())
    for i, c in enumerate(CASES):
        d = os.path.join(ROOT, "work", c["slug"])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w") as f:
            f.write(case_page(i, c))
    os.makedirs(os.path.join(ROOT, "prices"), exist_ok=True)
    with open(os.path.join(ROOT, "prices", "index.html"), "w") as f:
        f.write(prices_page())
    # cards for the home page, pasted between markers in index.html
    home = os.path.join(ROOT, "index.html")
    with open(home) as f:
        s = f.read()
    cards = "\n".join(f"<li>{case_card(c)}</li>" for c in CASES)
    s2 = re.sub(r"(<!-- work:cards -->).*?(<!-- /work:cards -->)", lambda m: m.group(1) + "\n" + cards + "\n" + m.group(2), s, flags=re.S)
    reel = "\n".join(
        f'<li><a href="/work/{c["slug"]}/" style="--c-bg:{c["bg"]}"><span class="ph"><img src="/work/img/{c["slug"]}/m.webp?v={ver(f"/work/img/{c["slug"]}/m.webp")}" width="780" height="1688" alt="" {"fetchpriority=\"high\"" if i < 3 else "loading=\"lazy\""} decoding="async"></span><span class="cap"><b>{c["name"]}</b> {c["kind"]} · {c["town"]}</span></a></li>'
        for i, c in enumerate(CASES))
    s2 = re.sub(r"(<!-- work:reel -->).*?(<!-- /work:reel -->)", lambda m: m.group(1) + "\n" + reel + "\n" + m.group(2), s2, flags=re.S)
    s2 = re.sub(r'/work/work\.css\?v=[0-9a-f]+', f"/work/work.css?v={ver('/work/work.css')}", s2)
    if s2 != s:
        with open(home, "w") as f:
            f.write(s2)
    print("wrote", len(CASES), "cases")


if __name__ == "__main__":
    main()
