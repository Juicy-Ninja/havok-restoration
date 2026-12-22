#!/usr/bin/env python3
"""Builds the three Delaware home page concepts. Run: python3 build.py"""
import json, pathlib
HERE = pathlib.Path(__file__).parent
TEL, PHONE, MAIL = "tel:+13025878754", "(302) 587-8754", "Delaware@HavokRestoration.com"
AREAS = ["Wilmington", "Newark", "Bear", "Glasgow", "Middletown", "Dover", "Delaware Beaches"]
CALL = f'<a class="btn go" href="{TEL}">Call {PHONE}</a>'

def page(slug, title, desc, logo, css, body, js=""):
    nav = '<a href="#services">Services</a><a href="#process">How it works</a><a href="#insurance">Insurance</a><a href="#areas">Areas</a><a href="#questions">Questions</a>'
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="claude:search" content="{desc}">
<meta name="description" content="Water damage, sewage cleanup, structural drying and storm damage restoration across Delaware. Call {PHONE}, day or night.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,500..900&family=Sora:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="de.css">
<style>{css}</style>
</head>
<body>
<div class="bar"><div class="w"><span>Crews on call 24/7 across Delaware</span><span class="x">Homes and businesses. Free estimates, in person or by video.</span></div></div>
<header class="top"><div class="w"><a class="logo" href="#top"><img src="img/logo-{logo}.svg" alt="Havok Restoration" width="164" height="37"><small>of Delaware</small></a><nav aria-label="Primary">{nav}</nav>{CALL}</div></header>
<main id="top">{body}</main>
<footer><div class="w"><div class="g">
<div><a class="logo" href="#top"><img src="img/logo-night.svg" alt="Havok Restoration" width="190" height="43"></a><p>Havok Restoration of Delaware</p><a class="big" href="{TEL}">{PHONE}</a><p><a href="mailto:{MAIL}" style="overflow-wrap:anywhere">{MAIL}</a></p></div>
<div><h3>Services</h3><ul><li>Water mitigation</li><li>Sewage cleanup</li><li>Structural dry-out</li><li>Storm damage</li><li>Fire and smoke</li><li>Mold</li></ul></div>
<div><h3>Areas</h3><ul>{"".join(f"<li>{a}</li>" for a in AREAS)}</ul></div>
<div><h3>Good to know</h3><ul><li>Insurance claim help</li><li>Financing and payment options</li><li>Residential and commercial</li><li><a href="https://havokrestoration.com">HavokRestoration.com</a></li></ul></div>
</div><div class="end"><span>When Havoc Strikes, We&rsquo;re Ready&reg;</span><span>Concept for review. Photos are illustrative, not Delaware job photos.</span></div></div></footer>
<div class="callbar"><a class="btn go" href="{TEL}">Call {PHONE}</a><a class="btn line" href="#start">Get help</a></div>
<script src="de.js"></script>
{f"<script>{{{js}}}</script>" if js else ""}
</body></html>'''
    (HERE / f"{slug}.html").write_text(html, encoding="utf-8")

def form(kind=True, cta="Request a call back"):
    opts = "".join(f"<option>{o}</option>" for o in ["Water or burst pipe", "Sewage backup", "Something needs drying", "Storm damage", "Something else"])
    sel = f'<div style="margin-bottom:14px"><label for="what">What happened?</label><select id="what">{opts}</select></div>' if kind else ""
    return f'''<form class="f" data-form>{sel}<div class="two"><div><label for="zip">ZIP or address</label><input id="zip" autocomplete="street-address" required></div><div><label for="tel">Phone</label><input id="tel" type="tel" autocomplete="tel" required></div></div>
<button class="btn go">{cta}</button><p class="note">Water still coming in? Calling is faster: <a href="{TEL}"><b>{PHONE}</b></a></p><p class="sent" role="status" hidden>This is a design preview, so nothing was sent. If you need help now, call {PHONE}.</p></form>'''

def faq(items):
    return '<div class="faq">' + "".join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(items)) + "</div>"

Q = [
 ("Will my insurance cover it?", "It depends on where the water came from. A pipe that bursts suddenly is commonly covered. Sewer backup usually needs an add-on to your policy, and rising flood water needs separate flood insurance. We document the damage and help you work through the claim with your carrier."),
 ("Can I wait until morning?", "Try not to. Mold can start growing on damp materials within 24 to 48 hours, and water keeps moving into walls and floors until it is removed. The line is answered day and night."),
 ("Is it safe to clean up sewage myself?", "Keep people and pets out of it. Sewage carries bacteria and viruses, and soft materials that soaked it up usually have to be thrown away. Close the door, stop using water in the house, and call."),
 ("What does an estimate cost?", "Nothing. Estimates are free, and we can do them in person or over a video call."),
 ("Do you work on commercial buildings?", "Yes. We work for homeowners, business owners, property managers, hotels and vacation rentals, health care facilities and public agencies."),
]

# ------------------------------------------------------------------ A: Dispatch
A_CSS = '''
:root{--bg:var(--navy);--ink:var(--paper);--soft:var(--mist);--rule:rgba(169,187,199,.2);--field:rgba(169,187,199,.4);--fieldbg:var(--navy);--mark:var(--amber)}
.hero{position:relative;isolation:isolate;padding:clamp(48px,5.5vw,84px) 0 clamp(56px,6vw,96px)}
.hero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:60% 60%;z-index:-2}
.hero::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,rgba(22,33,44,.86),rgba(22,33,44,.42) 60%,rgba(22,33,44,.7)),linear-gradient(0deg,var(--navy),transparent 30%)}
.hero .w{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,560px);gap:48px 72px;align-items:center}
.hero .lead{margin:26px 0 30px;color:#D9E2E8}
.desk{background:var(--navy2);border-radius:6px;padding:28px;box-shadow:0 30px 80px rgba(4,8,12,.55)}
.desk h2{font-size:26px;margin-bottom:18px}
.pick{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin-bottom:20px}
.pick button{position:relative;aspect-ratio:1/1.12;padding:0;border:0;border-radius:var(--r);overflow:hidden;background:#000}
.pick img{width:100%;height:100%;object-fit:cover;opacity:.62;transition:opacity .2s}
.pick span{position:absolute;inset:auto 0 0;padding:28px 8px 9px;font-weight:600;font-size:14px;line-height:1.2;text-align:left;background:linear-gradient(0deg,rgba(10,16,22,.95),transparent)}
.pick button:hover img{opacity:.85}.pick [aria-pressed=true]{outline:3px solid var(--amber);outline-offset:0}.pick [aria-pressed=true] img{opacity:1}
.do{min-height:132px;margin-bottom:18px}.do b{display:block;margin-bottom:6px;font-size:17px}.do li{position:relative;padding-left:20px;font-size:15px;line-height:1.55;color:#D9E2E8;margin-bottom:3px}.do li::before{content:"";position:absolute;left:2px;top:.6em;width:7px;height:7px;background:var(--amber);transform:rotate(45deg)}
.bento{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));grid-auto-rows:300px;gap:12px}
.bento article{position:relative;overflow:hidden;border-radius:var(--r);display:flex;flex-direction:column;justify-content:flex-end;padding:26px;isolation:isolate}
.bento img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2}.bento article::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(0deg,rgba(12,19,26,.94) 8%,rgba(12,19,26,.6) 46%,rgba(12,19,26,.05) 85%)}
.bento p{margin-top:8px;font-size:15px;line-height:1.55;color:#DCE4E9;max-width:52ch}
.bento .xl{grid-column:span 4;grid-row:span 2}.bento .xl h3{font-size:clamp(30px,3.6vw,50px)}.bento .xl p{font-size:17px}.bento .m{grid-column:span 2}.bento .l{grid-column:span 3}
.also{grid-column:span 3;background:var(--amber);color:var(--amber-ink)}.bento .also::before{content:none}.bento .also p{color:inherit}
.scan{background:var(--navy2)}.view{position:relative;aspect-ratio:1152/760;overflow:hidden;border-radius:var(--r);touch-action:pan-y}
.view img{width:100%;height:100%;object-fit:cover}
.heat{position:absolute;inset:0;clip-path:inset(0 0 0 var(--x,46%));background:radial-gradient(34% 46% at 22% 92%,#F7E27A 0,#F08B2E 26%,#B83A6B 52%,transparent 78%),radial-gradient(26% 60% at 74% 98%,#F9EFA0 0,#F39A2F 22%,#C2406A 48%,transparent 76%),radial-gradient(12% 40% at 60% 40%,#D0506B 0,transparent 80%),linear-gradient(180deg,#1B2A6B,#3A2C86 60%,#6B2E8C);}
.heat::after{content:"";position:absolute;inset:0;background:url(img/room.webp) center/cover;mix-blend-mode:luminosity;opacity:.38}
.cut{position:absolute;top:0;bottom:0;left:var(--x,46%);width:3px;margin-left:-1px;background:var(--paper)}.cut::after{content:"\\2194";position:absolute;top:50%;left:50%;width:48px;height:48px;margin:-24px;display:grid;place-items:center;background:var(--paper);color:var(--navy);border-radius:50%;font-size:22px}
.view input{position:absolute;inset:0;width:100%;height:100%;margin:0;opacity:0;cursor:ew-resize}.view:focus-within{outline:3px solid var(--amber);outline-offset:3px}
.tag{position:absolute;top:16px;padding:6px 12px;font-weight:600;font-size:14px;background:var(--navy);border-radius:var(--r)}
.scan .w{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:40px 64px;align-items:center}.scan p{margin-top:20px}.scan small{display:block;margin-top:10px;font-size:13px;color:var(--soft)}
.steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;counter-reset:s}.steps li{counter-increment:s;padding:26px 32px 0 0;border-top:4px solid var(--amber)}.steps li::before{content:counter(s);display:block;font:800 56px/1 var(--disp);margin-bottom:18px}.steps p{margin-top:10px;color:var(--soft);padding-right:12px}
.cov{border-top:1px solid var(--rule)}.cov li{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,7fr);gap:8px 32px;padding:24px 0;border-bottom:1px solid var(--rule)}.cov p{color:var(--soft)}
.towns{display:flex;flex-wrap:wrap;gap:6px 34px;font:800 clamp(26px,3.7vw,52px)/1.15 var(--disp);text-transform:uppercase;letter-spacing:-.018em}
.end-cta{background:var(--amber);color:var(--amber-ink)}.end-cta .w{display:flex;flex-wrap:wrap;gap:28px 48px;justify-content:space-between;align-items:center;padding-block:64px}.end-cta h2{max-width:15ch}.end-cta .btn{background:var(--navy);color:var(--paper);min-height:64px;font-size:19px;padding-inline:32px}
@media(max-width:1020px){.hero .w,.scan .w{grid-template-columns:minmax(0,1fr)}.bento{grid-auto-rows:280px}.bento .xl{grid-column:1/-1;grid-row:span 1}.bento .m,.bento .l,.also{grid-column:span 3}}
@media(max-width:620px){.bento{grid-auto-rows:minmax(250px,auto)}.bento article::before{background:linear-gradient(0deg,rgba(12,19,26,.95) 20%,rgba(12,19,26,.72) 60%,rgba(12,19,26,.2))}.bento .m,.bento .l,.also{grid-column:1/-1}.steps{grid-template-columns:minmax(0,1fr);gap:36px}.cov li{grid-template-columns:minmax(0,1fr)}.desk{padding:20px}.pick{grid-template-columns:1fr 1fr}.pick button{aspect-ratio:1.7}}
'''
A_BODY = f'''
<section class="hero"><img src="img/night-van.webp" alt="" fetchpriority="high"><div class="w">
<div><h1>Water in the house? Call Havok.</h1><p class="lead">Burst pipes, sewage backups, soaked floors and storm damage. A Delaware crew pumps it out, dries the structure and restores what got wet.</p><div class="btns">{CALL}<a class="btn line" href="#services">See what we handle</a></div></div>
<div class="desk" id="start"><h2>What are you looking at?</h2>
<div class="pick" role="group" aria-label="Type of damage"><button type="button" aria-pressed="true" data-k="water"><img src="img/water.webp" alt=""><span>Water</span></button><button type="button" aria-pressed="false" data-k="sewage"><img src="img/sewage.webp" alt=""><span>Sewage</span></button><button type="button" aria-pressed="false" data-k="dry"><img src="img/fans.webp" alt=""><span>Needs drying</span></button><button type="button" aria-pressed="false" data-k="storm"><img src="img/storm.webp" alt=""><span>Storm</span></button></div>
<div class="do" id="do" aria-live="polite"></div>{form(False)}</div>
</div></section>
<section class="sec" id="services"><div class="w"><div class="head"><h2>Four jobs, one crew</h2><p class="lead">A burst pipe needs drying. A storm can back up a drain. One crew handles all of it, from the first pump to the final reading.</p></div>
<div class="bento">
<article class="xl"><img src="img/water.webp" alt="Living room with standing water across the floor" loading="lazy"><h3>Water mitigation</h3><p>Burst and frozen pipes, failed water heaters, appliance leaks and flooded basements. We remove the standing water, find where it travelled and stop the damage from spreading.</p></article>
<article class="m"><img src="img/sewage.webp" alt="Technicians in protective gear extracting sewage from a basement" loading="lazy"><h3>Sewage spill cleanup</h3><p>Extraction, removal of soaked materials, disinfection and drying.</p></article>
<article class="m"><img src="img/drying.webp" alt="Air movers and a dehumidifier drying a living room" loading="lazy"><h3>Dry-out</h3><p>Air movers and dehumidifiers, checked with moisture meters until it reads dry.</p></article>
<article class="l"><img src="img/storm.webp" alt="House with a tarped roof and a fallen tree after a storm" loading="lazy"><h3>Storm and weather damage</h3><p>Wind, rain, coastal flooding and nor&rsquo;easters. We dry it, clean it and restore it.</p></article>
<article class="also"><h3>Fire, smoke or mold?</h3><p>We handle those too, for homes and businesses.</p><p><a href="{TEL}"><b>Call {PHONE}</b></a></p></article>
</div></div></section>
<section class="scan sec"><div class="w"><div><div class="view" id="view"><img src="img/room.webp" alt="A living room wall that looks dry" loading="lazy"><div class="heat"></div><div class="cut"></div><span class="tag" style="left:16px">What you see</span><span class="tag" style="right:16px">What the camera sees</span><input type="range" min="4" max="96" value="46" aria-label="Compare the room with a thermal view"></div><small>Illustration of a thermal scan, not a job photo.</small></div>
<div><h2>A dry-looking wall can still be wet</h2><p class="lead">Water travels behind baseboards and under floors. We use thermal cameras and moisture meters to find it, so nothing gets sealed up wet.</p></div></div></section>
<section class="sec" id="process"><div class="w"><div class="head"><h2>What happens after you call</h2></div><ol class="steps"><li><h3>You get an estimate</h3><p>Free, in person or by video. If water is still coming in, we start by helping you stop it.</p></li><li><h3>We walk the damage with you</h3><p>You get the scope of work, a start date, a completion date and a straight read on whether insurance is likely to cover it.</p></li><li><h3>We clean, dry and restore</h3><p>Extraction, drying, disinfection and repair, until the property is safe to use again.</p></li></ol></div></section>
<section class="sec" id="insurance" style="background:var(--navy2)"><div class="w split"><div><h2>Insurance looks at where the water came from</h2><p class="lead" style="margin-top:20px">We document the damage and help you through the claim. Your policy has the final word.</p></div><ul class="cov"><li><h3>A pipe burst</h3><p>Sudden leaks and burst pipes are commonly covered under a homeowners policy.</p></li><li><h3>A drain backed up</h3><p>Usually covered only if you added sewer or drain backup to your policy.</p></li><li><h3>A creek or the bay rose</h3><p>Not covered by a standard homeowners policy. This takes separate flood insurance.</p></li></ul></div></section>
<section class="sec" id="areas"><div class="w"><h2 style="font-size:clamp(20px,1.9vw,26px);margin-bottom:26px;color:var(--soft)">On call in</h2><ul class="towns">{"".join(f"<li>{a}</li>" for a in AREAS)}</ul></div></section>
<section class="sec" id="questions" style="padding-top:0"><div class="w split"><h2>Straight answers</h2>{faq(Q)}</div></section>
<section class="end-cta"><div class="w"><h2>Every hour it sits, it spreads</h2><a class="btn" href="{TEL}">Call {PHONE}</a></div></section>'''
A_JS = '''
const T={water:['Do this while you wait',['Shut off the main water valve.','Stay out of standing water near outlets or the breaker panel.','Take photos before you move anything.']],
sewage:['Do this while you wait',['Keep people and pets out of the room.','Stop running water and flushing toilets.','Turn off the heating and air so it does not spread the smell.']],
dry:['Do this while you wait',['Lift rugs and furniture off the wet floor.','Leave wet walls uncovered. Paint and trim trap moisture.','Note when it got wet. We will ask.']],
storm:['Do this while you wait',['Stay clear of downed lines and sagging ceilings.','Move valuables away from the leak.','Photograph the damage from the ground, not the roof.']]};
const box=document.getElementById('do'),bs=[...document.querySelectorAll('.pick button')];
const show=k=>{box.innerHTML='<b>'+T[k][0]+'</b><ul>'+T[k][1].map(x=>'<li>'+x+'</li>').join('')+'</ul>';bs.forEach(b=>b.setAttribute('aria-pressed',b.dataset.k===k))};
bs.forEach(b=>b.onclick=()=>show(b.dataset.k));show('water');
const v=document.getElementById('view');v.querySelector('input').oninput=e=>v.style.setProperty('--x',e.target.value+'%');
'''

# ------------------------------------------------------------------ B: Waterline
B_CSS = '''
:root{--bg:#fff;--ink:var(--navy);--soft:#4A5D6D;--rule:#D5DDE2;--field:#8FA1AE;--fieldbg:#fff;--mark:var(--rust);--focus:var(--rust)}
.tank{height:420vh;position:relative}
.stage{position:sticky;top:77px;height:calc(100vh - 77px);min-height:520px;overflow:hidden;background:var(--navy);color:#fff}
.stage>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.stage .dry{opacity:var(--dry,0)}
.stage::before{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(90deg,rgba(14,22,30,.72),rgba(14,22,30,.1) 70%)}
.water{position:absolute;left:0;right:0;bottom:0;height:120%;z-index:2;transform:translateY(calc(var(--drop,.36)*100%));will-change:transform;pointer-events:none}
.water svg{position:absolute;bottom:calc(100% - 2px);left:0;width:200%;max-width:none;height:34px;animation:sway 9s linear infinite}@keyframes sway{to{transform:translateX(-50%)}}
.water div{height:100%;background:linear-gradient(180deg,rgba(86,146,178,.80),rgba(32,72,98,.90) 40%,rgba(16,40,58,.95))}
.say{position:absolute;inset:0;z-index:3;display:grid;align-items:end;padding-bottom:clamp(40px,9vh,96px)}
.say .w{position:relative;display:grid}.say .p{grid-area:1/1;align-self:end;max-width:760px;opacity:0;visibility:hidden;transition:opacity .35s,visibility .35s}.say .p.on{opacity:1;visibility:visible}
.say h1{font-size:clamp(42px,7vw,104px);line-height:.92}.say h2{font-size:clamp(38px,5.6vw,80px)}.say .lead{color:#fff;margin:22px 0 28px}
.gauge{position:absolute;z-index:4;right:max(24px,calc((100vw - 1280px)/2));top:12%;bottom:12%;width:92px;border-right:2px solid rgba(255,255,255,.75);display:flex;flex-direction:column;justify-content:space-between;font-weight:600;font-size:15px;text-align:right}
.gauge span{padding-right:18px;position:relative;opacity:.72;transition:opacity .3s}.gauge span::after{content:"";position:absolute;right:0;top:50%;width:10px;height:2px;background:#fff}.gauge .on{opacity:1}.gauge i{position:absolute;right:-9px;width:16px;height:16px;margin-top:-8px;border-radius:50%;background:var(--amber);top:calc(var(--p,0)*100%)}
.jobs{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:64px;align-items:stretch}
.jobs [role=tab]{display:block;width:100%;padding:18px 0;border:0;border-bottom:1px solid var(--rule);background:none;text-align:left;font:800 clamp(28px,3.9vw,56px)/1 var(--disp);text-transform:uppercase;letter-spacing:-.018em;color:#6D7F8D;transition:color .2s}
.jobs [role=tab]:hover{color:var(--ink)}.jobs [aria-selected=true]{color:var(--ink);border-color:var(--amber);border-bottom-width:4px;padding-bottom:15px}
.jobs .also{margin-top:26px;color:var(--soft)}
.pane{display:flex;flex-direction:column}.pane img{width:100%;height:400px;object-fit:cover;border-radius:var(--r)}.pane p{margin-top:22px;font-size:18px;line-height:1.6}.pane[hidden]{display:none}
.log{background:var(--slate);color:#fff;--soft:#D3DEE6}.log .w{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:48px 72px;align-items:center}.log .lead{margin-top:20px}
.log svg{width:100%;height:auto;overflow:visible;font:600 15px var(--body)}.log small{display:block;margin-top:14px;font-size:13px;color:var(--soft)}
.two-up{display:grid;grid-template-columns:1fr 1fr}.two-up article{padding:clamp(40px,5vw,80px) clamp(20px,5vw,80px)}.two-up article:first-child{background:#E8EEF2}.two-up article:last-child{background:var(--sky)}.two-up p{margin-top:16px;max-width:46ch}.two-up li{margin-top:10px;font-weight:600}.two-up ul{margin-top:18px}
.row3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:48px}.row3 p{margin-top:12px;color:var(--soft)}.row3 h3{padding-top:20px;border-top:4px solid var(--navy)}
.go-sec{background:var(--navy);color:var(--paper);--soft:var(--mist);--field:rgba(169,187,199,.45);--fieldbg:var(--navy2);--focus:var(--amber)}.go-sec .towns{margin-top:28px;color:var(--mist);font-size:18px;line-height:1.7}.go-sec .towns b{color:var(--paper);font-weight:600}
@media(max-width:820px){.stage{top:67px;height:calc(100svh - 67px - 72px)}.gauge{width:auto;right:20px;top:5%;bottom:auto;height:170px;font-size:13px}.jobs{gap:32px}.jobs,.log .w,.two-up,.row3{grid-template-columns:minmax(0,1fr)}.pane img{height:260px}.say .lead{margin:16px 0 20px;font-size:16px}.tank{height:360vh}}
@media(prefers-reduced-motion:reduce){.say .p{transition:none}}
'''
def phase(i, tag, h, p, extra=""):
    return f'<div class="p{" on" if i == 0 else ""}" data-p="{i}"><{tag}>{h}</{tag}><p class="lead">{p}</p>{extra}</div>'
B_BODY = f'''
<section class="tank" id="tank"><div class="stage" id="stage"><img src="img/flood-before.webp" alt="Finished basement with water across the floor" fetchpriority="high"><img class="dry" src="img/flood-after.webp" alt=""><div class="water" aria-hidden="true"><svg viewBox="0 0 2400 34" preserveAspectRatio="none"><path fill="rgba(86,146,178,.80)" d="M0 34V18Q150 0 300 18T600 18T900 18T1200 18T1500 18T1800 18T2100 18T2400 18V34Z"/></svg><div></div></div>
<div class="say"><div class="w">
{phase(0,"h1","The water goes. The house stays.","Water, sewage and storm cleanup for Delaware homes and businesses. Crews on call day and night.",f'<div class="btns">{CALL}<a class="btn line" href="#start">Request a call back</a></div>')}
{phase(1,"h2","First, get it out","We stop the source and pump out standing water before it soaks further into floors and walls.")}
{phase(2,"h2","Then dry what you can&rsquo;t see","Air movers and dehumidifiers run while we meter the framing, subfloor and drywall.")}
{phase(3,"h2","Then make it livable again","We clean, disinfect and repair, so you get the room back and not a project.")}
</div></div>
<div class="gauge" aria-hidden="true"><span class="on">Flooded</span><span>Pumped</span><span>Drying</span><span>Dry</span><i></i></div></div></section>
<section class="sec" id="services"><div class="w"><div class="head"><h2>What we clean up</h2><p class="lead">One local crew for all of it, at home or at work.</p></div>
<div class="jobs"><div><div role="tablist" aria-orientation="vertical" aria-label="Services">{"".join(f'<button role="tab" id="t{i}" aria-controls="p{i}" aria-selected="{"true" if i==0 else "false"}" tabindex="{0 if i==0 else -1}">{n}</button>' for i,n in enumerate(["Water","Sewage","Dry-out","Storms"]))}</div><p class="also">We also restore fire, smoke and mold damage. Call the same number.</p></div>
<div>{"".join(f'<div class="pane" role="tabpanel" id="p{i}" aria-labelledby="t{i}"{"" if i==0 else " hidden"}><img src="img/{im}.webp" alt="{alt}"><p>{tx}</p></div>' for i,(im,alt,tx) in enumerate([
("pipe","A burst copper pipe spraying water","Burst and frozen pipes, water heaters, appliance leaks and flooded basements. We pull the water out, find where it travelled and stop the damage there."),
("sewage","Technicians in protective gear extracting sewage from a basement","A backed-up drain is a health hazard, so we treat it like one. We extract it, remove what soaked it up, then disinfect and dry the space."),
("fans","Air movers and a dehumidifier in a living room","Someone already mopped up, but the floor still feels soft or the room smells damp? We find the hidden moisture and dry the structure properly."),
("storm","House with a tarped roof and a fallen tree","Wind, driving rain, coastal flooding and nor&rsquo;easters. We dry and clean what the weather got into, then restore the damage.")]))}</div></div></div></section>
<section class="log sec" id="process"><div class="w"><div><h2>Dry is a number, not a feeling</h2><p class="lead">We take a reading from a part of your home that never got wet. That is the target. Equipment stays until the wet areas match it.</p></div>
<figure style="margin:0"><svg viewBox="0 0 640 330" role="img" aria-label="Example chart: subfloor moisture falls over five days until it reaches the dry target"><g stroke="rgba(255,255,255,.18)"><path d="M0 40H640M0 105H640M0 170H640"/></g><path d="M0 235H640" stroke="#D4892F" stroke-width="3" stroke-dasharray="9 7"/><path d="M20 40C90 62 110 92 170 118S270 168 320 186S420 216 470 224S580 233 620 234V290H20Z" fill="rgba(140,195,230,.28)"/><path d="M20 40C90 62 110 92 170 118S270 168 320 186S420 216 470 224S580 233 620 234" fill="none" stroke="#8CC3E6" stroke-width="5"/><g fill="#fff"><circle cx="20" cy="40" r="8"/><circle cx="170" cy="118" r="8"/><circle cx="320" cy="186" r="8"/><circle cx="470" cy="224" r="8"/><circle cx="620" cy="234" r="8"/><text x="40" y="36">Soaked subfloor</text><text x="8" y="322">Day 1</text><text x="150" y="322">Day 2</text><text x="298" y="322">Day 3</text><text x="448" y="322">Day 4</text><text x="640" y="322" text-anchor="end">Day 5</text></g><text x="8" y="262" fill="#F2B56B">Dry target</text></svg><small>Example only. How long yours takes depends on the materials and how long they sat wet.</small></figure></div></section>
<section class="two-up"><article><h2>At home</h2><p>You get a clear scope, a start date and a completion date before work begins.</p><ul><li>Free estimates, in person or by video</li><li>Help filing and managing the claim</li><li>Financing and payment options</li></ul></article><article><h2>At work</h2><p>Every closed day costs you. We plan the cleanup around keeping as much of the building open as we safely can.</p><ul><li>Property managers and business owners</li><li>Hotels and vacation rentals</li><li>Health care and public facilities</li></ul></article></section>
<section class="sec" id="insurance"><div class="w"><div class="head"><h2>Who pays depends on the water</h2><p class="lead">We document the damage and help you through the claim. Your policy has the final word.</p></div><div class="row3"><div><h3>From a pipe</h3><p>Sudden bursts and leaks are commonly covered by a homeowners policy.</p></div><div><h3>From a drain</h3><p>Sewer and drain backup is usually an add-on. Check whether your policy has it.</p></div><div><h3>From outside</h3><p>Rising water is not covered by a standard homeowners policy. It takes separate flood insurance.</p></div></div></div></section>
<section class="sec" id="questions" style="padding-top:0"><div class="w split"><h2>Before you call</h2>{faq(Q[1:])}</div></section>
<section class="go-sec sec" id="start"><div class="w split" style="align-items:center"><div id="areas"><h2>Tell us where the water is</h2><p class="towns"><b>We serve</b> {", ".join(AREAS[:-1])} and the {AREAS[-1]}.</p></div>{form()}</div></section>'''
B_JS = '''
const tank=document.getElementById('tank'),st=document.getElementById('stage'),ps=[...st.querySelectorAll('.p')],gs=[...st.querySelectorAll('.gauge span')];
const cl=x=>Math.max(0,Math.min(1,x));let last=-1;
const run=()=>{const r=tank.getBoundingClientRect();
const s=cl(-(r.top-parseFloat(getComputedStyle(st).top))/(tank.offsetHeight-st.offsetHeight));
st.style.setProperty('--p',s);st.style.setProperty('--drop',.42+.62*cl(s/.52));st.style.setProperty('--dry',cl((s-.6)/.2));
const i=s<.16?0:s<.45?1:s<.74?2:3;if(i!==last){last=i;ps.forEach((p,n)=>p.classList.toggle('on',n===i));gs.forEach((g,n)=>g.classList.toggle('on',n===i))}};
addEventListener('scroll',()=>requestAnimationFrame(run),{passive:true});addEventListener('resize',run);run();
const tabs=[...document.querySelectorAll('[role=tab]')];const sel=(i,f)=>tabs.forEach((t,n)=>{t.setAttribute('aria-selected',n===i);t.tabIndex=n===i?0:-1;document.getElementById('p'+n).hidden=n!==i;if(f&&n===i)t.focus()});
tabs.forEach((t,i)=>{t.onclick=()=>{sel(i);if(innerWidth<821)document.getElementById('p'+i).scrollIntoView({block:'center'})};t.onkeydown=e=>{const d={ArrowDown:1,ArrowUp:-1}[e.key];if(d){e.preventDefault();sel((i+d+4)%4,1)}}});
'''

# ------------------------------------------------------------------ C: Storm map
M = json.loads((HERE / "map.json").read_text())
TOWNS = {
 "Wilmington": "Brandywine Creek and the Christina River both run through town. Clay soil holds rain against older basement walls.",
 "Newark": "White Clay Creek rises quickly in heavy rain. Older pipes and drains are the other thing to watch.",
 "Bear": "If you have a finished basement, watch the sump pump. When it quits in a storm, the carpet and drywall go first.",
 "Glasgow": "Low, flat ground drains slowly. Long rains find their way to basements, crawl spaces and garages.",
 "Middletown": "Sump pumps and water heaters do quiet work until one fails. Know where your main shutoff is.",
 "Dover": "The St. Jones River runs through the city, and the Delaware Bay is a few miles east. Heavy rain has few places to go.",
 "Delaware Beaches": "Nor&rsquo;easters, coastal flooding and homes that sit empty all winter. A frozen pipe can run for days before anyone sees it.",
}
SIDE = {"Newark", "Glasgow", "Middletown"}
pins = "".join(f'<button type="button" class="pin{" lft" if n in SIDE else ""}" style="left:{x}%;top:{y}%" data-t="{n}" aria-pressed="false"><i></i><span>{n}</span></button>' for n, (x, y) in M["towns"].items())
C_CSS = '''
:root{--bg:#fff;--ink:var(--navy);--soft:#3E5263;--rule:#CBD8E0;--field:#7F96A5;--fieldbg:#fff;--mark:var(--rust);--focus:var(--navy)}
.hero{position:relative;overflow:hidden;background:var(--sky);height:max(760px,min(100vh - 110px,900px))}
.map{position:absolute;top:0;height:100%;aspect-ratio:1928/1000;right:0;--soft:#1D2A37}
@media(min-width:1500px){.map{right:calc((100vw - 1500px)/2*.5)}}
.map svg{width:100%;height:100%}.map .oth{fill:#B4D8EE;stroke:#B4D8EE;stroke-width:2.5}.map .de{fill:var(--navy);stroke:#40566A;stroke-width:1.5}.map .de.hot{fill:#2F475C}
.pin{position:absolute;width:44px;height:44px;margin:-22px;padding:0;border:0;background:none;display:grid;place-items:center;z-index:2}
.pin i{width:14px;height:14px;border-radius:50%;background:var(--amber);border:2px solid var(--navy);box-shadow:0 0 0 2px var(--amber);transition:transform .2s}.pin span{position:absolute;left:36px;top:50%;transform:translateY(-50%);white-space:nowrap;font-weight:700;font-size:15px;padding:3px 8px;border-radius:var(--r);background:var(--sky);color:var(--navy)}
.pin.lft span{left:auto;right:36px;background:#B4D8EE}.pin:hover i,.pin[aria-pressed=true] i{transform:scale(1.45)}.pin[aria-pressed=true] span{background:var(--amber)}
.hero .w{position:relative;z-index:1;height:100%;display:flex;flex-direction:column;justify-content:center;pointer-events:none}.hero .txt{max-width:600px;pointer-events:auto}
.hero h1{font-size:clamp(40px,5vw,74px)}.hero .lead{margin:22px 0 28px;color:var(--navy);max-width:46ch}
.local{margin-top:34px;padding:22px 24px;background:#fff;border-radius:6px;min-height:150px;max-width:520px}.local h2{font-size:22px;margin-bottom:8px}.local p{font-size:15.5px;line-height:1.55}
.cal{display:grid;grid-template-columns:200px repeat(12,minmax(0,1fr));row-gap:10px;align-items:center;font-weight:600}
.cal .m{font-size:14px;text-align:center;color:var(--soft);padding-bottom:6px}.cal .m.now{color:#fff;background:var(--navy);border-radius:var(--r);padding:4px 0;margin-bottom:4px}
.cal .n{font-size:17px;grid-row:var(--g);grid-column:1}.cal .b{height:46px;display:flex;align-items:center;padding:0 14px;font-size:14px;line-height:1.2;color:var(--navy);background:var(--sky);border-radius:var(--r);grid-row:var(--g)}.cal .b.deep{background:var(--slate);color:#fff}.cal .b.am{background:var(--amber)}
.work article{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);min-height:440px}.work article:nth-child(even) img{order:2}.work img{width:100%;height:100%;object-fit:cover;max-height:560px}
.work div{padding:clamp(36px,6vw,96px);display:flex;flex-direction:column;justify-content:center;gap:18px}.work .c1{background:var(--navy);color:#fff}.work .c2{background:#fff}.work .c3{background:var(--slate);color:#fff}.work .c4{background:var(--sky)}.work p{max-width:48ch;font-size:17px}
.hours{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:48px}.hours h3{margin-bottom:14px}.hours li{padding:12px 0;border-top:1px solid var(--rule)}.hours .t{font:800 clamp(34px,3.6vw,52px)/1 var(--disp);display:block;margin-bottom:10px}
.ins{background:var(--amber);color:var(--amber-ink)}.ins .g{display:grid;grid-template-columns:1fr 1fr;gap:0 72px}.ins h3{font-size:clamp(24px,2.6vw,36px)}.ins p{margin-top:12px;max-width:52ch}.ins .g>div{border-top:3px solid var(--amber-ink);padding-top:22px}
.county{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:40px}.county li{font-size:20px;font-weight:600;padding:8px 0}.county h3{padding-bottom:14px;border-bottom:3px solid var(--navy);margin-bottom:10px}
.go-sec{background:var(--navy);color:var(--paper);--soft:var(--mist);--field:rgba(169,187,199,.45);--fieldbg:var(--navy2);--focus:var(--amber)}
@media(max-width:1020px){.hero{height:auto}.hero .w{padding-block:44px 32px;height:auto}.hero .txt{max-width:none}.map{position:relative;right:auto;--h:max(620px,84vw);height:var(--h);left:calc(50% - var(--h)*1.311)}.local{max-width:none}.local{margin:20px 20px 32px;min-height:120px}.pin[data-t^=Dela] span{left:auto;right:34px}}
@media(max-width:820px){.cal{grid-template-columns:repeat(12,minmax(0,1fr))}.cal .n{grid-column:1/-1;grid-row:var(--gm);margin-top:10px}.cal .b{grid-row:var(--gm);padding:0 10px}.cal .m{font-size:12px}.work article,.hours,.ins .g,.county{grid-template-columns:minmax(0,1fr)}.work article{min-height:0}.work article:nth-child(even) img{order:0}.work img{height:260px}.ins .g{gap:36px}}
'''
def bar(row, name, spans):
    out = f'<div class="n" style="--g:{row};--gm:{row*2-2}">{name}</div>'
    return out + "".join(f'<div class="b {c}" style="--g:{row};--gm:{row*2-1};grid-column:calc-col">{t}</div>'.replace("grid-column:calc-col", "") .replace('class="b ', f'data-a="{a}" class="b c{a}-{n} ') for a, n, t, c in spans)
SP = [("Frozen pipes", [(1,3,"Jan to Mar",""),(12,1,"Dec","")]), ("Nor&rsquo;easters", [(1,4,"Jan to Apr","deep"),(9,4,"Sep to Dec","deep")]), ("Severe thunderstorms", [(5,4,"May to Aug","")]), ("Hurricanes and tropical storms", [(6,6,"Jun to Nov","am")]), ("Sewer and drain backups", [(1,12,"Any month it rains hard","deep")])]
C_CSS += "".join(f".cal .c{a}-{n}{{grid-column:{a+1}/span {n}}}" for _, s in SP for a, n, _, _ in s) + "@media(max-width:820px){" + "".join(f".cal .c{a}-{n}{{grid-column:{a}/span {n}}}" for _, s in SP for a, n, _, _ in s) + ".cal .c12-1{padding:0 2px;font-size:12px;justify-content:center}}"
MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
cal = "".join(f'<div class="m" data-m="{i}">{m[0]}<span class="ml">{m[1:]}</span></div>' for i, m in enumerate(MON))
C_CSS += "@media(min-width:821px){.cal .m:first-child{grid-column:2}}@media(max-width:560px){.ml{display:none}}"
C_BODY = f'''
<section class="hero"><div class="w"><div class="txt"><h1>@@HEAD@@</h1><p class="lead">Water, sewage and storm cleanup from Wilmington to the beaches. When it gets in, our crews pump it out, dry it and put it right.</p><div class="btns">{CALL}<a class="btn line" href="#start">Request a call back</a></div>
<div class="local" id="local" aria-live="polite"><h2>Pick your town on the map</h2><p>See what usually brings the water in where you live.</p></div></div></div>
<div class="map"><svg viewBox="0 0 1928 1000" aria-hidden="true"><path class="oth" d="{M["other"]}"/><path class="de" d="{M["New Castle"]}"/><path class="de" d="{M["Kent"]}"/><path class="de" d="{M["Sussex"]}"/></svg>{pins}</div></section>
<section class="sec" id="process"><div class="w"><div class="head"><h2>Something is always in season</h2><p class="lead">What tends to cause water damage here, month by month.</p></div><div class="cal" id="cal">{cal}{"".join(bar(i+2, n, s) for i,(n,s) in enumerate(SP))}</div></div></section>
<section class="work" id="services">
<article><img src="img/storm.webp" alt="House with a tarped roof and a fallen tree after a storm" loading="lazy"><div class="c1"><h2>Storm damage</h2><p>Wind, driving rain and coastal flooding. We dry and clean what the weather got into, then restore the damage.</p></div></article>
<article><img src="img/basement.webp" alt="Flooded stone basement with a furnace" loading="lazy"><div class="c2"><h2>Water mitigation</h2><p>Flooded basements, burst pipes and failed water heaters. Fast extraction first, then we trace where the water travelled.</p></div></article>
<article><img src="img/sewage.webp" alt="Technicians in protective gear extracting sewage" loading="lazy"><div class="c3"><h2>Sewage cleanup</h2><p>Contaminated water needs protective gear and disinfection, not a mop. We remove it, remove what soaked it up, and make the space safe.</p></div></article>
<article><img src="img/drying.webp" alt="Air movers drying a living room" loading="lazy"><div class="c4"><h2>Dry-out</h2><p>In Delaware humidity, open windows are not enough. We run air movers and dehumidifiers and check with moisture meters until it reads dry.</p></div></article></section>
<section class="sec"><div class="w"><div class="head"><h2>When the storm passes, the clock starts</h2><p class="lead">Mold can start growing within 24 to 48 hours. Here is what to do with them.</p></div><div class="hours"><div><h3><span class="t">Right away</span></h3><ul><li>Stay out of water near outlets or the breaker panel</li><li>Shut off the main if a pipe is involved</li><li>Call us and tell us what you see</li></ul></div><div><h3><span class="t">First hours</span></h3><ul><li>Photograph every room before moving things</li><li>Lift what you can off the wet floor</li><li>Call your insurance carrier to open a claim</li></ul></div><div><h3><span class="t">First day</span></h3><ul><li>We extract standing water</li><li>We map moisture with thermal cameras and meters</li><li>Drying equipment goes in and stays on</li></ul></div></div></div></section>
<section class="ins sec" id="insurance"><div class="w"><h2 style="max-width:18ch;margin-bottom:48px">Wind and flood are two different claims</h2><div class="g"><div><h3>Rain through a damaged roof</h3><p>If wind opened the roof or a window and rain came in, that is commonly a homeowners claim.</p></div><div><h3>Water that rose from outside</h3><p>A creek, the bay or the street coming in needs separate flood insurance. A standard homeowners policy does not cover it.</p></div></div><p style="margin-top:36px;font-weight:600">Not sure which you have? We document the damage either way and help you through the claim.</p></div></section>
<section class="sec" id="areas"><div class="w"><div class="head"><h2>All three counties</h2><p class="lead">Homes and businesses. If your town is not listed, call and ask.</p></div><div class="county"><div><h3>New Castle</h3><ul><li>Wilmington</li><li>Newark</li><li>Bear</li><li>Glasgow</li><li>Middletown</li></ul></div><div><h3>Kent</h3><ul><li>Dover</li></ul></div><div><h3>Sussex</h3><ul><li>Delaware Beaches</li></ul></div></div></div></section>
<section class="sec" id="questions" style="padding-top:0"><div class="w split"><h2>Good questions</h2>{faq(Q)}</div></section>
<section class="go-sec sec" id="start"><div class="w split" style="align-items:center"><div><h2>Water coming in?</h2><p class="lead" style="margin-top:20px">Call day or night. If it can wait a little, leave your number and we will call you.</p></div>{form()}</div></section>'''
C_JS = "const D=" + json.dumps(TOWNS) + f''';const L=document.getElementById('local'),pp=[...document.querySelectorAll('.pin')];
if(innerWidth<1021)document.querySelector('.map').after(L);
pp.forEach(b=>b.onclick=()=>{{pp.forEach(x=>x.setAttribute('aria-pressed',x===b));L.innerHTML='<h2>'+b.dataset.t+'</h2><p>'+D[b.dataset.t]+'</p>';const r=L.getBoundingClientRect();if(r.bottom<80||r.top>innerHeight)L.scrollIntoView({{block:'center'}})}});
document.querySelector('.cal [data-m="'+new Date().getMonth()+'"]').classList.add('now');'''

(HERE / "de.js").write_text('''document.querySelectorAll('[data-form]').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();f.querySelector('.sent').hidden=false}));
''')
S = "Home page concept for a Delaware water, sewage and storm damage restoration company. "
page("a", "Havok Delaware, concept A: Dispatch", S + "Dark, photo-led page with a damage picker, service tiles and a draggable thermal scan.", "night", A_CSS, A_BODY, A_JS)
page("b", "Havok Delaware, concept B: Waterline", S + "A flooded room drains and dries as you scroll, followed by a light page with service tabs and a drying chart.", "day", B_CSS, B_BODY, B_JS)
page("c", "Havok Delaware, concept C: Storm map", S + "A clickable map of Delaware shows each town's water risks, with a seasonal calendar and storm checklist.", "day", C_CSS, C_BODY.replace("@@HEAD@@", "The lowest state in the country. We keep it dry."), C_JS)
