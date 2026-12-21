import json, os
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.environ.get("BASE", "/elbert-luta")
SITE = "https://lutaelbert.github.io" + BASE
GH = '<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 00-3.2 19.5c.5.1.7-.2.7-.5v-1.7c-2.8.6-3.4-1.3-3.4-1.3-.5-1.2-1.1-1.5-1.1-1.5-.9-.6.1-.6.1-.6 1 .1 1.5 1 1.5 1 .9 1.5 2.4 1.1 2.9.8.1-.6.4-1.1.6-1.3-2.2-.3-4.6-1.1-4.6-5a3.9 3.9 0 011-2.7 3.6 3.6 0 01.1-2.7s.8-.3 2.8 1a9.6 9.6 0 015 0c1.9-1.3 2.8-1 2.8-1 .5 1.4.2 2.4.1 2.7a3.9 3.9 0 011 2.7c0 3.9-2.4 4.7-4.6 5 .4.3.7.9.7 1.9V21c0 .3.2.6.7.5A10 10 0 0012 2z"/></svg>'
LI = '<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.5 3.5a2 2 0 110 4 2 2 0 010-4zM3 9h3v12H3zM9 9h2.9v1.7c.4-.8 1.4-1.9 3.3-1.9 3.4 0 4 2.2 4 5.2V21h-3v-6.2c0-1.5 0-3.3-2-3.3s-2.3 1.6-2.3 3.2V21H9z"/></svg>'
LINKEDIN = "https://www.linkedin.com/in/elbert-luta-376711180"
EMAIL = "elbertluta@gmail.com"
RESUME = "/resume/Elbert-Luta-Resume.pdf"

def pic(name, alt, cls, w, h, lazy=True):
    l = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return (f'<picture><source srcset="/assets/img/{name}.avif" type="image/avif">'
            f'<img src="/assets/img/{name}.jpg" alt="{alt}" class="{cls}" width="{w}" height="{h}"{l}></picture>')

def page(path, title, desc, body, current="", jsonld=None, og_type="website"):
    url = SITE + ("/" if path == "index.html" else "/" + path)
    nav = []
    for href, label in [("/#work", "Work"), ("/projects.html", "Projects"), ("/about.html", "About"), ("/#services", "For businesses")]:
        cur = ' aria-current="page"' if label == current else ""
        nav.append(f'<a href="{href}"{cur}>{label}</a>')
    ld = f'<script type="application/ld+json">{json.dumps(jsonld)}</script>' if jsonld else ""
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#fbfbfd">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Elbert Luta">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/img/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE}/assets/img/og.png">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/inter-800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/inter-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css">
{ld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header>
<nav class="nav" aria-label="Main">
<a class="brand" href="/">Elbert Luta</a>
<div class="navlinks">{"".join(nav)}</div>
<div class="navright">
<a class="icon hide-sm" href="https://github.com/LutaElbert" aria-label="GitHub profile">{GH}</a>
<a class="icon hide-sm" href="{LINKEDIN}" aria-label="LinkedIn profile">{LI}</a>
<a class="btn btn-sm" href="{RESUME}">Résumé</a>
</div>
</nav>
</header>
<main id="main">
{body}
</main>
<footer class="sitefoot">
<div class="wrap">
<span>© 2026 Elbert Luta · ELabs · Cebu, Philippines</span>
<span><a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="https://github.com/LutaElbert">GitHub</a> · <a href="{LINKEDIN}">LinkedIn</a> · <a href="https://lutaelbert.github.io/linklogs-privacy/">LinkLogs privacy policy</a></span>
</div>
</footer>
</body>
</html>
'''
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    html = re.sub(r'(href|src|srcset)="/(?!/)', lambda m: m.group(1) + '="' + BASE + "/", html)
    open(full, "w").write(html)

PERSON = {"@context": "https://schema.org", "@type": "Person", "name": "Elbert Luta",
          "jobTitle": "Senior Android Engineer · AI Engineer", "url": SITE + "/",
          "email": "mailto:" + EMAIL,
          "address": {"@type": "PostalAddress", "addressLocality": "Cebu", "addressCountry": "PH"},
          "sameAs": ["https://github.com/LutaElbert", LINKEDIN],
          "alumniOf": {"@type": "CollegeOrUniversity", "name": "University of Cebu – Lapu-Lapu and Mandaue"},
          "knowsAbout": ["Android", "Kotlin Multiplatform", "Jetpack Compose", "AI engineering", "LLM integration", "Model Context Protocol", "CI/CD automation"]}

# ---------------- HOME
home = f'''
<div class="wrap">
<section class="hero" aria-labelledby="hero-h">
<p class="eyebrow">Senior Android Engineer → AI Engineer</p>
<h1 id="hero-h" class="h1">I build AI-powered apps and the automation that ships them.</h1>
<p class="lede">7+ years shipping Android, iOS and TV apps. Now building on-device AI and agent pipelines that let a small team ship like a big one. Open to full-time roles.</p>
<div class="ctas"><a class="btn" href="{RESUME}">View résumé</a><a class="tlink" href="#work">See my work ›</a></div>
<p class="prev">Previously at <b>Icered</b> · <b>ApexTech IT Solutions</b> · <b>Yondu</b> · <b>Blue Bee One</b></p>
</section>

<section id="work" aria-labelledby="work-h" style="padding:24px 0 88px">
<h2 id="work-h" class="skip-h" style="position:absolute;left:-9999px">Selected work</h2>
<div class="bento">
<article class="feat">
<p class="meta">Featured · Icered, 2026</p>
<h3 style="font-size:44px;line-height:1.05">The Software Factory</h3>
<p class="desc">A self-hosted delivery pipeline for an engineering team. AI agents draft changes, automated tests block anything that fails, and a person approves every release.</p>
<ol class="flow" aria-label="Pipeline steps"><li>Ticket</li><li>Orchestrator</li><li>AI agent</li><li>Tests</li><li>Human review</li><li class="end">Release</li></ol>
<p class="stack">Built with Python · n8n · GitHub Actions · Kubernetes · Docker · Codex<br>Role: designed &amp; deployed</p>
<a class="more" style="font-size:17px;padding:12px 0" href="/work/software-factory.html">Software Factory: architecture, test gates, review ›</a>
</article>
<article class="card">
<p class="big">7+</p>
<p class="desc" style="font-size:17px">years shipping apps for Android, iOS and TV</p>
<p class="stack" style="margin-top:auto">Programmer of the Year, Mobile · University of Cebu, 2019</p>
</article>
<article class="card">
{pic("linklogs-1","LinkLogs Today screen showing links due to revisit","shot shot-phone",540,960)}
<p class="meta" style="margin-top:8px">LinkLogs · Android &amp; iOS</p>
<h3>A link saver that organises itself.</h3>
<p class="desc">Groups related links automatically and sends a daily digest. Your data stays on your phone.</p>
<p class="stack">Kotlin Multiplatform · Compose · on-device AI (Smart Groups, Smart Digest)<br>Solo build</p>
<a class="more" href="/work/linklogs.html">LinkLogs case study ›</a>
</article>
<article class="card">
SARISHOT
<p class="meta" style="margin-top:8px">SariSaur · Small retail</p>
<h3>Snap a receipt. See your margins.</h3>
<p class="desc">Turns supplier receipts into a catalog and price history, with a Taglish assistant for store owners.</p>
<p class="stack">Next.js · TypeScript · LLM workflows<br>Solo build</p>
<a class="more" href="/work/sarisaur.html">SariSaur case study ›</a>
</article>
<article class="card">
{pic("contextlock","ContextLock: safe context for AI coding agents","shot wide",960,480)}
<p class="meta" style="margin-top:8px">ContextLock · Open source</p>
<h3>Keeps secrets away from AI coding tools.</h3>
<p class="desc">Blocks private files and passwords before an AI assistant can read them. Stable 1.x release.</p>
<p class="stack">TypeScript · Node.js · MCP<br>Author &amp; maintainer</p>
<div class="links"><a href="/work/contextlock.html">Case study ›</a><a href="https://www.npmjs.com/package/contextlock">npm package ›</a></div>
</article>
</div>
<p class="center" style="margin-top:28px"><a class="tlink" href="/projects.html">All projects, including Cineserye and FlowPilot ›</a></p>
</section>
</div>

<section class="sec sec-white" aria-label="What I believe">
<div class="wrap"><p class="belief">AI should multiply what one person can build — <span>without giving up privacy or control.</span></p></div>
</section>

<section id="services" class="sec dark" aria-labelledby="svc-h">
<div class="wrap">
<p class="kicker">Also for businesses</p>
<h2 id="svc-h">Need something built? Let’s talk.</h2>
<p class="sub">I take on a few client projects alongside my main work. Plain English, fixed scope, weekly demos.</p>
<div class="grid3">
<div class="svc"><h3>Build an AI app</h3><p>Smart features like reading receipts, sorting content or answering questions.</p></div>
<div class="svc"><h3>Automate a manual workflow</h3><p>Repetitive steps between your tools, handled automatically, with a person approving what matters.</p></div>
<div class="svc"><h3>Add AI to your app</h3><p>Search, summaries or an assistant inside the Android or iOS app you already have.</p></div>
</div>
<p class="steps">How it works: <b>free 30-min call</b> → <b>fixed quote</b> → <b>weekly demos</b> → <b>you own the code</b></p>
<div class="ctas"><a class="btn btn-light" href="mailto:{EMAIL}?subject=Project%20enquiry&amp;body=What%20my%20business%20does%3A%0AWhat%20is%20manual%20today%3A%0AWhen%20I%20need%20it%3A">Email me about a project</a><a class="tlink" href="{LINKEDIN}">Message on LinkedIn ›</a></div>
<p class="foot">Cebu, Philippines · working remotely worldwide</p>
</div>
</section>
'''

def case(path, title, desc, h1, lede, facts, prose, current="Projects"):
    f = "".join(f'<div class="fact"><dt>{a}</dt><dd>{b}</dd></div>' for a, b in facts)
    body = f'''<div class="wrap page">
<a class="back" href="/#work">‹ Back to work</a>
<h1 style="margin-top:16px">{h1}</h1>
<p class="lede">{lede}</p>
<dl class="facts">{f}</dl>
<div class="prose">{prose}</div>
<p style="margin-top:56px"><a class="btn" href="{RESUME}">View résumé</a> <a class="tlink" href="mailto:{EMAIL}">Email me ›</a></p>
</div>'''
    page(path, title, desc, body, current, og_type="article")

sf = '''
<h2>The problem</h2>
<p>An engineering team needed to streamline its internal workflows: moving work from tickets to reviewed, tested releases with less manual hand-off between tools.</p>
<h2>My role</h2>
<p>I designed and deployed the infrastructure as Android Developer / AI Engineer at Icered (May–Sep 2026): the self-hosted runners, the orchestration workflows and the AI coding-assistant integration.</p>
<h2>Approach</h2>
<div class="diagram"><ol class="flow" aria-label="Pipeline steps"><li>Ticket</li><li>Orchestrator</li><li>AI agent</li><li>Tests</li><li>Human review</li><li class="end">Release</li></ol></div>
<ul>
<li><b>Orchestration:</b> n8n workflows and Python services connect the team’s internal tools across the development lifecycle.</li>
<li><b>AI drafting:</b> AI coding assistants, including OpenAI Codex, were integrated into the Android development workflow to draft implementation work.</li>
<li><b>Test gates:</b> every change runs through automated checks on self-hosted GitHub Actions runners before anyone reviews it.</li>
<li><b>Human approval:</b> a person reviews and approves what ships. The agents propose; people decide.</li>
<li><b>Runtime:</b> automation workloads are containerised with Docker and orchestrated on Kubernetes.</li>
</ul>
<h2>Result</h2>
<p>A working, self-hosted delivery pipeline that the team used internally. This was internal client work, so code and dashboards aren’t public; I’m happy to walk through the architecture in an interview.</p>
<h2>Stack</h2>
<p>Python · n8n · GitHub Actions (self-hosted runners) · Kubernetes · Docker · OpenAI Codex</p>
'''
ll = f'''
<div class="gallery">{pic("linklogs-1","Today screen: what's due now and this week","",540,960)}{pic("linklogs-2","Saving a link shared from another app","",540,960)}{pic("linklogs-3","A reminder for a saved link that's due","",540,960)}{pic("linklogs-4","Reading streak screen","",540,960)}</div>
<h2>The problem</h2>
<p>People save links all day — recipes, articles, videos — and almost never open them again. Most read-later apps also send your reading list to a server.</p>
<h2>My role</h2>
<p>Solo build: product, design, Android and iOS engineering, and the on-device AI.</p>
<h2>Approach</h2>
<ul>
<li><b>Save from any app</b> through the system Share sheet, with title and preview filled in.</li>
<li><b>Smart Digest:</b> links without a reminder join a short daily or weekly round-up that learns when you usually open it — on the phone only.</li>
<li><b>Smart Groups and meaning-based search:</b> an on-device model groups related links and finds “jogging” when you saved a running article.</li>
<li><b>Private by design:</b> no account, no sign-in and no server that receives your links. Export to a file to move phones.</li>
<li><b>One codebase</b> for Android and iOS with Kotlin Multiplatform and Compose Multiplatform.</li>
</ul>
<h2>Result</h2>
<p>In active development.</p>
<h2>Stack</h2>
<p>Kotlin · Kotlin Multiplatform · Compose Multiplatform · on-device embeddings (LiteRT) · WorkManager</p>
'''
ss = '''
SARIGALLERY
<h2>The problem</h2>
<p>Sari-sari store owners track prices from supplier receipts by hand, and margins slip without anyone noticing.</p>
<h2>My role</h2>
<p>Solo build: spec, design system, web app and AI workflows.</p>
<h2>Approach</h2>
<ul>
<li><b>Receipts to catalog:</b> photos of supplier receipts become a product catalog with price history.</li>
<li><b>Margin advice:</b> the store keeps price history and tells you when a supplier cost goes up.</li>
<li><b>Sari, the assistant:</b> store owners ask questions in Taglish and get plain answers.</li>
<li><b>Built for real phones:</b> design rules for low-end devices and lower-literacy readers, checked by an automated linter and contrast test.</li>
</ul>
<h2>Result</h2>
<p>Working web demo (“Tindahan ni Aling Nena”) runs entirely in the browser. Android app (Kotlin Multiplatform) is next.</p>
<h2>Stack</h2>
<p>Next.js · TypeScript · LLM workflows · Vitest</p>
'''
cl = f'''
<p style="margin:24px 0">{pic("contextlock","ContextLock: safe context for AI coding agents","",960,480)}</p>
<h2>The problem</h2>
<p>AI coding agents work better with repository context, but real projects contain <code>.env</code> files, private keys, database URLs and client data that shouldn’t reach a model.</p>
<h2>My role</h2>
<p>Author and maintainer: design, implementation, tests, CI and releases.</p>
<h2>Approach</h2>
<ul>
<li><b>Local MCP boundary:</b> sits between an MCP-compatible AI client and the project over local stdio.</li>
<li><b>Blocked by policy:</b> sensitive files never appear in listings or reads.</li>
<li><b>Redacted before return:</b> common secret patterns are replaced with clear placeholders.</li>
<li><b>Inspectable:</b> <code>scan</code> and <code>report</code> commands show what the active policy finds; each project keeps its own policy file.</li>
<li><b>Stable contract:</b> a documented 1.x CLI and MCP line with a SemVer and release policy.</li>
</ul>
<h2>Result</h2>
<p>Published on npm as a stable 1.x release, open source under Apache-2.0.</p>
<p><a class="tlink" href="https://www.npmjs.com/package/contextlock">npm package ›</a> <a class="tlink" href="https://github.com/LutaElbert/contextlock">Source on GitHub ›</a></p>
<h2>Stack</h2>
<p>TypeScript · Node.js · Model Context Protocol · Zod · CLI</p>
'''

projects = '''<div class="wrap page">
<h1>All projects</h1>
<p class="lede">Recent work in AI products, developer tools and cross-platform apps.</p>
<div class="plist">
<article class="card"><p class="meta">Case study</p><h3>The Software Factory</h3><p class="desc">Self-hosted AI-assisted delivery pipeline for an engineering team.</p><a class="more" href="/work/software-factory.html">Read the case study ›</a></article>
<article class="card"><p class="meta">Case study</p><h3>LinkLogs</h3><p class="desc">A private link saver with Smart Groups and a Smart Digest, on Android and iOS.</p><a class="more" href="/work/linklogs.html">Read the case study ›</a></article>
<article class="card"><p class="meta">Case study</p><h3>SariSaur</h3><p class="desc">An AI business partner for sari-sari stores, in Taglish.</p><a class="more" href="/work/sarisaur.html">Read the case study ›</a></article>
<article class="card"><p class="meta">Case study · Open source</p><h3>ContextLock</h3><p class="desc">An MCP safety layer that keeps secrets away from AI coding agents.</p><a class="more" href="/work/contextlock.html">Read the case study ›</a></article>
<article class="card"><p class="meta">Open source · 2026</p><h3>Cineserye</h3><p class="desc">A local-first AI cinema workspace: research, scene and shot planning, and media generation, with explicit approval for every paid AI step.</p><p class="stack">React · TypeScript · Gemini · Cloudflare · React Flow</p><a class="more" href="https://github.com/LutaElbert/cineserye-agentic-cinema">Source on GitHub ›</a></article>
<article class="card">FPSHOT<p class="meta" style="margin-top:8px">2026</p><h3>FlowPilot</h3><p class="desc">A Chrome side panel that builds consistent image and video prompts from one brief, with reusable brand kits. No paid LLM needed.</p><p class="stack">Chrome Extension APIs · IndexedDB</p></article>
<article class="card"><p class="meta">Open source · 2026</p><h3>SynapTable</h3><p class="desc">A local-first visual thinking canvas that turns connected ideas into editable tables.</p><p class="stack">React · TypeScript · IndexedDB · WebMCP</p><a class="more" href="https://github.com/LutaElbert/synaptable">Source on GitHub ›</a></article>
<article class="card"><p class="meta">2026</p><h3>Reelwind</h3><p class="desc">A continuous-capture mobile concept for reviewing and recapping moments.</p><p class="stack">Kotlin Multiplatform · Jetpack Compose · Android media APIs</p></article>
<article class="card"><p class="meta">2024–2025</p><h3>Movie App &amp; CMP Movie App</h3><p class="desc">A movie browser built on the TMDB API, then migrated to shared multiplatform UI.</p><p class="stack">Kotlin · Compose Multiplatform · Ktor · Koin · Clean Architecture</p></article>
</div></div>'''

about = f'''<div class="wrap page">
<h1>About</h1>
<p class="lede">I’m Elbert Luta, a software engineer in Cebu, Philippines. I spent 7+ years building Android, iOS and TV apps, and now I build AI products and the automation behind them.</p>
<div class="prose">
<h2>Experience</h2>
<ul>
<li><b>Android Developer / AI Engineer, Icered</b> · May–Sep 2026 — self-hosted delivery infrastructure (Python, n8n, GitHub Actions runners, Kubernetes, Docker) and AI coding assistants in the Android workflow.</li>
<li><b>Android Developer, Icered</b> · 2025 — native Android Camera and Media plugins for a Capacitor/React app; large-gallery performance work.</li>
<li><b>Mobile Application Developer, ApexTech IT Solutions</b> · 2025 — Android and iOS mobile and TV apps with live streaming, VOD, EPG and ads; Play Store and App Store releases.</li>
<li><b>Software Engineer, Yondu</b> · 2022–2024 — back-end and front-end components, unit tests before QA, staging deployments.</li>
<li><b>Mobile Developer, Blue Bee One</b> · 2019–2021 — features for baby diary, period tracking, business card and contact-tracing apps.</li>
</ul>
<h2>Skills</h2>
<p><b>Mobile:</b> Kotlin, Java, Swift, Jetpack Compose, Kotlin &amp; Compose Multiplatform, Coroutines/Flow, Room, Ktor, Hilt, Koin.</p>
<p><b>AI &amp; automation:</b> LLM integrations, agent workflows, Model Context Protocol, OpenAI Codex, Gemini API, n8n.</p>
<p><b>Web &amp; delivery:</b> TypeScript, React, Next.js, Docker, Kubernetes, GitHub Actions, CI/CD, TDD, Clean Architecture.</p>
<h2>Education &amp; recognition</h2>
<ul>
<li>BS Information Technology, University of Cebu – Lapu-Lapu and Mandaue (2015–2019)</li>
<li>Programmer of the Year, Mobile Application Development (2019)</li>
<li>Best Web and Mobile Development Project; Hackathon 3rd Place (2019)</li>
<li>Certifications: Android TDD Masterclass; Clean Architecture &amp; SOLID for Android; Android Unit Testing and TDD (2023)</li>
</ul>
<h2>ELabs</h2>
<p>ELabs is the name I publish my own apps under, starting with LinkLogs.</p>
</div>
<p style="margin-top:48px"><a class="btn" href="{RESUME}">Download résumé (PDF)</a> <a class="tlink" href="mailto:{EMAIL}">Email me ›</a></p>
</div>'''

projects = projects.replace("FPSHOT", pic("flowpilot","FlowPilot side panel: the Create tab building a prompt pack","shot",480,1053))
projects = projects.replace("<h3>", "<h2>").replace("</h3>", "</h2>")
notfound = '''<div class="wrap page"><h1>Page not found.</h1><p class="lede">That link doesn’t go anywhere. Try the home page or the project list.</p><div class="ctas"><a class="btn" href="/">Go home</a><a class="tlink" href="/projects.html">All projects ›</a></div></div>'''

import sys
sari = os.path.exists(ROOT + "/assets/img/sarisaur-1.jpg")
sshot = pic("sarisaur-1", "SariSaur demo store: weekly profit, Sari the assistant and price-change alerts", "shot", 960, 510) if sari else ""
sgal = f'<p style="margin:24px 0">{pic("sarisaur-1","SariSaur demo store: weekly profit, Sari the assistant and price-change alerts","",960,510)}</p>' if sari else ""
home = home.replace("SARISHOT", sshot)
ss = ss.replace("SARIGALLERY", sgal)

page("index.html", "Elbert Luta — Android & AI Engineer", "Senior Android engineer building AI-powered apps and the automation that ships them. 7+ years across Android, iOS and TV. Based in Cebu, working remotely.", home, "", PERSON)
case("work/software-factory.html", "The Software Factory — Elbert Luta", "A self-hosted, AI-assisted delivery pipeline: agents draft, tests gate, people approve.", "The Software Factory", "A self-hosted delivery pipeline where AI agents draft changes, automated tests block anything that fails, and a person approves every release.", [("Where", "Icered"), ("When", "May–Sep 2026"), ("Role", "Designed &amp; deployed")], sf, "Work")
case("work/linklogs.html", "LinkLogs — Elbert Luta", "A private link saver with on-device AI: Smart Groups, Smart Digest and meaning-based search. Android and iOS.", "LinkLogs", "A link saver that organises itself — and keeps everything on your phone.", [("Platforms", "Android &amp; iOS"), ("Role", "Solo build"), ("Status", "In development")], ll, "Work")
case("work/sarisaur.html", "SariSaur — Elbert Luta", "An AI business partner for sari-sari stores: receipts to catalog, price history and margin advice, in Taglish.", "SariSaur", "Snap a supplier receipt. Get a catalog, price history and margin advice — then just ask, in Taglish.", [("Platform", "Web, Android next"), ("Role", "Solo build"), ("Status", "Working demo")], ss, "Work")
case("work/contextlock.html", "ContextLock — Elbert Luta", "An open-source MCP safety layer that blocks secrets before AI coding agents see them.", "ContextLock", "Let AI coding agents read your project — without reading your secrets.", [("Type", "Open source CLI &amp; MCP server"), ("Role", "Author &amp; maintainer"), ("Release", "Stable 1.x on npm")], cl, "Work")
page("projects.html", "All projects — Elbert Luta", "AI products, developer tools and cross-platform apps by Elbert Luta.", projects, "Projects")
page("about.html", "About — Elbert Luta", "Experience, skills and background of Elbert Luta, Android and AI engineer in Cebu.", about, "About")
page("404.html", "Page not found — Elbert Luta", "This page doesn't exist.", notfound)
print("ok", sari)
