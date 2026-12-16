#!/usr/bin/env python3
"""Builds the havokrestoration.com brand site into static HTML.

Run from the repo root:  python3 scripts/build.py
Every business fact lives in SITE below; change it there and rebuild.
"""
from pathlib import Path
import html

ROOT = Path(__file__).resolve().parent.parent

SITE = {
    "domain": "https://havokrestoration.com",
    "brand": "Havok Restoration",
    # Legal name and mailing address must match the Telnyx brand registration (EIN record) exactly.
    "legal_name": "Havok Restoration LLC",
    "address": "164 E Spencer Peak Way, Unit A8, Draper, UT 84020",  # As on the IRS CP575 notice. Blank hides it.
    "email": "info@havokrestoration.com",
    "privacy_email": "privacy@havokrestoration.com",
    "updated": "December 16, 2026",
    "form_endpoint": "",      # HighLevel / Substation webhook URL. Blank = form opens a pre-filled email.
    "locations": [
        {
            "slug": "bay-area",
            "name": "Havok Restoration Bay Area",
            "region": "San Francisco Bay Area, California",
            "areas": "East Bay, Tri-Valley, South Bay, Peninsula",
            "url": "https://bayarea.havokrestoration.com/",
            "phone": "",
            "img": "/media/crew.webp",
            "alt": "Havok crew unloading drying equipment at dawn (illustrative)",
            "zips": [[940, 951]],
        },
        {
            "slug": "central-pa",
            "name": "Havok Restoration of Central PA",
            "region": "Central & Western Pennsylvania",
            "areas": "Johnstown, Altoona, State College, Indiana, Greensburg and a 75-mile radius",
            "url": "https://centralpa.havokrestoration.com/",
            "phone": "(814) 809-9833",
            "img": "/media/equip.webp",
            "alt": "Air movers and dehumidifier set up in a drying room (illustrative)",
            "zips": [[150, 168]],
        },
        {
            "slug": "san-diego",
            "name": "Havok Restoration of San Diego",
            "region": "San Diego County, California",
            "areas": "San Diego and surrounding communities",
            "url": "",
            "phone": "",
            "img": "/media/water.webp",
            "alt": "Standing water on a floor after a pipe failure (illustrative)",
            "zips": [[919, 921]],
        },
        {
            "slug": "central-valley",
            "name": "Havok Biohazard of Central Valley",
            "region": "Central Valley, California",
            "areas": "Biohazard, trauma, hoarding and specialty cleaning across the Central Valley",
            "url": "",
            "phone": "",
            "img": "/media/cut.webp",
            "alt": "Drywall opened up during a cleanup (illustrative)",
            "zips": [[932, 937], [952, 953]],
        },
    ],
}

E = html.escape
S = SITE


def legal_line():
    s = E(S["legal_name"])
    if S["address"]:
        s += " · " + E(S["address"])
    return s


NAV = [
    ("/", "Home"),
    ("/about/", "Mission"),
    ("/locations/", "Find a location"),
    ("/sms/", "Text updates"),
    ("/contact/", "Contact"),
]


def header(path):
    links = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == path else ""}>{t}</a>' for h, t in NAV
    )
    return f"""<a class="skip" href="#main">Skip to content</a>
<div class="grid-bg" aria-hidden="true"></div>
<div class="util"><div class="wrap">
  <span class="status"><i class="dot"></i>4 locations live · Dispatch 24/7</span>
  <span class="hide-sm">When havoc strikes, we&rsquo;re ready&reg;</span>
</div></div>
<header class="site-header"><div class="wrap">
  <a class="logo" href="/" aria-label="Havok Restoration home" data-cursor="Home"><img src="/media/logo-night.svg" alt="Havok Restoration" width="150" height="34"></a>
  <nav class="nav" id="nav" aria-label="Main">{links}</nav>
  <div class="header-tools">
    <button class="sound-toggle" type="button" aria-pressed="true" aria-label="Toggle interface sound"><span class="bars"><i></i><i></i><i></i></span><span class="txt">Sound on</span></button>
    <a class="btn" href="/locations/" data-cursor="Dispatch now">Get help now <span class="arrow">&rarr;</span></a>
    <button class="menu-btn" type="button" aria-controls="nav" aria-expanded="false" aria-label="Menu"><span></span><span></span></button>
  </div>
</div></header>"""


def locs_json():
    import json
    return json.dumps([{k: l[k] for k in ("slug", "name", "url", "phone", "zips")} for l in S["locations"]]).replace("</", "<\\/")


def footer():
    locs = "".join(f'<li><a href="{l["url"]}">{E(l["name"])}</a></li>' for l in S["locations"])
    return f"""<footer class="site-footer"><div class="wrap">
  <div class="foot-grid">
    <div>
      <img src="/media/logo-night.svg" alt="Havok Restoration" width="160" height="36" style="width:160px;height:auto;margin-bottom:18px">
      <p style="margin:0;max-width:34ch">Water, fire, mold and storm restoration, run by local owners on one standard. When havoc strikes, we&rsquo;re ready&reg;.</p>
    </div>
    <div><h4>Locations</h4><ul>{locs}<li><a href="/locations/">Find a location</a></li></ul></div>
    <div><h4>Company</h4><ul><li><a href="/about/">Mission &amp; standard</a></li><li><a href="/about/#family">Habio &amp; Framewell</a></li><li><a href="/contact/">Contact</a></li><li><a href="mailto:{S['email']}">{S['email']}</a></li></ul></div>
    <div><h4>Legal &amp; SMS</h4><ul><li><a href="/privacy/">Privacy policy</a></li><li><a href="/terms/">Terms of use</a></li><li><a href="/sms-terms/">SMS terms</a></li><li><a href="/sms/">Text message program</a></li></ul></div>
  </div>
  <div class="foot-legal">
    <span>&copy; <span data-year>2026</span> {legal_line()}. Havok Restoration and When Havoc Strikes, We&rsquo;re Ready are trademarks of their owner. Each Havok location is independently owned and operated.</span>
    <span>Text STOP to opt out · HELP for help · <a href="/sms-terms/">SMS terms</a></span>
  </div>
</div></footer>"""


def page(path, title, desc, body, extra_head=""):
    canonical = S["domain"] + path
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#16212C">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Havok Restoration">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{S['domain']}/media/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/media/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@112..125,700..900&family=JetBrains+Mono:wght@400;500;600;700&family=Sora:wght@300;400;600&family=Nunito:wght@700&family=Playfair+Display:wght@600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css?v=1">
{extra_head}
</head>
<body>
{header(path)}
<main id="main">
{body}
</main>
{footer()}
<script id="havok-locations" type="application/json">{locs_json()}</script>
<script src="/assets/gsap.min.js" defer></script>
<script src="/assets/site.js?v=2" defer></script>
</body>
</html>
"""


def marquees():
    a = ["IICRC-trained crews", "Moisture mapped daily", "Thermal imaging on every water loss", "Photo-documented scope",
         "Insurance-ready reports", "Owner-run territories", "24/7 dispatch", "Job tracking you can see"]
    b = ["Bay Area · Livermore", "Bay Area · Oakland", "Bay Area · San Jose", "Bay Area · San Mateo",
         "Central PA · Johnstown", "Central PA · Altoona", "Central PA · State College", "San Diego", "Central Valley · Biohazard"]
    row = lambda items: "".join(f"<span>{E(i)}</span>" for i in items) * 2
    return f"""<div class="marquee" aria-hidden="true"><div class="marquee-track">{row(a)}</div></div>
<div class="marquee marquee--rev" aria-hidden="true"><div class="marquee-track">{row(b)}</div></div>"""


def locator(compact=False):
    return f"""<div>
  <form class="locator" data-locator aria-label="Find your Havok location">
    <label class="sr-only" for="zip{1 if compact else 2}">ZIP code</label>
    <input id="zip{1 if compact else 2}" name="zip" type="text" inputmode="numeric" autocomplete="postal-code" maxlength="5" placeholder="Enter your ZIP code" required>
    <button class="btn" type="submit" data-cursor="Locate">Find my location <span class="arrow">&rarr;</span></button>
  </form>
  <p class="locator-result" role="status" aria-live="polite"></p>
</div>"""


def loc_cards():
    out = []
    for l in S["locations"]:
        phone_dd = f'<dt>Dispatch</dt><dd><a href="tel:+1{"".join(c for c in l["phone"] if c.isdigit())}" data-cursor="Dispatch now">{l["phone"]}</a></dd>' if l["phone"] else ('<dt>Dispatch</dt><dd>On the location site</dd>' if l["url"] else '<dt>Contact</dt><dd>Through our contact page</dd>')
        call = f'<a class="btn btn--ghost" href="tel:+1{"".join(c for c in l["phone"] if c.isdigit())}" data-cursor="Dispatch now">Call {l["phone"]}</a>' if l["phone"] else ""
        out.append(f"""<article class="card loc tilt" data-reveal id="{l['slug']}">
  <div class="loc-img"><img src="{l['img']}" alt="{E(l['alt'])}" loading="lazy" decoding="async" width="1280" height="714"></div>
  <div class="loc-body">
    <span class="status">Open · Dispatch 24/7</span>
    <h3>{E(l['name'])}</h3>
    <dl><dt>Region</dt><dd>{E(l['region'])}</dd><dt>Serving</dt><dd>{E(l['areas'])}</dd>{phone_dd}</dl>
    <div class="actions">{f'<a class="btn" href="{l["url"]}" data-cursor="Live site">Visit location site <span class="arrow">&nearr;</span></a>' if l["url"] else '<a class="btn" href="/contact/" data-cursor="Contact">Contact this location <span class="arrow">&rarr;</span></a>'}{call}</div>
  </div>
</article>""")
    out.append("""<article class="card loc tilt" data-reveal>
  <div class="loc-img"><img src="/media/resto.webp" alt="Restored living room after a water loss (illustrative)" loading="lazy" decoding="async" width="1100" height="738"></div>
  <div class="loc-body">
    <span class="status soon">Next markets</span>
    <h3>Not in your area yet</h3>
    <p style="margin:0;color:var(--light-slate);font-size:.95rem">We open new Havok territories with local owners who run them. Tell us where you are and we&rsquo;ll point you to a contractor we trust, or talk with you about owning a Havok location.</p>
    <div class="actions"><a class="btn btn--ghost" href="/contact/" data-cursor="Contact">Contact us</a></div>
  </div>
</article>""")
    return "\n".join(out)


def consent_boxes(prefix):
    b = S["brand"]
    return f"""<label class="consent" for="{prefix}-sms-care">
  <input type="checkbox" id="{prefix}-sms-care" name="sms_consent_service" value="yes" data-sms>
  <span><strong>Job &amp; service texts (optional).</strong> By checking this box, I agree to receive text messages from {b} about my service request, including appointment and arrival updates, job status, document requests and billing notices, at the mobile number provided. Message frequency varies. Message and data rates may apply. Reply HELP for help, STOP to opt out. Consent is not a condition of purchase. See our <a href="/sms-terms/">SMS Terms</a> and <a href="/privacy/">Privacy Policy</a>.</span>
</label>
<label class="consent" for="{prefix}-sms-mkt">
  <input type="checkbox" id="{prefix}-sms-mkt" name="sms_consent_marketing" value="yes" data-sms>
  <span><strong>Seasonal tips &amp; offers (optional).</strong> By checking this box, I agree to receive recurring marketing text messages from {b}, such as storm-prep reminders, maintenance tips and promotions, at the mobile number provided. Up to 4 messages per month. Message and data rates may apply. Reply HELP for help, STOP to opt out. Consent is not a condition of purchase. See our <a href="/sms-terms/">SMS Terms</a> and <a href="/privacy/">Privacy Policy</a>.</span>
</label>"""


def form_attrs(kind, subject, success):
    action = S["form_endpoint"] or "#"
    return f'class="form" data-form="{kind}" action="{action}" method="post" data-mailto="{S["email"]}" data-subject="{E(subject)}" data-success="{E(success)}" novalidate'


# ---------------------------------------------------------------- pages

def home():
    body = f"""
<section class="hero"><div class="wrap hero-grid">
  <div class="hero-copy">
    <span class="eyebrow" data-reveal>Water · Fire · Mold · Storm</span>
    <h1><span class="line"><span>When havoc</span></span><span class="line"><span>strikes, we&rsquo;re</span></span><span class="line"><span class="amber">ready.</span></span></h1>
    <p class="lede" data-reveal>Havok Restoration is the local restoration company built on training and technology. Every location is run by an owner who lives there, works to one published standard, and shows you the job as it happens.</p>
    <div data-reveal>{locator(True)}</div>
    <div class="hero-meta" data-reveal>
      <div><b>24/7</b><span>Live dispatch</span></div>
      <div><b>4</b><span>Locations open</span></div>
      <div><b>1</b><span>Standard, everywhere</span></div>
    </div>
  </div>
  <div data-reveal>
    <div class="scan" data-cursor="View intensity">
      <img src="/media/bb-before.webp" alt="Kitchen after a water loss, before restoration (illustrative)" width="1264" height="848" fetchpriority="high">
      <img class="after" src="/media/bb-after.webp" alt="The same kitchen fully restored (illustrative)" width="1264" height="848" loading="eager">
      <span class="tag tag--a">Restored</span><span class="tag tag--b">Loss</span>
      <i class="bar" aria-hidden="true"></i><i class="corner c1"></i><i class="corner c2"></i>
    </div>
    <div class="scan-caption"><span>Scan · Kitchen water loss</span><span>Illustrative</span></div>
  </div>
</div></section>
{marquees()}

<section class="section"><div class="wrap">
  <div class="section-head">
    <span class="eyebrow" data-reveal>Our mission</span>
    <h2 data-reveal>Be the highest-rated restoration company in every market we serve.</h2>
    <p class="lede" data-reveal>Not the biggest. The one neighbors recommend. We get there with trained crews, clear money talk, and technology the customer can actually see.</p>
  </div>
  <div class="cards">
    <article class="card tilt" data-reveal><span class="num">01 / TRAINED</span><h3>Trained</h3><p>IICRC-certified technicians plus Havok&rsquo;s own field training. The same methods on every job, in every market.</p></article>
    <article class="card tilt" data-reveal><span class="num">02 / TRACKED</span><h3>Tracked</h3><p>Moisture readings, photos and job milestones logged as the work happens, so you and your adjuster see the same record.</p></article>
    <article class="card tilt" data-reveal><span class="num">03 / ON YOUR SIDE</span><h3>On your side</h3><p>Plain talk about insurance and money. We document the claim properly and explain your options before anything is signed.</p></article>
    <article class="card tilt" data-reveal><span class="num">04 / LOCAL</span><h3>Local</h3><p>Each territory is owner-run. The person accountable for your job lives in your area and answers for it.</p></article>
  </div>
</div></section>

<section class="section section--tight"><div class="wrap split">
  <figure class="frame" data-reveal style="margin:0"><img src="/media/thermal.webp" alt="Thermal camera reading showing hidden moisture in a wall (illustrative)" width="520" height="520" loading="lazy" decoding="async" style="aspect-ratio:1"><figcaption>Thermal scan · Hidden moisture</figcaption></figure>
  <div>
    <span class="eyebrow" data-reveal>The Havok Standard</span>
    <h2 data-reveal style="margin-top:18px">Restoration you can see.</h2>
    <p class="lede" data-reveal style="margin-top:18px">Every Havok location works to the same public standard. You&rsquo;ll know who is coming, what they found, what it costs and when it&rsquo;s dry, without having to chase anyone.</p>
    <ul class="list-check" data-reveal>
      <li><span><b>Fast, honest dispatch.</b> A real person answers, day or night, and tells you when a crew will arrive.</span></li>
      <li><span><b>Measured, not guessed.</b> Moisture mapping and thermal imaging set the scope and prove when the structure is dry.</span></li>
      <li><span><b>Documented for your claim.</b> Photos, readings and line-item scope your adjuster can follow.</span></li>
      <li><span><b>One team, start to finish.</b> Mitigation, cleaning and rebuild under one accountable owner.</span></li>
    </ul>
  </div>
</div></section>

<section class="section" id="family"><div class="wrap">
  <div class="section-head">
    <span class="eyebrow" data-reveal>The Havok family</span>
    <h2 data-reveal>Three brands. One standard.</h2>
  </div>
  <div class="family" data-reveal>
    <div><span class="tag">Mitigation &amp; restoration</span><span class="name">Havok Restoration</span><p>Water, fire, smoke, mold and storm damage. Emergency response, drying and restoration.</p></div>
    <div><span class="tag">A Havok Restoration company</span><span class="name habio">habio</span><p>Specialty cleaning and decon: hoarding, sewage, biohazard, odor and trauma scenes, handled with discretion and dignity.</p></div>
    <div><span class="tag">A Havok Restoration company</span><span class="name framewell">Framewell</span><p>Reconstruction. The rebuild after mitigation, so the job finishes with the team that started it.</p></div>
  </div>
</div></section>

<section class="section section--tight"><div class="wrap">
  <div class="section-head">
    <span class="eyebrow" data-reveal>Find a Havok location</span>
    <h2 data-reveal>Local owners. Live now.</h2>
  </div>
  <div class="loc-grid">{loc_cards()}</div>
</div></section>

<section class="cta-band"><img src="/media/dry.webp" alt="" loading="lazy" decoding="async"><div class="wrap">
  <span class="eyebrow">Water on the floor right now?</span>
  <h2>Stop the source. Then call us.</h2>
  <p class="lede">Shut off the water main if you can do it safely, keep clear of wet electrics, and take a few photos. Your local Havok team handles the rest.</p>
  <div class="hero-actions"><a class="btn" href="/locations/" data-cursor="Dispatch now">Find my location <span class="arrow">&rarr;</span></a><a class="btn btn--ghost" href="/sms/" data-cursor="Text updates">Get job updates by text</a></div>
</div></section>
"""
    org = """<script type="application/ld+json">{"@context":"https://schema.org","@type":"Organization","name":"Havok Restoration","url":"https://havokrestoration.com/","logo":"https://havokrestoration.com/media/logo-day.svg","slogan":"When Havoc Strikes, We're Ready","email":"%s","subOrganization":[{"@type":"HomeAndConstructionBusiness","name":"Havok Restoration Bay Area","url":"https://bayarea.havokrestoration.com/"},{"@type":"HomeAndConstructionBusiness","name":"Havok Restoration of Central PA","url":"https://centralpa.havokrestoration.com/","telephone":"+1-814-809-9833"},{"@type":"HomeAndConstructionBusiness","name":"Havok Restoration of San Diego"},{"@type":"HomeAndConstructionBusiness","name":"Havok Biohazard of Central Valley"}]}</script>""" % S["email"]
    return page("/", "Havok Restoration | Water, Fire, Mold & Storm Restoration", "Havok Restoration is the local restoration company built on training and technology. Find your Havok location for 24/7 water, fire, mold, storm and biohazard response.", body, org)


def about():
    body = f"""
<section class="page-hero"><div class="wrap">
  <span class="eyebrow">Mission &amp; standard</span>
  <h1>A different kind of restoration company.</h1>
  <p class="lede">Restoration has a trust problem. Homeowners meet a stranger on the worst day of their year, sign paperwork they don&rsquo;t understand, and wait weeks to learn what happened. Havok exists to fix that.</p>
</div></section>

<section class="section"><div class="wrap split">
  <div>
    <span class="eyebrow" data-reveal>Mission</span>
    <h2 data-reveal style="margin-top:18px">The highest-rated restoration company in every market we serve.</h2>
    <p class="lede" data-reveal style="margin-top:18px">We measure ourselves by what customers say after the job, not by how many trucks we run. Every policy, every tool and every hire is judged against one question: will this earn a five-star review from someone who had a bad week?</p>
  </div>
  <figure class="frame" data-reveal style="margin:0"><img src="/media/crew.webp" alt="Havok crew arriving at a home at dawn (illustrative)" width="1280" height="714" loading="lazy" decoding="async"><figcaption>Crew arrival · Illustrative</figcaption></figure>
</div></section>

<section class="section section--tight"><div class="wrap">
  <div class="section-head"><span class="eyebrow" data-reveal>What we promise</span><h2 data-reveal>How every Havok location works.</h2></div>
  <div class="cards">
    <article class="card tilt" data-reveal><span class="num">01</span><h3>We answer</h3><p>Live dispatch around the clock. You get a person, a plan and an arrival window, not a voicemail.</p></article>
    <article class="card tilt" data-reveal><span class="num">02</span><h3>We measure</h3><p>Moisture meters and thermal cameras on every water loss, logged daily until the structure is verified dry.</p></article>
    <article class="card tilt" data-reveal><span class="num">03</span><h3>We show you</h3><p>Photos, readings and milestones shared as the work happens, through job tracking you can open on your phone.</p></article>
    <article class="card tilt" data-reveal><span class="num">04</span><h3>We talk straight</h3><p>Clear scope, clear pricing, and honest advice on whether a claim makes sense before you file one.</p></article>
    <article class="card tilt" data-reveal><span class="num">05</span><h3>We finish</h3><p>Mitigation, specialty cleaning and rebuild under one owner, so nothing falls between contractors.</p></article>
    <article class="card tilt" data-reveal><span class="num">06</span><h3>We make it right</h3><p>If we miss the standard, the local owner owns it and fixes it. That&rsquo;s the deal in every territory.</p></article>
  </div>
</div></section>

<section class="section section--tight"><div class="wrap split split--rev">
  <div>
    <span class="eyebrow" data-reveal>Technology you can see</span>
    <h2 data-reveal style="margin-top:18px">Every job, on the record.</h2>
    <p class="lede" data-reveal style="margin-top:18px">Havok locations run projects on ProTrak, our job-tracking system. Readings, photos, approvals and schedule live in one place that the homeowner, the adjuster and the crew all see.</p>
    <ul class="list-check" data-reveal>
      <li><span><b>Mitigation track.</b> Moisture maps, equipment logs and dry-out verification.</span></li>
      <li><span><b>Claim track.</b> Scope, photos and documentation built for adjuster review.</span></li>
      <li><span><b>Buildback track.</b> Rebuild schedule, selections and sign-offs.</span></li>
    </ul>
  </div>
  <figure class="frame" data-reveal style="margin:0"><img src="/media/meter.webp" alt="Moisture meter reading on drywall (illustrative)" width="520" height="520" loading="lazy" decoding="async" style="aspect-ratio:1"><figcaption>Moisture reading · Logged daily</figcaption></figure>
</div></section>

<section class="section" id="family"><div class="wrap">
  <div class="section-head"><span class="eyebrow" data-reveal>The Havok family</span><h2 data-reveal>Three brands. One accountable owner.</h2><p class="lede" data-reveal>In each market, Havok, Habio and Framewell are operated by the same local Havok business, so one team is responsible from the first call to the final walkthrough.</p></div>
  <div class="family" data-reveal>
    <div><span class="tag">Mitigation &amp; restoration</span><span class="name">Havok Restoration</span><p>Water, fire, smoke, mold and storm damage.</p></div>
    <div><span class="tag">A Havok Restoration company</span><span class="name habio">habio</span><p>Specialty cleaning &amp; decon. Whatever happened here, we make it livable again.</p></div>
    <div><span class="tag">A Havok Restoration company</span><span class="name framewell">Framewell</span><p>Reconstruction and buildback.</p></div>
  </div>
</div></section>

<section class="cta-band"><img src="/media/resto.webp" alt="" loading="lazy" decoding="async"><div class="wrap">
  <span class="eyebrow">Need help now?</span><h2>Find your Havok location.</h2>
  <div class="hero-actions"><a class="btn" href="/locations/" data-cursor="Dispatch now">Find my location <span class="arrow">&rarr;</span></a></div>
</div></section>
"""
    return page("/about/", "Our Mission & the Havok Standard | Havok Restoration", "Havok Restoration's mission is to be the highest-rated restoration company in every market it serves. See the standard every Havok location works to.", body)


def locations():
    body = f"""
<section class="page-hero"><div class="wrap">
  <span class="eyebrow">Find a Havok location</span>
  <h1>Help from a local owner.</h1>
  <p class="lede">Enter your ZIP code and we&rsquo;ll route you to the Havok location that serves you, or call the location directly. Every location runs live dispatch 24/7.</p>
  {locator()}
</div></section>
<section class="section"><div class="wrap"><div class="loc-grid">{loc_cards()}</div></div></section>
"""
    return page("/locations/", "Find a Havok Restoration Location | Bay Area & Central PA", "Find your local Havok Restoration location. Havok serves the San Francisco Bay Area, San Diego, California's Central Valley and Central Pennsylvania with 24/7 water, fire, mold and storm response.", body)


def contact():
    locs = "".join(
        f'<li><b>{E(l["name"])}</b><br>{E(l["region"])}<br>'
        + (f'<a href="tel:+1{"".join(c for c in l["phone"] if c.isdigit())}">{l["phone"]}</a> · ' if l["phone"] else "")
        + f'<a href="{l["url"]}">{l["url"].replace("https://", "").rstrip("/")}</a></li>'
        for l in S["locations"]
    )
    addr = f'<li><b>Mail</b><br>{E(S["legal_name"])}<br>{E(S["address"])}</li>' if S["address"] else ""
    body = f"""
<section class="page-hero"><div class="wrap">
  <span class="eyebrow">Contact</span>
  <h1>Talk to Havok.</h1>
  <p class="lede">For emergency service, call your local location directly; they dispatch 24/7. For anything else, including partnerships, press and owning a Havok territory, send us a note.</p>
</div></section>
<section class="section"><div class="wrap split" style="align-items:start">
  <div class="panel" data-reveal>
    <form {form_attrs("contact", "Havok website contact", "Thanks. Your message is in, and a Havok team member will reply within one business day.")}>
      <div class="row">
        <label class="field">First name<input type="text" name="first_name" autocomplete="given-name" required></label>
        <label class="field">Last name<input type="text" name="last_name" autocomplete="family-name" required></label>
      </div>
      <div class="row">
        <label class="field">Email<input type="email" name="email" autocomplete="email" required></label>
        <label class="field">Mobile phone <span class="opt">(needed for texts)</span><input type="tel" name="phone" autocomplete="tel" inputmode="tel" pattern="[0-9()+.\\-\\s]{{10,}}"></label>
      </div>
      <div class="row">
        <label class="field">ZIP code<input type="text" name="zip" inputmode="numeric" autocomplete="postal-code" maxlength="5"></label>
        <label class="field">Topic<select name="topic"><option>Service question</option><option>Existing job</option><option>Insurance or adjuster</option><option>Partnership or referral</option><option>Own a Havok territory</option><option>Press</option><option>Other</option></select></label>
      </div>
      <label class="field">Message<textarea name="message" required></textarea></label>
      {consent_boxes("c")}
      <p class="form-note">Text messages are optional and not required to contact us or to buy any service. We never share or sell your mobile number or SMS consent. See our <a href="/privacy/">Privacy Policy</a>.</p>
      <button class="btn" type="submit" data-cursor="Send">Send message <span class="arrow">&rarr;</span></button>
      <div class="form-status" role="status" aria-live="polite"></div>
    </form>
  </div>
  <div data-reveal>
    <span class="eyebrow">Emergency? Call your location</span>
    <ul class="list-check" style="margin-top:20px">{locs}</ul>
    <span class="eyebrow" style="margin-top:44px">Company</span>
    <ul class="list-check" style="margin-top:20px"><li><b>Email</b><br><a href="mailto:{S['email']}">{S['email']}</a></li>{addr}<li><b>Text messages</b><br>Reply HELP to any Havok text for help, or STOP to opt out. <a href="/sms-terms/">SMS terms</a></li></ul>
  </div>
</div></section>
"""
    return page("/contact/", "Contact Havok Restoration", "Contact Havok Restoration. Call your local Havok location for 24/7 emergency service, or send us a message about partnerships, press or owning a territory.", body)


def sms():
    b = S["brand"]
    body = f"""
<section class="page-hero"><div class="wrap">
  <span class="eyebrow">Text message program</span>
  <h1>Job updates by text.</h1>
  <p class="lede">Customers of {b} locations can choose to get text messages about their job: arrival times, job status, document requests and billing notices. You can also opt in to occasional seasonal tips. Texting is always optional.</p>
</div></section>

<section class="section"><div class="wrap split" style="align-items:start">
  <div class="panel" data-reveal id="opt-in">
    <h3 style="margin-bottom:18px">Sign up for texts</h3>
    <form {form_attrs("sms", "Havok SMS opt-in", "You\u2019re signed up. We\u2019ll send a confirmation text. Reply STOP at any time to opt out.")}>
      <div class="row">
        <label class="field">First name<input type="text" name="first_name" autocomplete="given-name" required></label>
        <label class="field">Last name<input type="text" name="last_name" autocomplete="family-name" required></label>
      </div>
      <div class="row">
        <label class="field">Mobile phone<input type="tel" name="phone" autocomplete="tel" inputmode="tel" pattern="[0-9()+.\\-\\s]{{10,}}" required></label>
        <label class="field">ZIP code<input type="text" name="zip" inputmode="numeric" autocomplete="postal-code" maxlength="5" required></label>
      </div>
      {consent_boxes("s")}
      <p class="form-note">Check at least one box to receive texts. Consent is not required to purchase any service. We never share or sell your mobile number or SMS consent to third parties or affiliates for marketing.</p>
      <button class="btn" type="submit" data-cursor="Sign up">Sign up <span class="arrow">&rarr;</span></button>
      <div class="form-status" role="status" aria-live="polite"></div>
    </form>
  </div>
  <div class="prose" data-reveal>
    <h2 style="margin-top:0">Program details</h2>
    <table>
      <tr><th>Program</th><td>{b} Customer Texts</td></tr>
      <tr><th>Sender</th><td>{b} and its local locations (Havok Restoration Bay Area; Havok Restoration of Central PA; Havok Restoration of San Diego; Havok Biohazard of Central Valley), including their Habio and Framewell service lines</td></tr>
      <tr><th>Job &amp; service texts</th><td>Appointment confirmations and reminders, crew arrival updates, job status and milestones, requests for photos or documents, estimates, invoices and payment notices, satisfaction surveys. Frequency varies with your job.</td></tr>
      <tr><th>Tips &amp; offers</th><td>Seasonal storm and freeze prep, maintenance tips, promotions. Up to 4 messages per month. Separate opt-in.</td></tr>
      <tr><th>Cost</th><td>Message and data rates may apply. {b} does not charge for texts.</td></tr>
      <tr><th>Opt out</th><td>Reply <strong>STOP</strong> (or CANCEL, END, QUIT, UNSUBSCRIBE, STOPALL) at any time.</td></tr>
      <tr><th>Help</th><td>Reply <strong>HELP</strong>, email <a href="mailto:{S['email']}">{S['email']}</a>, or call your local location.</td></tr>
    </table>
    <h2>How you can opt in</h2>
    <ul>
      <li><strong>Online:</strong> the form on this page, or the optional text checkboxes on our <a href="/contact/">contact form</a> and our location websites.</li>
      <li><strong>By phone or on site:</strong> when you call or meet a Havok team member, they will ask whether you want job updates by text, read you the disclosure above, and record your answer before any text is sent.</li>
      <li><strong>By text:</strong> text <strong>START</strong> to your local Havok number.</li>
    </ul>
    <p>After you opt in, you&rsquo;ll get one confirmation message. Full terms: <a href="/sms-terms/">SMS Terms</a> · <a href="/privacy/">Privacy Policy</a>.</p>
  </div>
</div></section>

<section class="section section--tight"><div class="wrap split" style="align-items:start">
  <div>
    <span class="eyebrow" data-reveal>Sample messages</span>
    <h2 data-reveal style="margin-top:18px">What you&rsquo;ll receive.</h2>
  </div>
  <div class="bubbles" data-reveal>
    <div class="bubble"><small>Opt-in confirmation</small>Havok Restoration: You&rsquo;re subscribed to job and service texts. Msg frequency varies. Msg &amp; data rates may apply. Reply HELP for help, STOP to opt out.</div>
    <div class="bubble"><small>Arrival update</small>Havok Restoration: Hi Dana, your crew lead Marco is about 25 minutes out. Reply here with any access instructions. Reply STOP to opt out.</div>
    <div class="bubble"><small>Job status</small>Havok Restoration: Day 3 drying readings are in and your kitchen subfloor is down to 14%. View photos and readings: https://track.havokrestoration.com/j/7Q2K. Reply STOP to opt out.</div>
    <div class="bubble"><small>Seasonal tip (marketing opt-in only)</small>Havok Restoration: Hard freeze tonight. Open cabinet doors under sinks and let faucets drip on outside walls. Burst pipe? Call us 24/7. Reply STOP to opt out.</div>
    <div class="bubble"><small>HELP reply</small>Havok Restoration: For help, call your local Havok location or email {S['email']}. Msg frequency varies. Msg &amp; data rates may apply. Reply STOP to opt out.</div>
    <div class="bubble"><small>STOP reply</small>Havok Restoration: You&rsquo;ve been unsubscribed and will receive no further messages. Reply START to resubscribe.</div>
  </div>
</div></section>
"""
    return page("/sms/", "Text Message Program & Opt-In | Havok Restoration", "Sign up for optional job-update texts from Havok Restoration. Program details, sample messages, how to opt in, and how to opt out by replying STOP.", body)


def legal_page(path, title, desc, h1, toc, content):
    toc_html = "".join(f'<a href="#{i}">{E(t)}</a>' for i, t in toc)
    body = f"""
<section class="page-hero"><div class="wrap">
  <span class="eyebrow">Legal</span>
  <h1>{h1}</h1>
  <span class="updated">Last updated {S['updated']}</span>
</div></section>
<section class="section section--tight"><div class="wrap legal-layout">
  <nav class="toc" aria-label="On this page">{toc_html}</nav>
  <div class="prose">{content}</div>
</div></section>
"""
    return page(path, title, desc, body)


def sms_terms_block(h="h2"):
    b = S["brand"]
    return f"""
<{h} id="sms-program">SMS program</{h}>
<p>{b} (&ldquo;Havok,&rdquo; &ldquo;we,&rdquo; &ldquo;us&rdquo;) offers the <strong>{b} Customer Texts</strong> program. By opting in you agree to these SMS terms. The program has two parts, each with its own opt-in:</p>
<ul>
  <li><strong>Job &amp; service texts:</strong> appointment confirmations and reminders, crew arrival updates, job status and milestones, requests for photos or documents, estimates, invoices and payment notices, and satisfaction surveys related to work you requested. Message frequency varies with your job.</li>
  <li><strong>Tips &amp; offers:</strong> recurring marketing messages such as seasonal storm and freeze prep, maintenance tips and promotions. Up to 4 messages per month.</li>
</ul>
<{h} id="sms-optin">How you opt in</{h}>
<p>You opt in by checking an SMS consent box on our website or a Havok location website, by giving verbal consent to a Havok team member who reads you the program disclosure, or by texting START to a Havok number. Consent to receive text messages is <strong>not a condition of purchase</strong> of any goods or services. After you opt in you will receive a confirmation message.</p>
<{h} id="sms-optout">How to opt out</{h}>
<p>You can cancel at any time. Reply <strong>STOP</strong> to any message (CANCEL, END, QUIT, UNSUBSCRIBE and STOPALL also work). We will send one message confirming you are unsubscribed, and you will receive no further messages from that program unless you opt in again. To rejoin, reply START.</p>
<{h} id="sms-help">Help</{h}>
<p>Reply <strong>HELP</strong> to any message for help, email <a href="mailto:{S['email']}">{S['email']}</a>, or call your local Havok location (see <a href="/locations/">locations</a>).</p>
<{h} id="sms-rates">Message and data rates</{h}>
<p><strong>Message and data rates may apply</strong> for any messages sent to you from us and to us from you. Message frequency varies. If you have questions about your text or data plan, contact your wireless provider.</p>
<{h} id="sms-carriers">Carriers</{h}>
<p>Wireless carriers are not liable for delayed or undelivered messages. Delivery is subject to effective transmission from your wireless provider.</p>
<{h} id="sms-privacy">Privacy</{h}>
<p>We do not sell, rent or share your mobile phone number or SMS opt-in consent with third parties or affiliates for their marketing or promotional purposes. See our <a href="/privacy/">Privacy Policy</a>.</p>
<{h} id="sms-eligibility">Eligibility and changes</{h}>
<p>You must be the account holder or authorized user of the mobile number you provide and at least 18 years old. Tell us promptly if your number changes. We may change or end the program, or these terms, at any time; material changes will be posted on this page.</p>
"""


SMS_TOC = [("sms-program", "SMS program"), ("sms-optin", "How you opt in"), ("sms-optout", "How to opt out"), ("sms-help", "Help"),
           ("sms-rates", "Message & data rates"), ("sms-carriers", "Carriers"), ("sms-privacy", "Privacy"), ("sms-eligibility", "Eligibility & changes")]


def sms_terms():
    content = f'<p class="callout">Reply <strong>STOP</strong> to opt out at any time. Reply <strong>HELP</strong> for help. Message frequency varies. Message and data rates may apply.</p>' + sms_terms_block()
    return legal_page("/sms-terms/", "SMS Terms & Conditions | Havok Restoration", "Terms for the Havok Restoration text message program: what we send, message frequency, rates, how to opt out with STOP and get help with HELP.", "SMS terms &amp; conditions", SMS_TOC, content)


def terms():
    b = S["brand"]
    content = f"""
<h2 id="agreement">Agreement</h2>
<p>These Terms of Use govern your use of havokrestoration.com (the &ldquo;Site&rdquo;), operated by {E(S['legal_name'])} (&ldquo;Havok,&rdquo; &ldquo;we,&rdquo; &ldquo;us&rdquo;). By using the Site you agree to these terms. If you do not agree, please do not use the Site.</p>
<h2 id="locations">Independent locations</h2>
<p>Restoration services are performed by independently owned and operated Havok locations, each under its own written agreement with you. Information on this Site is general; the scope, price and terms of any job are set by the location that performs it.</p>
<h2 id="use">Using the Site</h2>
<p>You may use the Site for lawful, personal and business purposes. You agree not to misuse it, including by attempting to disrupt it, gain unauthorized access, scrape it at scale, or submit false information through our forms.</p>
<h2 id="content">Content and trademarks</h2>
<p>The Site&rsquo;s text, design, graphics and logos belong to Havok or its licensors. Havok Restoration, Habio, Framewell and &ldquo;When Havoc Strikes, We&rsquo;re Ready&rdquo; are trademarks of their owner. Some images are illustrative and do not depict a specific job.</p>
<h2 id="info">No professional advice</h2>
<p>Content about insurance, safety and repairs is general information, not legal, insurance or engineering advice. In an emergency that threatens life or safety, call 911.</p>
<h2 id="sms">Text messaging</h2>
<p>Our optional text message program is governed by the SMS terms below and on our <a href="/sms-terms/">SMS Terms</a> page.</p>
{sms_terms_block("h3")}
<h2 id="links">Third-party links</h2>
<p>The Site links to location websites and other sites. We are not responsible for content or practices of sites we do not operate.</p>
<h2 id="liability">Disclaimers and limitation of liability</h2>
<p>The Site is provided &ldquo;as is.&rdquo; To the fullest extent permitted by law, Havok disclaims all warranties about the Site and is not liable for indirect, incidental or consequential damages arising from your use of it.</p>
<h2 id="law">Governing law</h2>
<p>These terms are governed by the laws of the State of Utah, without regard to conflict-of-law rules.</p>
<h2 id="changes">Changes and contact</h2>
<p>We may update these terms by posting a new version here. Questions: <a href="mailto:{S['email']}">{S['email']}</a>{(' or ' + E(S['legal_name']) + ', ' + E(S['address'])) if S['address'] else ''}.</p>
"""
    toc = [("agreement", "Agreement"), ("locations", "Independent locations"), ("use", "Using the Site"), ("content", "Content & trademarks"),
           ("info", "No professional advice"), ("sms", "Text messaging"), ("links", "Third-party links"), ("liability", "Liability"), ("law", "Governing law"), ("changes", "Changes & contact")]
    return legal_page("/terms/", "Terms of Use | Havok Restoration", "Terms of use for havokrestoration.com, including the terms of the Havok Restoration text message program.", "Terms of use", toc, content)


def privacy():
    b = S["brand"]
    content = f"""
<p class="callout"><strong>The short version:</strong> we collect what you give us so we can help you, we don&rsquo;t sell your personal information, and we never share your mobile number or text message consent with anyone for their marketing.</p>
<h2 id="who">Who we are</h2>
<p>This policy covers havokrestoration.com and the {b} text message program, operated by {E(S['legal_name'])} (&ldquo;Havok,&rdquo; &ldquo;we,&rdquo; &ldquo;us&rdquo;), and the Havok locations that serve you (Havok Restoration Bay Area, Havok Restoration of Central PA, Havok Restoration of San Diego and Havok Biohazard of Central Valley, including their Habio and Framewell service lines).</p>
<h2 id="collect">Information we collect</h2>
<ul>
  <li><strong>Information you give us:</strong> name, email, phone number, ZIP code or property address, details and photos of your property loss, insurance information, and messages you send us.</li>
  <li><strong>Text message data:</strong> your mobile number, your opt-in and opt-out choices with date, time and source, and the messages exchanged.</li>
  <li><strong>Automatic data:</strong> device and browser type, pages viewed, referring site and approximate location from IP address, collected through cookies and similar tools.</li>
</ul>
<h2 id="use">How we use it</h2>
<ul>
  <li>To respond to you, route you to the right Havok location, and schedule and perform services.</li>
  <li>To send job and service messages you agreed to, and marketing messages only if you separately opted in.</li>
  <li>To document insurance claims at your request, process payments, and keep business records.</li>
  <li>To run, secure and improve the Site and our services, and to meet legal obligations.</li>
</ul>
<h2 id="sms">Mobile and SMS privacy</h2>
<p class="callout">No mobile information will be shared with third parties or affiliates for marketing or promotional purposes. Text messaging originator opt-in data and consent are excluded from all of the sharing categories below and will not be shared with any third parties, except service providers that deliver the messages for us (such as our SMS platform and wireless carriers).</p>
<p>You can opt out of texts at any time by replying STOP. See our <a href="/sms-terms/">SMS Terms</a>.</p>
<h2 id="share">How we share information</h2>
<p>We do not sell your personal information. We share it only:</p>
<ul>
  <li><strong>With the Havok location that serves you</strong>, so it can respond and perform the work.</li>
  <li><strong>With service providers</strong> who help us operate (website hosting, customer messaging, CRM and job-tracking software, payment processing), under contracts that limit their use of it.</li>
  <li><strong>With your insurer, adjuster or mortgage company</strong> when you ask us to work with them on your claim.</li>
  <li><strong>For legal reasons</strong>, such as complying with law or protecting rights and safety, or as part of a business transfer.</li>
</ul>
<h2 id="cookies">Cookies and analytics</h2>
<p>We use cookies and similar tools to keep the Site working and to understand how it is used. You can block cookies in your browser; parts of the Site may not work as intended. We honor Global Privacy Control signals as a request to opt out of any sale or sharing for targeted advertising.</p>
<h2 id="retention">Retention and security</h2>
<p>We keep information as long as needed to provide services, keep required business and job records, and resolve disputes. We use reasonable administrative, technical and physical safeguards, but no system is perfectly secure.</p>
<h2 id="rights">Your choices and rights</h2>
<p>You can ask to access, correct or delete your personal information, and opt out of marketing at any time. Residents of California and other states with privacy laws may have additional rights, including to know what we collect and to not be discriminated against for using these rights. To make a request, email <a href="mailto:{S['privacy_email']}">{S['privacy_email']}</a>. We will verify your request and respond within the time the law requires.</p>
<h2 id="children">Children</h2>
<p>The Site is not directed to children under 13, and we do not knowingly collect their information.</p>
<h2 id="changes">Changes and contact</h2>
<p>We may update this policy by posting a new version with a new date. Questions: <a href="mailto:{S['privacy_email']}">{S['privacy_email']}</a>{(', or ' + E(S['legal_name']) + ', ' + E(S['address'])) if S['address'] else ''}.</p>
"""
    toc = [("who", "Who we are"), ("collect", "What we collect"), ("use", "How we use it"), ("sms", "Mobile & SMS privacy"), ("share", "How we share"),
           ("cookies", "Cookies"), ("retention", "Retention & security"), ("rights", "Your rights"), ("children", "Children"), ("changes", "Changes & contact")]
    return legal_page("/privacy/", "Privacy Policy | Havok Restoration", "How Havok Restoration collects, uses and protects your information. We never share your mobile number or SMS consent with third parties for marketing.", "Privacy policy", toc, content)


def not_found():
    body = """<section class="page-hero" style="border:0"><div class="wrap">
  <span class="eyebrow">Error 404</span><h1>Nothing here.</h1>
  <p class="lede">That page doesn&rsquo;t exist. If you need help with damage right now, find your local Havok location.</p>
  <div class="hero-actions"><a class="btn" href="/locations/">Find my location <span class="arrow">&rarr;</span></a><a class="btn btn--ghost" href="/">Home</a></div>
</div></section>"""
    return page("/404", "Page not found | Havok Restoration", "Page not found.", body)


PAGES = {
    "index.html": home,
    "about/index.html": about,
    "locations/index.html": locations,
    "contact/index.html": contact,
    "sms/index.html": sms,
    "privacy/index.html": privacy,
    "terms/index.html": terms,
    "sms-terms/index.html": sms_terms,
    "404.html": not_found,
}

if __name__ == "__main__":
    for rel, fn in PAGES.items():
        out = ROOT / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(fn(), encoding="utf-8")
        print("wrote", rel)
    urls = [p for p in PAGES if p != "404.html"]
    sm = "".join(f"<url><loc>{S['domain']}/{p.replace('index.html', '')}</loc><lastmod>2026-12-16</lastmod></url>" for p in urls)
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {S['domain']}/sitemap.xml\n")
    print("wrote sitemap.xml, robots.txt")
