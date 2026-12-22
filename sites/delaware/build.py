#!/usr/bin/env python3
"""Havok Restoration of Delaware: static site generator. Run: python3 build.py
Reuses the approved concept pieces (Dispatch page, Waterline hero) from ../../concepts/delaware/build.py."""
import json, pathlib, re, shutil, sys
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent.parent / "concepts" / "delaware"))
sys.dont_write_bytecode = True
import build as K  # concept source
from content import SERVICES, AREAS, REDIRECTS

FORM_ENDPOINT = ""   # HighLevel or Substation webhook URL. Blank = the form tells people to call.
LIVE = False         # True at launch: removes noindex and opens robots.txt
DOMAIN = "https://delaware.havokrestoration.com"
TEL, PHONE, MAIL = K.TEL, K.PHONE, K.MAIL
CALL = f'<a class="btn go" href="{TEL}">Call {PHONE}</a>'
PAGES = []

def ld(o): return '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + "</script>"
BIZ = {"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "@id": DOMAIN + "/#business", "name": "Havok Restoration of Delaware", "url": DOMAIN + "/", "telephone": "+1-302-587-8754", "email": MAIL, "image": DOMAIN + "/img/og.jpg",
       "address": {"@type": "PostalAddress", "addressRegion": "DE", "addressCountry": "US"},
       "areaServed": [{"@type": "Place", "name": a["name"] + ", Delaware" if "Delaware" not in a["name"] else a["name"]} for a in AREAS],
       "openingHoursSpecification": {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "00:00", "closes": "23:59"},
       "parentOrganization": {"@type": "Organization", "name": "Havok Restoration", "url": "https://havokrestoration.com/"}}
def faq_ld(q): return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": a, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", b)}} for a, b in q]}

def page(path, title, desc, body, css="", js="", schema=(), index=True):
    r = "../" * path.count("/") if path else "./"
    here = lambda p: ' aria-current="page"' if path == p else ""
    dd = "".join(f'<a href="{r}{s["slug"]}/"{here(s["slug"]+"/")}>{s["name"]}</a>' for s in SERVICES)
    nav = f'<div class="dd"><button type="button" aria-expanded="false">Services</button><div class="menu">{dd}</div></div>' + "".join(f'<a href="{r}{p}"{here(p)}>{n}</a>' for p, n in [("areas/", "Areas"), ("insurance/", "Insurance"), ("financing/", "Financing"), ("about/", "About")])
    mob = "".join(f'<a href="{r}{s["slug"]}/">{s["name"]}</a>' for s in SERVICES) + "".join(f'<a href="{r}{p}">{n}</a>' for p, n in [("areas/", "Areas we serve"), ("insurance/", "Insurance"), ("financing/", "Financing"), ("about/", "About"), ("contact/", "Contact")])
    name = next((s["name"] for s in SERVICES + [dict(a, slug="areas/" + a["slug"]) for a in AREAS] if s["slug"] + "/" == path), path.strip("/").capitalize())
    robots = "" if LIVE and index else '<meta name="robots" content="noindex, nofollow">'
    url = f"{DOMAIN}/{path}"
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{robots}
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:image" content="{DOMAIN}/img/og.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{r}img/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,500..900&family=Sora:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}site.css">{f"<style>{css}</style>" if css else ""}
{"".join(ld(s) for s in schema)}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="bar"><div class="w"><span>Crews on call 24/7 across Delaware</span><span class="x">Homes and businesses. Free estimates, in person or by video.</span></div></div>
<header class="top"><div class="w"><a class="logo" href="{r}"><img src="{r}img/logo-night.svg" alt="Havok Restoration" width="164" height="37"><small>of Delaware</small></a><nav aria-label="Primary">{nav}</nav>{CALL}<button class="burger" type="button" aria-expanded="false" aria-controls="mob">Menu</button></div><nav class="mob" id="mob" aria-label="Menu" hidden>{mob}</nav></header>
<main id="main">{body}</main>
<footer><div class="w"><div class="g">
<div><a class="logo" href="{r}"><img src="{r}img/logo-night.svg" alt="Havok Restoration" width="190" height="43"></a><p>Havok Restoration of Delaware</p><a class="big" href="{TEL}">{PHONE}</a><p><a href="mailto:{MAIL}" style="overflow-wrap:anywhere">{MAIL}</a></p></div>
<div><h3>Services</h3><ul>{"".join(f'<li><a href="{r}{s["slug"]}/">{s["name"]}</a></li>' for s in SERVICES)}</ul></div>
<div><h3>Areas</h3><ul>{"".join(f'<li><a href="{r}areas/{a["slug"]}/">{a["name"]}</a></li>' for a in AREAS)}</ul></div>
<div><h3>Good to know</h3><ul><li><a href="{r}insurance/">Insurance claims</a></li><li><a href="{r}financing/">Financing</a></li><li><a href="{r}about/">About us</a></li><li><a href="{r}contact/">Contact</a></li><li><a href="{r}privacy/">Privacy policy</a></li><li><a href="https://havokrestoration.com">HavokRestoration.com</a></li></ul></div>
</div><div class="end"><span>&copy; 2026 Havok Restoration of Delaware. When Havoc Strikes, We&rsquo;re Ready&reg;</span><span>Photos are illustrative.</span></div></div></footer>
<div class="callbar"><a class="btn go" href="{TEL}">Call {PHONE}</a><a class="btn line" href="{"#start" if 'id="start"' in body else r + "contact/"}">Get help</a></div>
<script src="{r}site.js"></script>{f"<script>{{{js}}}</script>" if js else ""}
</body></html>'''
    html = html.replace("{R}", r).replace("{HERE}", f'<span aria-current="page">{name}</span>')
    f = HERE / path / "index.html" if not path.endswith(".html") else HERE / path
    f.parent.mkdir(parents=True, exist_ok=True); f.write_text(html, encoding="utf-8")
    if index: PAGES.append(url)

def form(kind=True):
    h = K.form(kind)
    h = h.replace("data-form", f'data-form data-to="{FORM_ENDPOINT}"')
    h = h.replace('id="zip"', 'id="zip" name="location"').replace('id="tel"', 'id="tel" name="phone"').replace('id="what"', 'id="what" name="damage"')
    return re.sub(r'<p class="sent".*?</p>', '<p class="sent" role="status" hidden></p>', h)

def cta(h): return f'<section class="end-cta"><div class="w"><h2>{h}</h2><a class="btn" href="{TEL}">Call {PHONE}</a></div></section>'
def crumb(*c): return '<nav class="crumb" aria-label="Breadcrumb">' + "".join(f'<a href="{{R}}{u}">{n}</a> <span aria-hidden="true">/</span> ' for n, u in c) + "{HERE}</nav>"
def lead_hero(h1, lead, img, pos="50% 50%", crumbs=(("Home", ""),), kind=True, title="Request a call back"):
    return f'''<section class="sub"><img src="{{R}}img/{img}.webp" alt="" style="object-position:{pos}" fetchpriority="high"><div class="w"><div>{crumb(*crumbs)}<h1>{h1}</h1><p class="lead">{lead}</p><div class="btns">{CALL}</div></div><div class="desk" id="start"><h2>{title}</h2>{form(kind)}</div></div></section>'''
def steps(items): return '<ol class="steps">' + "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in items) + "</ol>"
def svc_links(skip=""): return '<ul class="links">' + "".join(f'<li><a href="{{R}}{s["slug"]}/"><b>{s["name"]}</b><span>{s["short"]}</span></a></li>' for s in SERVICES if s["slug"] != skip) + "</ul>"
def area_links(skip=""): return '<ul class="towns">' + "".join(f'<li><a href="{{R}}areas/{a["slug"]}/">{a["name"]}</a></li>' for a in AREAS if a["slug"] != skip) + "</ul>"

# ---- home: Waterline hero, then Dispatch
tank = re.search(r'<section class="tank".*?</section>', K.B_BODY, re.S).group(0).replace('href="#start">Request a call back', 'href="#start">Get help now')
desk = re.search(r'<div class="desk" id="start">.*?<div class="do"[^>]*></div>', K.A_BODY, re.S).group(0)
rest = K.A_BODY[K.A_BODY.index('<section class="sec" id="services">'):]
desk_sec = f'''<section class="sec desk-sec"><div class="w"><div><h2>Tell us what happened</h2><p class="lead" style="margin:20px 0 28px">Tap what you are looking at. You get what to do right now, and a crew gets back to you.</p>{CALL}</div>{desk}{form(False)}</div></div></section>'''
home = (tank + desk_sec + rest).replace("img/", "{R}img/")
for cls, slug in [("xl", "water-damage"), ("m", "sewage-cleanup"), ("l", "storm-damage")]:
    home = re.sub(rf'(<article class="{cls}">.*?<h3>)(.*?)(</h3>)', rf'\1<a href="{{R}}{slug}/">\2</a>\3', home, count=1, flags=re.S)
home = home.replace("<h3>Dry-out</h3>", '<h3><a href="{R}dry-out/">Dry-out</a></h3>')
home = home.replace("<p>We handle those too, for homes and businesses.</p>", '<p>We handle those too: <a href="{R}fire-smoke-damage/">fire and smoke</a>, <a href="{R}mold-remediation/">mold</a>.</p>')
home = re.sub(r'<ul class="towns">.*?</ul>', area_links(), home, flags=re.S)
b_css = K.B_CSS[K.B_CSS.index(".tank{"):K.B_CSS.index(".jobs{")].replace("420vh", "320vh") + "@media(max-width:820px){.stage{top:67px;height:calc(100svh - 67px - 72px)}.gauge{width:auto;right:20px;top:5%;bottom:auto;height:170px;font-size:13px}.say .lead{margin:16px 0 20px;font-size:16px}.tank{height:280vh}}@media(prefers-reduced-motion:reduce){.say .p{transition:none}}"
b_js = K.B_JS[:K.B_JS.index("const tabs=")]
a_css = K.A_CSS[K.A_CSS.index(".desk{"):].replace("url(img/", "url(./img/")
SITE_CSS = K.A_CSS[:K.A_CSS.index(".hero{")] + a_css
page("", "Water Damage and Storm Restoration in Delaware | Havok Restoration", f"Water mitigation, sewage cleanup, structural dry-out and storm damage restoration across Delaware. Crews on call 24/7. Call {PHONE}.", home, b_css, b_js + "}{" + K.A_JS, [BIZ, faq_ld(K.Q)])

# ---- services
for s in SERVICES:
    body = lead_hero(s["h1"], s["lead"], s["img"], s.get("pos", "50% 50%"))
    body += f'<section class="sec"><div class="w split"><div><h2>{s["h2"]}</h2></div><div class="prose">{"".join(f"<p>{p}</p>" for p in s["body"])}</div></div></section>'
    body += f'<section class="sec alt"><div class="w split"><h2>Call us when</h2><ul class="when">{"".join(f"<li>{x}</li>" for x in s["when"])}</ul></div></section>'
    body += f'<section class="sec"><div class="w"><div class="head"><h2>How the job goes</h2></div>{steps(s["steps"])}</div></section>'
    body += f'<section class="sec alt"><div class="w split"><h2>Common questions</h2>{K.faq(s["faq"])}</div></section>'
    body += f'<section class="sec"><div class="w"><h2 style="margin-bottom:36px">Often part of the same job</h2>{svc_links(s["slug"])}</div></section>' + cta("Every hour it sits, it spreads" if s["slug"] in ("water-damage", "sewage-cleanup", "dry-out") else "We answer day and night")
    page(s["slug"] + "/", s["title"], s["desc"], body, schema=[{"@context": "https://schema.org", "@type": "Service", "serviceType": s["name"], "name": s["name"] + " in Delaware", "description": s["desc"], "url": f'{DOMAIN}/{s["slug"]}/', "areaServed": {"@type": "State", "name": "Delaware"}, "provider": {"@id": DOMAIN + "/#business"}}, faq_ld(s["faq"])])

# ---- areas
page("areas/", "Areas We Serve in Delaware | Havok Restoration", "Havok Restoration of Delaware serves Wilmington, Newark, Bear, Glasgow, Middletown, Dover and the Delaware beaches, day and night.",
     lead_hero("Wilmington to the beaches", "One number covers the state. If your town is not listed, call and ask.", "night-van", "60% 60%") + f'<section class="sec"><div class="w">{"".join(f"""<article class="area"><h2><a href="{{R}}areas/{a["slug"]}/">{a["name"]}</a></h2><p>{a["risk"]}</p></article>""" for a in AREAS)}</div></section>' + cta("Not sure we cover you? Ask."))
for a in AREAS:
    n = a["name"]; inn = "at the " + n if a["slug"] == "delaware-beaches" else "in " + n
    near = f'<p>We also cover {a["near"]}.</p>' if a.get("near") else ""
    page(f'areas/{a["slug"]}/', f"Water and Storm Damage Restoration {inn}{'' if 'Delaware' in n else ', DE'} | Havok", f"Water damage, sewage cleanup, dry-out and storm restoration {inn}. Crews on call 24/7. Free estimates. Call {PHONE}.",
         lead_hero(f"Water, sewage and storm cleanup {inn}", a["lead"], a["img"], crumbs=(("Home", ""), ("Areas", "areas/"))) +
         f'<section class="sec"><div class="w split"><h2>What brings the water in</h2><div class="prose"><p>{a["risk"]}</p><p>{a["more"]}</p>{near}</div></div></section><section class="sec alt"><div class="w"><h2 style="margin-bottom:36px">What we do {inn}</h2>{svc_links()}</div></section><section class="sec"><div class="w split"><h2>Before you call</h2>{K.faq(K.Q)}</div></section><section class="sec alt"><div class="w"><h2 style="font-size:clamp(20px,1.9vw,26px);margin-bottom:26px;color:var(--soft)">Also on call in</h2>{area_links(a["slug"])}</div></section>' + cta("We answer day and night"),
         schema=[{"@context": "https://schema.org", "@type": "Service", "serviceType": "Water damage restoration", "areaServed": {"@type": "Place", "name": n + ("" if "Delaware" in n else ", Delaware")}, "url": f'{DOMAIN}/areas/{a["slug"]}/', "provider": {"@id": DOMAIN + "/#business"}}])

# ---- insurance, financing, about, contact, privacy, 404
cov = re.search(r'<ul class="cov">.*?</ul>', K.A_BODY, re.S).group(0)
page("insurance/", "Insurance Claims for Water and Storm Damage in Delaware | Havok", "What homeowners insurance commonly covers after a burst pipe, sewer backup or flood in Delaware, and how Havok helps you document the claim.",
     lead_hero("Your claim needs proof. We collect it.", "Photos, moisture readings and a written scope, organized so your adjuster can follow what happened and what it takes to fix.", "adjuster") +
     f'<section class="sec"><div class="w split"><div><h2>It starts with where the water came from</h2><p class="lead" style="margin-top:20px">These are general rules. Your policy has the final word.</p></div>{cov}</div></section>'
     f'<section class="sec alt"><div class="w"><div class="head"><h2>Filing the claim</h2></div>{steps([("Photograph first", "Every room, before anything is moved or thrown away. Keep samples of damaged materials if you can."), ("Stop more damage", "Policies generally expect you to take reasonable steps to limit the damage. Shut off the water and call us."), ("Open the claim", "Call your carrier with the date, the cause and your photos. We supply our documentation as the work goes on.")])}</div></section>'
     f'<section class="sec"><div class="w split"><h2>Claim management through CiviClaim</h2><div class="prose"><p>Havok works with CiviClaim, a claims management service, for losses that need more help with documentation and negotiation. You can reach them directly at <a href="tel:+13857860650">(385) 786-0650</a> or at <a href="https://civiclaim.com">civiclaim.com</a>.</p><p>Flood insurance is separate from homeowners insurance. The <a href="https://insurance.delaware.gov/flood/">Delaware Department of Insurance</a> explains that standard policies do not protect against floods, and that a new flood policy takes effect 30 days after you buy it.</p></div></div></section>' + cta("Not sure if it is covered? Call."))
page("financing/", "Financing for Restoration Work in Delaware | Havok Restoration", "When insurance will not pay, spread the cost of water, sewage and storm damage restoration over time with Wisetack financing.",
     lead_hero("When insurance won&rsquo;t pay, you still have options", "Havok offers financing through Wisetack, so the cleanup can start before the full amount is in hand.", "insurance") +
     f'<section class="sec"><div class="w split"><h2>What Wisetack offers</h2><ul class="cov"><li><h3>$500 to $25,000</h3><p>Finance part of the job or all of it.</p></li><li><h3>3 to 60 months</h3><p>Choose the monthly payment that works for you.</p></li><li><h3>0% to 35.9% APR</h3><p>Your rate depends on your credit. You see it before you accept.</p></li><li><h3>No impact to check</h3><p>Checking your eligibility does not affect your credit score.</p></li></ul></div></section>'
     '<section class="sec alt"><div class="w split"><h2>Other ways to pay</h2><div class="prose"><p>We accept bank transfers, checks and major credit cards.</p><p>Financing is provided by Wisetack and its lending partners and is subject to their approval and terms. See <a href="https://www.wisetack.com/faqs">Wisetack&rsquo;s questions and answers</a> or call them at <a href="tel:+18339270333">(833) 927-0333</a>.</p></div></div></section>' + cta("Ask about financing when you call"))
page("about/", "About Havok Restoration of Delaware", "A locally owned restoration company serving homes and businesses across Delaware, backed by the Havok Restoration network.",
     lead_hero("Local owner. Havok standard.", "Havok Restoration of Delaware is locally owned and operated, and backed by the training and systems of the Havok network.", "crew") +
     '<section class="sec"><div class="w split"><h2>What you can expect from us</h2><div class="prose"><p>We tell you what we found, what it takes to fix it and whether insurance is likely to cover it. You get a start date and a completion date before work begins.</p><p>We are not a franchise paying royalties up the chain. Havok locations are run by local business owners who share training, equipment standards and a network of partners.</p></div></div></section>'
     '<section class="sec alt"><div class="w"><div class="head"><h2>Who calls us</h2></div><ul class="cov">' + "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in [("Homeowners", "Burst pipes, flooded basements, backed-up drains and storm damage."), ("Property managers", "Leaks that cross units, vacant properties and tenant turnovers."), ("Business owners", "Cleanup planned around keeping as much of the building open as we safely can."), ("Hotels and vacation rentals", "Rooms and beach rentals back in service, including off-season leaks."), ("Health care facilities", "Water and contamination cleanup in spaces with strict cleanliness needs."), ("Public agencies", "Government buildings and public facilities.")]) + '</ul></div></section>' + cta("When havoc strikes, we&rsquo;re ready"))
page("contact/", "Contact Havok Restoration of Delaware | 24/7 Line", f"Call {PHONE} day or night for water, sewage and storm damage in Delaware, or request a call back.",
     lead_hero("Call. A person can help right now.", "The line is on day and night. If it can wait a little, leave your number and we will call you.", "night-van", "60% 60%") +
     f'<section class="sec"><div class="w"><ul class="cov"><li><h3>Phone, 24/7</h3><p><a href="{TEL}"><b>{PHONE}</b></a></p></li><li><h3>Email</h3><p><a href="mailto:{MAIL}">{MAIL}</a></p></li><li><h3>Estimates</h3><p>Free, in person or by video, for homes and businesses.</p></li><li><h3>Where we work</h3><p>{", ".join(a["name"] for a in AREAS[:-1])} and the {AREAS[-1]["name"]}.</p></li></ul></div></section>')
page("privacy/", "Privacy Policy | Havok Restoration of Delaware", "How Havok Restoration of Delaware collects, uses and protects your information.",
     f'<section class="sec"><div class="w"><h1>Privacy policy</h1><div class="prose legal"><p>Havok Restoration respects your privacy and is committed to protecting your personal information. This policy explains what we collect and how we use it.</p><h2>Information we collect</h2><p>Contact information (name, email, phone number, address), details about the service you need, and website usage data.</p><h2>How we use it</h2><p>To provide and improve our restoration services, to communicate with you about them, and to analyze and improve our website.</p><h2>Data protection</h2><p>We use security measures to protect your personal information from unauthorized access or disclosure.</p><h2>Sharing</h2><p>We do not sell your personal information. We may share it with trusted service providers who help us run our business.</p><h2>Your rights</h2><p>You can ask to see your personal information, correct it, or have it deleted.</p><h2>Changes</h2><p>We may update this policy from time to time. Please check back for changes.</p><h2>Contact</h2><p>For privacy questions, write to <a href="mailto:{MAIL}">{MAIL}</a>.</p></div></div></section>')
page("404.html", "Page not found | Havok Restoration of Delaware", "This page has moved or does not exist.", f'<section class="sec"><div class="w"><h1>That page has moved</h1><p class="lead" style="margin:22px 0 30px">If you have water coming in, skip the search and call.</p><div class="btns">{CALL}<a class="btn line" href="/">Go to the home page</a></div></div></section>', index=False)
f404 = HERE / "404.html"; f404.write_text(f404.read_text().replace('"./', '"/'))

# ---- shared files
base = (HERE / "site.base.css").read_text()
(HERE / "site.css").write_text(base + SITE_CSS + (HERE / "site.extra.css").read_text())
(HERE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n" if LIVE else "User-agent: *\nDisallow: /\n")
(HERE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{u}</loc></url>\n" for u in PAGES) + "</urlset>\n")
head = [{"source": "/img/(.*)", "headers": [{"key": "Cache-Control", "value": "public, max-age=604800"}]}, {"source": "/(.*)", "headers": [{"key": "X-Content-Type-Options", "value": "nosniff"}, {"key": "Referrer-Policy", "value": "strict-origin-when-cross-origin"}] + ([] if LIVE else [{"key": "X-Robots-Tag", "value": "noindex, nofollow"}])}]
(HERE / "vercel.json").write_text(json.dumps({"cleanUrls": True, "trailingSlash": True, "headers": head, "redirects": [{"source": a, "destination": b, "permanent": True} for a, b in REDIRECTS]}, indent=2) + "\n")
print(len(PAGES), "pages")
