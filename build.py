#!/usr/bin/env python3
"""Generates every page of the Gottler Bros. site from one shared header/footer.

Edit page content below, then run:  python3 build.py
Output is plain static HTML using clean URLs (/about/, /railway/ ...).
"""
import html
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "Gottler Bros. Trucking &amp; Excavating Ltd"
ORIGIN = "https://www.gottlerbros.com"

ICON_ARROW = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M2 8h11M8 3l5 5-5 5"/></svg>'
ICON_CARET = '<svg viewBox="0 0 10 10" fill="currentColor" aria-hidden="true"><path d="M0 3h10L5 8z"/></svg>'
STRIPES = '<span class="stripes red" aria-hidden="true"><i></i><i></i><i></i></span>'
STRIPES_W = '<span class="stripes" aria-hidden="true"><i></i><i></i><i></i></span>'

COMPANY = [("/core-values/", "Core Values"), ("/safety/", "Safety"), ("/team/", "Team"),
           ("/careers/", "Careers"), ("/affiliated/", "Affiliated Companies")]
SERVICES = [("/railway/", "Railway"), ("/heavy-construction/", "Heavy Construction"),
            ("/mining/", "Mining"), ("/transportation/", "Transportation"), ("/forestry/", "Forestry")]
JOBS = ["/gravel-truck-driver/", "/logging-truck-driver/", "/administrative-assistant/"]


def e(s):
    return html.escape(s, quote=True)


def img(slug, thumb=False):
    return f"/images/{'thumb/' if thumb else ''}{slug}.webp"


# ---------------------------------------------------------------- chrome

def head(title, desc, path):
    full = f"{title} &mdash; {SITE}" if title else f"{SITE} | Partner with Experts – Get Started Now"
    d = f'<meta name="description" content="{desc}">\n<meta property="og:description" content="{desc}">\n' if desc else ""
    return f"""<!doctype html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{full}</title>
{d}<link rel="canonical" href="{ORIGIN}{path}">
<meta property="og:site_name" content="{SITE}">
<meta property="og:title" content="{full}">
<meta property="og:type" content="website">
<meta property="og:url" content="{ORIGIN}{path}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,500..900&amp;family=IBM+Plex+Sans:wght@400;500;600&amp;family=IBM+Plex+Mono:wght@500&amp;display=swap">
<link rel="stylesheet" href="/assets/site.css?v=gb3">
</head>
<body>
<a class="skip" href="#page">Skip to Content</a>
"""


def header(path):
    def link(href, label, cls=""):
        cur = ' aria-current="page"' if href == path else ""
        c = f' class="{cls}"' if cls else ""
        return f'<a href="{href}"{c}{cur}>{label}</a>'

    def sub(label, items):
        in_group = path in [h for h, _ in items] or (label == "Our Company" and path in JOBS)
        lis = "\n".join(f"            <li>{link(h, l)}</li>" for h, l in items)
        return f"""        <li class="has-sub{' current' if in_group else ''}">
          <button class="drop" aria-haspopup="true" aria-expanded="false">{label} {ICON_CARET}</button>
          <ul class="submenu">
{lis}
          </ul>
        </li>"""

    return f"""
<div class="topbar">
  <div class="wrap">
    <div class="grp">
      <span>1141 11th Ave North, Golden, British Columbia V0A 1H2</span>
      <span class="hide-sm">Monday - Friday · 8:00 am - 4:30 pm</span>
    </div>
    <div class="grp">
      <a href="tel:+12503446480">Tel: (250) 344-6480</a>
      <a class="hide-sm" href="mailto:office@gottlerbros.com">office@gottlerbros.com</a>
    </div>
  </div>
</div>

<header class="header">
  <div class="wrap">
    <a class="brand" href="/" aria-label="{SITE}. — Home">
      <img src="/images/logo.webp" alt="{SITE}." width="730" height="430">
    </a>
    <nav class="nav" id="nav" aria-label="Main">
      <button class="menu-toggle" id="menu-toggle" aria-expanded="false" aria-controls="nav" aria-label="Open Menu">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M3 6h18M3 12h18M3 18h18"/></svg>
      </button>
      <ul>
        <li>{link("/", "Home")}</li>
        <li>{link("/about/", "About")}</li>
{sub("Our Company", COMPANY)}
{sub("Services", SERVICES)}
        <li>{link("/portfolio/", "Portfolio")}</li>
        <li class="mobile-cta"><a class="btn btn-red" href="/contact/">Contact</a></li>
      </ul>
      <a class="btn btn-red" href="/contact/"{' aria-current="page"' if path == "/contact/" else ""}>Contact</a>
    </nav>
  </div>
</header>
"""


FOOTER = f"""
<footer class="footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="foot-logo" href="/"><img src="/images/logo.webp" alt="{SITE}." width="730" height="430" loading="lazy"></a>
        <div class="social">
          <a href="https://www.linkedin.com/company/double-t-group" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.75h4V21H3zM9.5 9.75h3.8v1.6h.06c.53-1 1.83-2.05 3.77-2.05 4.03 0 4.77 2.65 4.77 6.1V21h-4v-5c0-1.2-.02-2.73-1.66-2.73-1.67 0-1.92 1.3-1.92 2.64V21H9.5z"/></svg>LinkedIn</a>
          <a href="https://www.facebook.com/profile.php?id=61588638459947" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.5 21v-7.5h2.5l.4-3h-2.9V8.6c0-.87.25-1.46 1.5-1.46H16.6V4.46A21 21 0 0 0 14.3 4.3c-2.3 0-3.85 1.4-3.85 3.96v2.24H8v3h2.45V21z"/></svg>Facebook</a>
          <a href="https://ca.indeed.com/cmp/Gottler-Bros.-Trucking-&amp;-Excavating-Ltd." target="_blank" rel="noopener">Indeed</a>
        </div>
      </div>
      <div>
        <h4>Contact</h4>
        <a class="call" href="tel:+12503446480">(250) 344-6480</a>
        <p><a href="mailto:office@gottlerbros.com">office@gottlerbros.com</a></p>
        <h4 style="margin-top:28px">Company</h4>
        <ul>
          <li><a href="/about/">About</a></li>
          <li><a href="/careers/">Careers</a></li>
          <li><a href="/portfolio/">Portfolio</a></li>
        </ul>
      </div>
      <div>
        <h4>Location</h4>
        <address>1141 11th Ave North<br>Golden, British Columbia V0A 1H2</address>
        <h4 style="margin-top:28px">Hours</h4>
        <p class="mono">Monday - Friday<br>8:00 am - 4:30 pm</p>
      </div>
      <div>
        <h4>Services</h4>
        <ul>
{chr(10).join(f'          <li><a href="{h}">{l}</a></li>' for h, l in SERVICES)}
        </ul>
      </div>
    </div>
    <div class="legal">
      <span>© 2026 {SITE}. All rights reserved.</span>
      <span>Golden, British Columbia</span>
    </div>
  </div>
</footer>

<dialog class="lightbox" id="lightbox" aria-label="Photo viewer">
  <img id="lb-img" alt="">
  <div class="lb-bar">
    <span id="lb-count"></span>
    <div class="lb-btns">
      <button type="button" id="lb-prev" aria-label="Previous photo"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M14 8H3M8 3L3 8l5 5"/></svg></button>
      <button type="button" id="lb-next" aria-label="Next photo"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M2 8h11M8 3l5 5-5 5"/></svg></button>
      <button type="button" id="lb-close" aria-label="Close"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M3 3l10 10M13 3L3 13"/></svg></button>
    </div>
  </div>
</dialog>
<script src="/assets/site.js?v=gb3" defer></script>
</body>
</html>
"""


def page_hero(title, crumbs, bg=None, pos="50%"):
    trail = []
    for href, label in crumbs:
        trail.append(f'<a href="{href}">{label}</a>' if href else f"<span>{label}</span>")
    crumb_html = '<span class="sep">/</span>'.join(trail)
    style = f' style="--bg:url({img(bg)});--pos:{pos}"' if bg else ""
    cls = "phero" if bg else "phero plain"
    return f"""
<section class="{cls}"{style}>
  <div class="wrap">
    <p class="crumbs">{STRIPES}{crumb_html}</p>
    <h1 class="display">{title}</h1>
  </div>
</section>
"""


CTA = """
<section class="cta-band" aria-label="Contact">
  <div class="wrap">
    <h2 class="display">Contact</h2>
    <div class="lines">
      <a href="tel:+12503446480">(250) 344-6480</a>
      <a href="mailto:office@gottlerbros.com">office@gottlerbros.com</a>
      <a class="btn btn-ink" href="/contact/">Contact</a>
    </div>
  </div>
</section>
"""


def gallery(slugs, label):
    btns = "\n".join(
        f'      <button type="button" data-full="{img(s)}" aria-label="View photo {i + 1} of {len(slugs)}"><img src="{img(s, True)}" alt="{e(label)} photo {i + 1}" loading="lazy"></button>'
        for i, s in enumerate(slugs))
    return f"""
<section class="section tint" aria-label="{e(label)} gallery">
  <div class="wrap stack">
    <p class="kicker">{STRIPES}Gallery</p>
    <div class="gallery">
{btns}
    </div>
  </div>
</section>
"""


def others(path):
    cards = {"/railway/": "railway", "/heavy-construction/": "heavy", "/mining/": "mining",
             "/transportation/": "transport", "/forestry/": "forestry"}
    items = "\n".join(
        f'      <a href="{h}"><img src="/images/{cards[h]}.webp" alt="" loading="lazy"><span>{l}</span></a>'
        for h, l in SERVICES if h != path)
    return f"""
<section class="section tight" aria-label="Services">
  <div class="wrap stack">
    <p class="kicker">{STRIPES}Services</p>
    <div class="others">
{items}
    </div>
  </div>
</section>
"""


def write(path, title, desc, body):
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/" else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        f.write(head(title, desc, path) + header(path) + '\n<main id="page">' + body + "</main>\n" + FOOTER)


def redirect(old, new):
    out = os.path.join(ROOT, old.strip("/"), "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        f.write(f"""<!doctype html>
<meta charset="utf-8">
<title>Redirecting…</title>
<link rel="canonical" href="{ORIGIN}{new}">
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={new}">
<p><a href="{new}">Continue</a></p>
""")


# ---------------------------------------------------------------- home

HOME = f"""
  <section class="hero" aria-label="Introduction">
    <div class="wrap">
      <p class="eyebrow">{STRIPES}Gottler Bros. Trucking &amp; Excavating Ltd.</p>
      <h1 class="display">Built on Safety. <span class="red">Driven by Excellence.</span></h1>
      <div class="actions">
        <a class="btn btn-red" href="#services">Services
          <svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2"><path d="M8 2v11M3 8l5 5 5-5"/></svg></a>
        <a class="btn btn-ghost" href="/contact/">Contact</a>
      </div>
    </div>
  </section>

  <section class="services" id="services" aria-labelledby="services-h">
    <div class="wrap">
      <div class="sec-head">
        <div>
          <p class="eyebrow">{STRIPES}Gottler Bros.</p>
          <h2 class="display" id="services-h">Services</h2>
        </div>
      </div>
      <div class="grid">
""" + "\n".join(
    f"""        <a class="card{' wide' if w else ''}" href="{h}">
          <img src="/images/{s}.webp" alt="{l}" loading="lazy">
          <div class="label"><h3 class="display">{l}</h3><span class="arrow" aria-hidden="true">{ICON_ARROW}</span></div>
        </a>"""
    for h, l, s, w in [("/railway/", "Railway", "railway", 1), ("/heavy-construction/", "Heavy Construction", "heavy", 1),
                       ("/transportation/", "Transportation Services", "transport", 0), ("/mining/", "Mining", "mining", 0),
                       ("/forestry/", "Forestry", "forestry", 0)]) + f"""
      </div>
    </div>
  </section>

  <section class="company" aria-labelledby="company-h">
    <div class="wrap">
      <div class="copy">
        <p class="eyebrow" style="color:var(--steel)">{STRIPES}Safety</p>
        <h2 class="display" id="company-h">Gottler Bros.<small>Trucking &amp; Excavating Ltd.</small></h2>
        <p>Gottler Bros. is committed to maintaining the highest standards of safety and operational excellence. The company is COR certified and a registered member of ISNetworld.</p>
        <p><a class="btn btn-line" href="/safety/">Safety {ICON_ARROW}</a></p>
      </div>
      <div class="badges">
        <a class="badge isn" href="https://www.isnetworld.com/en" target="_blank" rel="noopener">
          <img src="/images/isnetworld.webp" alt="ISNetworld Member Contractor" width="448" height="131" loading="lazy">
        </a>
        <a class="badge" href="https://www.bcforestsafe.org/" target="_blank" rel="noopener">
          <img src="/images/safe.webp" alt="SAFE Certified" width="150" height="150" loading="lazy">
        </a>
        <div class="tag"><span>{STRIPES_W}COR certified</span><span>ISNetworld</span></div>
      </div>
    </div>
  </section>

  <section class="ack" aria-label="Land acknowledgement">
    <div class="wrap">
      {STRIPES_W}
      <p>We respectfully acknowledge and honour the Ktunaxa Nation, on whose traditional territory we operate, and recognize the neighbouring Nations whose lands and histories are connected throughout the Columbia Valley region.</p>
    </div>
  </section>
"""

write("/", None, "Gottler Bros Trucking &amp; Excavating Ltd offers expert heavy construction, railway, mining, transportation, and forestry services in Golden, BC. Contact us today.", HOME)


# ---------------------------------------------------------------- about

write("/about/", "About",
      "Gottler Bros offers reliable trucking, excavating, and infrastructure services in Golden, BC. Committed to safety, quality, and community, serving regional construction and railway needs.",
      page_hero("Our Story", [("/", "Home"), (None, "About")], "excavator-canyon", "40%") + f"""
<section class="section">
  <div class="wrap story">
    <div class="prose">
      <p class="lede">The Gottler brothers, Randy and Rene, founded Gottler Bros. Trucking &amp; Excavating Ltd. in 1994. The company grew from the family business, Gottler Contracting, which had been operating in Golden, BC since 1963.</p>
      <p>Raised in the construction industry, Randy and Rene were involved from an early age, developing the hands-on experience, work ethic, and commitment to quality that would become the foundation of the company. Their leadership established Gottler Bros. as a trusted provider of trucking, excavation, infrastructure, and railway support services throughout the Golden region.</p>
      <p>Today, Gottler Bros continues to build on that legacy under the leadership of <span class="lead-name">Tristen Taylor</span>.</p>
      <p>Tristen leads the company by providing strategic direction and overseeing overall operations. He is committed to delivering reliable infrastructure and railway support services while maintaining strong client relationships and high safety standards.</p>
      <p><a class="btn btn-line" href="/team/">Team {ICON_ARROW}</a></p>
    </div>
    <figure>
      <img src="{img('gottler-map')}" alt="Map of the Golden, BC region" loading="lazy">
      <div class="heritage"><img src="{img('gb-logo')}" alt="Gottler Bros. Trucking and Excavating Ltd. original logo" loading="lazy"></div>
    </figure>
  </div>
</section>
""" + CTA)


# ---------------------------------------------------------------- core values

VALUES = [
    ("Safety First", "Safety is our top priority. We protect the health of our people, communities, and environment, and believe all incidents are preventable.", "value-safety"),
    ("Integrity", "We act with honesty, transparency, and accountability, doing what’s right and upholding high ethical standards in every interaction.", "value-integrity"),
    ("Environmental Stewardship", "We protect land, water, and ecosystems by minimizing impact, meeting regulations, and improving for a sustainable future.", "value-environment"),
    ("Operational Excellence", "We deliver reliable, high-quality trucking and excavation services through expertise and discipline, getting it right the first time.", "value-excellence"),
    ("Respect &amp; Collaboration", "We value people, fostering respect, inclusion, teamwork, and collaboration with all partners.", "value-respect"),
    ("Community Commitment", "We act as responsible neighbours, listening, engaging openly, and creating positive long-term community outcomes.", "value-community"),
]
write("/core-values/", "Core Values",
      "Discover Gottler Bros' core values emphasizing safety, integrity, and community commitment in heavy construction, transportation, and excavation services in British Columbia.",
      page_hero("Our Values", [("/", "Home"), (None, "Our Company")], "values-hero", "55%") + """
<section class="section tint">
  <div class="wrap">
    <div class="values">
""" + "\n".join(f"""      <article class="value">
        <img src="{img(s)}" alt="" loading="lazy">
        <div class="body"><h2 class="display">{t}</h2><p>{p}</p></div>
      </article>""" for t, p, s in VALUES) + """
    </div>
  </div>
</section>
""" + CTA)


# ---------------------------------------------------------------- safety

TRAINING = [
    ("HS&amp;E Program", "All team members actively follow the Gottler Bros Health, Safety, and Environment program requirements."),
    ("First Aid Certification", "Team members maintain valid First Aid certification appropriate to their work environment."),
    ("Ground Disturbance", "Superintendents and equipment operators are certified in Ground Disturbance Level 2 where required."),
    ("WHMIS Certification", "Workers are trained in Workplace Hazardous Materials Information System standards"),
    ("TDG", "Personnel handling or transporting regulated materials hold current TDG certification."),
]
write("/safety/", "Safety",
      "Discover Gottler Bros Trucking &amp; Excavating Ltd's commitment to safety with certified safety programs, environmental stewardship, and compliance in heavy construction services.",
      page_hero("Health &amp; Safety", [("/", "Home"), (None, "Our Company")], "safety-hero") + f"""
<section class="section">
  <div class="wrap stack" style="gap:28px">
    <p class="kicker">{STRIPES}Safety</p>
    <h2 class="display h2">Safety is a core value at Gottler Bros.</h2>
    <p class="lede">We maintain comprehensive safety management systems across all service areas that meet regulatory and industry standards, with a strong commitment to preventing incidents and injuries.</p>
  </div>
</section>
<section class="section tint">
  <div class="wrap certs">
    <div class="cert">
      <a class="logo" href="https://www.bcforestsafe.org/" target="_blank" rel="noopener"><img src="/images/safe.webp" alt="SAFE Certified" loading="lazy"></a>
      <ul class="ticks">
        <li>Certificate of Recognition (COR) for Safety from BC Forest Safety</li>
        <li>Commitment to protecting people, property, and the environment</li>
        <li>Proactive health and safety program focused on injury prevention and environmental stewardship</li>
      </ul>
    </div>
    <div class="cert">
      <a class="logo" href="https://www.isnetworld.com/en" target="_blank" rel="noopener"><img src="/images/isnetworld.webp" alt="ISNetworld Member Contractor" loading="lazy"></a>
      <ul class="ticks">
        <li>Registered with ISNetworld</li>
        <li>Commitment to meeting and exceeding client and regulatory standards</li>
        <li>Focus on compliance, integrity, and continuous improvement</li>
      </ul>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="spec-rows">
""" + "\n".join(f'      <div class="spec-row"><h3 class="display">{t}</h3><p>{p}</p></div>' for t, p in TRAINING) + """
    </div>
  </div>
</section>
""" + CTA)


# ---------------------------------------------------------------- team

TEAM = [
    ("Tristen Taylor", "Owner", "Tristen leads Gottler Bros Trucking &amp; Excavating Ltd. in Golden, BC, providing strategic direction and overseeing overall company operations. He is committed to delivering reliable infrastructure and railway support services while maintaining strong client relationships and high safety standards.", "tristen@gottlerbros.com"),
    ("Gage Knowles", "Operations Manager", "Gage manages day-to-day field operations, coordinating crews, equipment, and project schedules to ensure efficient execution. He plays a key role in maintaining productivity while upholding the company’s safety and quality expectations.", "gage@gottlerbros.com"),
    ("Parker Cassie", "Superintendent", "Parker oversees on-site project execution, ensuring work is completed safely, on schedule, and in compliance with industry regulations. He provides leadership to field crews and maintains high standards across all infrastructure projects.", "parker@gottlerbros.com"),
    ("Andrew O’Dwyer", "Project Manager", "Andrew is a results-driven Project Estimator with a strong background in civil construction. He is responsible for preparing accurate and competitive cost estimates, supporting project planning, and contributing to successful project execution. With solid technical knowledge and hands-on field experience, Andrew focuses on efficiency, cost control, and ensuring projects are delivered to a high standard - done right from the start.", "andrew@gottlerbros.com"),
]
write("/team/", "Team",
      "Gottler Bros Trucking &amp; Excavating Ltd offers reliable infrastructure, railway, heavy construction, and trucking solutions with a focus on safety and quality in Golden, BC.",
      page_hero("Our Team", [("/", "Home"), (None, "Our Company")], "dump-truck-mountains", "55%") + """
<section class="section">
  <div class="wrap stack" style="gap:48px">
    <p class="lede">At Gottler Bros., our success comes from people who share our core values, work together, and take pride in doing the job right with integrity, humility, and respect.</p>
    <div class="team">
""" + "\n".join(f"""      <article class="person">
        <div class="mono-badge" aria-hidden="true">{''.join(w[0] for w in n.split())}</div>
        <div>
          <h2 class="display">{n}</h2>
          <p class="role">{r}</p>
          <p class="bio">{b}</p>
          <a class="mail" href="mailto:{m}">{m}</a>
        </div>
      </article>""" for n, r, b, m in TEAM) + """
    </div>
  </div>
</section>
""" + CTA)


# ---------------------------------------------------------------- careers

write("/careers/", "Careers",
      "Explore career opportunities at Gottler Bros Trucking &amp; Excavating Ltd. Join our team dedicated to safety, excellence, and community in the Columbia Valley region.",
      page_hero("Careers", [("/", "Home"), (None, "Our Company")], "careers-hero") + """
<section class="section tint">
  <div class="wrap">
    <div class="jobs">
""" + "\n".join(f"""      <a class="job" href="{h}">
        <img src="{img(s)}" alt="" loading="lazy">
        <div class="body"><h2 class="display">{t}</h2><span class="arrow" aria-hidden="true">{ICON_ARROW}</span></div>
      </a>""" for h, t, s in [("/gravel-truck-driver/", "Gravel Truck Driver", "truck-and-pup-2"),
                             ("/logging-truck-driver/", "Log Truck Driver", "log-truck-red"),
                             ("/administrative-assistant/", "Administration", "careers-admin")]) + """
    </div>
  </div>
</section>
""" + CTA)


def job(path, title, desc, meta, overview, resp, quals, assets, apply_email, apply_url):
    dl = "\n".join(f"        <div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in meta)
    button = (f'<a class="btn btn-red" href="{apply_url}" target="_blank" rel="noopener">Apply {ICON_ARROW}</a>' if apply_url
              else f'<a class="btn btn-red" href="mailto:{apply_email}">Apply {ICON_ARROW}</a>')
    assets_html = f'<div class="assets"><strong>Assets:</strong>{assets}</div>' if assets else ""
    body = page_hero(title, [("/", "Home"), ("/careers/", "Careers")]) + f"""
<section class="section">
  <div class="wrap posting">
    <div class="main">
      <div>
        <h2 class="display">Position Overview</h2>
        <p>{overview}</p>
      </div>
      <div>
        <h2 class="display">Key Responsibilities</h2>
        <ul class="bullets">
{chr(10).join(f'          <li>{r}</li>' for r in resp)}
        </ul>
      </div>
      <div class="stack">
        <h2 class="display" style="margin:0">Qualifications</h2>
        <ul class="bullets">
{chr(10).join(f'          <li>{q}</li>' for q in quals)}
        </ul>
        {assets_html}
      </div>
    </div>
    <aside class="aside" aria-label="General">
      <dl>
{dl}
      </dl>
      {button}
      <p class="note">To inquire, please submit your resume to <a href="mailto:{apply_email}">{apply_email}</a></p>
    </aside>
  </div>
</section>
"""
    write(path, title, desc, body)


GENERAL = [("Location", "Golden, BC"), ("Employment Type", "Full-Time / Seasonal"),
           ("Compensation", "Competitive hourly wage based on experience")]
ASSETS = "First Aid, WHMIS, TDG, Ground Disturbance Level 2"

job("/gravel-truck-driver/", "Gravel Truck Driver",
    "Gravel Truck Driver position with Gottler Bros. Trucking &amp; Excavating Ltd. in Golden, BC, supporting construction and infrastructure projects.",
    GENERAL,
    "We are seeking dependable and safety-oriented Gravel Truck Driver to support construction and infrastructure projects. This role involves operating company gravel trucks to safely transport aggregate and other materials between pits, plants, and active job sites while maintaining efficient and compliant hauling practices. Operators are responsible for completing vehicle inspections, ensuring proper loading and unloading, and working closely with site crews to keep material moving safely and efficiently.",
    ["Operate gravel trucks to transport aggregate and materials to and from job sites",
     "Perform safe loading and unloading of gravel, sand, and other materials",
     "Support road construction, maintenance, and infrastructure projects",
     "Coordinate with site supervisors and equipment operators for efficient material delivery",
     "Participate in winter operations including snow hauling and site support",
     "Complete pre-trip and post-trip vehicle inspections",
     "Perform basic vehicle care and report maintenance issues",
     "Adhere to all safety procedures, traffic regulations, and company policies"],
    ["Valid driver’s license (Class 1 preferred)", "Proven gravel truck operating experience",
     "Strong understanding of safe operating procedures", "Ability to work in outdoor and variable conditions",
     "Team-oriented and safety-focused"],
    ASSETS, "office@gottlerbros.com",
    "https://ca.indeed.com/cmp/Gottler-Bros.-Trucking-&amp;-Excavating-Ltd./jobs?jk=4c962af9cf1964d2&amp;start=0&amp;clearPrefilter=1")

job("/logging-truck-driver/", "Log Truck Driver",
    "Log Truck Driver position supporting forestry operations in Golden, BC.",
    GENERAL,
    "We are seeking dependable and safety-oriented Log Truck Drivers to support forestry operations. This role involves operating company log trucks to safely transport timber from cut blocks to mills or designated drop sites while maintaining safe, efficient, and compliant hauling practices. Drivers are responsible for vehicle inspections, secure loading practices, and working closely with forestry crews to ensure smooth and reliable operations.",
    ["Operate company trucks to transport materials, equipment, and tools to and from job sites",
     "Assist with loading and unloading materials and ensure loads are properly secured",
     "Deliver required supplies to support track maintenance and construction crews",
     "Drive safely on highways, rural roads, and active work sites",
     "Conduct daily vehicle inspections and basic maintenance checks",
     "Maintain accurate trip logs and follow company transportation procedures",
     "Assist site crews with tasks when required",
     "Maintain safe driving habits and follow all job site safety practices"],
    ["Valid Class 1 or Class 3 driver’s license", "Clean driver’s abstract",
     "Ability to work outdoors in all weather conditions",
     "Physically capable of assisting with loading, unloading, and light labour tasks",
     "Strong commitment to workplace and driving safety", "Ability to work independently and as part of a team"],
    ASSETS, "office@doublettimber.com", None)

job("/administrative-assistant/", "Administrative Assistant",
    "Administrative Assistant position with Gottler Bros. Trucking &amp; Excavating Ltd. in Golden, BC. Full-time, year round, $22-25/hour.",
    [("Location", "Golden, BC"), ("Employment Type", "Full-Time / Year Round"), ("Compensation", "$22-25/ Hour")],
    "We are seeking a dynamic and highly organized Administrative Assistant to join our team and support our daily operations with enthusiasm and professionalism. This vital role offers an exciting opportunity to be the backbone of our office environment, ensuring smooth administrative workflows, excellent customer interactions, and efficient office management. The ideal candidate will bring energy, attention to detail, and a proactive attitude to help us maintain a productive and welcoming workplace. Whether managing schedules, handling correspondence, or supporting team members, you will play a key role in fostering an organized and positive office atmosphere.",
    ["Serve as the first point of contact at the front desk, greeting visitors and clients with a friendly and professional demeanor.",
     "Manage phone systems, screen calls efficiently, and direct inquiries to appropriate team members.",
     "Handle all aspects of office management including filing, data entry, proofreading documents, and maintaining organized records.",
     "Use Microsoft Office 365 for creating, editing, and collaborating on documents.",
     "Support calendar management by scheduling appointments, meetings, and conference rooms while coordinating with team members’ schedules.",
     "Perform bookkeeping tasks using QuickBooks or similar accounting software to assist with invoicing, expense tracking, and basic financial record keeping.",
     "Provide excellent customer support by responding promptly to inquiries via phone or email and ensuring client needs are met efficiently.",
     "Maintain office supplies inventory and coordinate procurement to ensure smooth daily operations.",
     "Assist with clerical duties such as proofreading correspondence, preparing reports, and managing incoming/outgoing mail.",
     "Support special projects including data entry initiatives or event planning activities as needed.",
     "Demonstrate strong phone etiquette when communicating with clients, vendors, or internal staff.",
     "Uphold confidentiality of sensitive information while managing administrative tasks with precision and accuracy."],
    ["Proven experience as an Administrative Assistant or in a similar clerical or office support role.",
     "Exhibited strong proficiency in Microsoft Office 365 (Word, Excel, PowerPoint), and foundational computer literacy.",
     "Prior experience managing phone systems and front desk responsibilities in a professional setting.",
     "Familiarity with QuickBooks or other bookkeeping software is highly desirable.",
     "Strong organizational skills with the ability to prioritize tasks effectively in a fast-paced environment.",
     "Excellent communication skills, including phone etiquette and customer service excellence.",
     "Experience supporting calendar management for executives or teams is preferred.",
     "Knowledge of office procedures such as filing systems, data entry protocols, proofreading practices, and document management."],
    None, "office@gottlerbros.com", "https://ca.indeed.com/job/administrative-assistant-ca356ade75eb16d1")


# ---------------------------------------------------------------- affiliated

write("/affiliated/", "Affiliated Companies",
      "Gottler Bros. affiliated companies: Double T Energy Ltd. and Double T Timber Ltd.",
      page_hero("Affiliated Companies", [("/", "Home"), (None, "Our Company")], "plowing-composite", "35%") + f"""
<section class="section tint">
  <div class="wrap affils">
    <article class="affil">
      <div class="am"><img src="{img('plowing-composite')}" alt="Double T Energy Ltd. equipment" loading="lazy"></div>
      <div class="ab">
        <h2 class="display">Double T Energy Ltd.</h2>
        <p>Double T Energy Ltd. provides civil, oilfield, and renewable energy project support, including trucking, excavating, and construction services. The company offers heavy-equipment operation and earthworks expertise across a broad range of industrial and infrastructure projects in Western Canada.</p>
        <div class="links"><a href="http://www.doubletenergy.ca" target="_blank" rel="noopener">www.doubletenergy.ca</a><a href="mailto:office@doubletenergy.ca">office@doubletenergy.ca</a></div>
      </div>
    </article>
    <article class="affil">
      <div class="am logo"><img src="{img('double-t-timber')}" alt="Double T Timber Ltd. logo" loading="lazy"></div>
      <div class="ab">
        <h2 class="display">Double T Timber Ltd.</h2>
        <p>Double T Timber Ltd. is a forestry services company based in British Columbia, focused on timber harvesting and forestry operations. The company holds certification with the BC Forest Safety Council, demonstrating its commitment to safe and compliant practices in the forest sector.</p>
        <div class="links"><a href="mailto:office@doublettimber.com">office@doublettimber.com</a></div>
      </div>
    </article>
  </div>
</section>
""" + CTA)


# ---------------------------------------------------------------- services

def service(path, title, desc, hero, hero_pos, crumb, features, gal):
    feats = "\n".join(f"""      <div class="feature">
        <div class="feature-media"><img src="{img(s)}" alt="{e(t)}" loading="lazy"></div>
        <div class="feature-body">
          <h2 class="display h3">{t}</h2>
          {body}
        </div>
      </div>""" for t, body, s in features)
    write(path, crumb, desc,
          page_hero(title, [("/", "Home"), (None, "Services")], hero, hero_pos) + f"""
<section class="section">
  <div class="wrap features">
{feats}
  </div>
</section>
""" + (gallery(gal, crumb) if gal else "") + others(path) + CTA)


service("/railway/", "Railway Services",
        "Gottler Bros provides railway infrastructure and maintenance services, emergency response, and seasonal operations with a focus on safety and excellence in British Columbia.",
        "railway-hero", "60%", "Railway", [
            ("Railway Infrastructure", "<p>Our services include track maintenance and new construction, ensuring safe and efficient rail operations across a wide range of environments. We also specialize in bridge and structural repair, providing reliable solutions to maintain the integrity and longevity of critical infrastructure. In addition, we perform crossing rehabilitation to improve safety and functionality at rail crossings, along with ditching, culvert installation, and bank stabilization to support proper drainage, erosion control, and overall site stability.</p>", "railway-truck"),
            ("Emergency Response", "<p>We provide rapid mobilization for derailments, washouts, and urgent infrastructure repairs, ensuring critical issues are addressed quickly and efficiently. With 24/7 availability, our team is ready to respond at any time to minimize downtime, restore operations, and keep projects and transportation networks moving safely and reliably.</p>", "rock-excavation"),
            ("Vegetation &amp; Seasonal Operations", "<p>Our vegetation and seasonal operations services include brush cutting and right-of-way clearing to maintain safe access, improve visibility, and support reliable infrastructure operations. We also provide snow removal and winter support services, helping keep sites, roads, and transportation corridors operational during harsh weather conditions with timely and dependable response.</p>", "dozer-hillside"),
        ], None)

service("/heavy-construction/", "Heavy Construction",
        "Gottler Bros specializes in heavy construction for infrastructure, municipal, federal projects, and demolition, ensuring safe and efficient solutions across sectors.",
        "rip-rap-bridge", "50%", "Heavy Construction", [
            ("Site Preparation &amp; Earthworks", "<p>Gottler Bros provides complete site preparation services from the ground up. Our team handles clearing and grubbing to remove vegetation, trees, stumps, and surface obstacles, creating a clean foundation for construction. We perform both rough and finish grading to establish proper elevations, drainage, and site contours, ensuring projects are built on a stable and well-prepared surface. Our bulk excavation services efficiently move and manage large volumes of soil and material for commercial, industrial, and infrastructure projects. We also specialize in subgrade preparation, creating a strong, properly compacted base that supports long-term performance and structural integrity.</p>", "grader"),
            ("Infrastructure Development", "<p>Gottler Bros supports infrastructure projects with a range of earthworks and site development services tailored to the demands of large-scale construction. Our team provides road construction support, including grading, excavation, and site preparation to help projects stay on schedule and meet engineering requirements. We also offer railway support services, delivering the equipment and expertise needed for rail-related construction and maintenance work. For industrial developments, we perform comprehensive site preparation, earth moving, and infrastructure support to create safe and functional work sites. Our drainage and foundation preparation services ensure proper water management and stable building foundations, helping to protect long-term project performance and durability.</p>", "holt-creek-bridge"),
            ("Excavation &amp; Utility Installation", "<p>Gottler Bros delivers reliable underground construction and site servicing solutions for commercial, industrial, and municipal projects. Our services include trenching and back filling for utilities, drainage systems, and infrastructure installations, completed with a focus on safety and proper compaction. We provide underground utility installation for water, sewer, storm, and other essential service connections, ensuring systems are installed to specification and built for long-term performance. Our team also performs culvert installations to support effective drainage and water management across a variety of site conditions. From initial excavation through final connections, we provide comprehensive site servicing that prepares properties for development and ongoing operation.</p>", "utility-install"),
            ("Equipment &amp; Fleet Capability", "<p>Gottler Bros maintains a versatile fleet of heavy equipment and trucking assets capable of supporting projects of all sizes. Our experienced operators provide professional heavy equipment services for excavation, grading, site preparation, and infrastructure development. We offer trucking and material hauling solutions to efficiently transport aggregates, soil, equipment, and construction materials where they are needed. Through strong on-site project coordination, our team works closely with clients, contractors, and stakeholders to keep projects moving safely and efficiently. Whether operating in remote locations, industrial facilities, or challenging terrain, we are committed to delivering reliable results while maintaining the highest standards of safety, productivity, and professionalism.</p>", "excavator-hauler"),
        ], ["dozer-hillside-2", "dozer-snow", "rip-rap-bridge", "canyon-wall", "site-levelled", "cliff-road",
            "bridge-deck", "excavator-canyon", "canyon-work", "holt-creek-bridge", "bridge-underside", "grader-mountains",
            "dozer-snow-2", "excavator-hauler", "trench", "utility-install", "excavator-river"])

service("/mining/", "Mining Services",
        "Gottler Bros offers reliable mining support, including crushing, gravel production, and transportation services to keep your projects on schedule. Contact us today.",
        "crusher-dozer", "55%", "Mining", [
            ("Crushing &amp; Gravel Products", "<p>Gottler Bros provides crushing and aggregate production services to support construction, industrial, and infrastructure projects throughout the region. Our on-site rock crushing capabilities allow materials to be processed directly at the project location, reducing transportation costs and improving efficiency. We offer gravel screening and processing services to produce high-quality aggregates that meet project specifications. With custom material sizing options, we can create products tailored to specific construction, road building, and site development requirements. Whether supplying materials or supporting large-scale infrastructure projects, our team delivers dependable production services focused on quality, consistency, and efficiency.</p>", "crushing-1b"),
            ("Aggregate Supply", "<p>Gottler Bros supplies high-quality aggregate materials for construction, infrastructure, and industrial projects of all sizes. We provide screened gravel and crushed rock products that meet the demands of road construction, site development, and general earthworks. Our material offerings include road base, structural fill, and other essential aggregates designed to deliver strength, stability, and long-term performance. We can also produce custom aggregate blends to meet specific project requirements and engineering specifications. Backed by a dependable trucking fleet, we ensure reliable material delivery to keep projects supplied, on schedule, and operating efficiently.</p>", "crushing-4b"),
            ("Hauling", "<p>Gottler Bros provides dependable hauling and transportation services to support construction, industrial, and infrastructure projects throughout the region. Our fleet is equipped to handle bulk material transport, including aggregates, soil, rock, and other construction materials, ensuring resources arrive where they are needed and on schedule. We also specialize in heavy load and equipment hauling, safely moving machinery and oversized assets between project sites. Through effective on-site logistics coordination, our team helps streamline operations, reduce delays, and improve overall project efficiency. With a commitment to safety, reliability, and professional service, we deliver trucking solutions that keep projects moving forward.</p>", "truck-and-pup-glacier"),
        ], ["crusher-dozer-2", "crusher-slope", "crushing-site-1", "crushing-site-2", "crushing-1", "crushing-3",
            "crushing-site-3", "rock-excavation", "crushing-4", "crushing-2"])

service("/transportation/", "Transportation Services",
        "Expert transportation services including heavy equipment hauling, lowbed configurations, and site logistics, prioritizing safety and reliability in British Columbia.",
        "lowbed-excavator", "50%", "Transportation", [
            ("6 to 9 Axle Lowbed Configurations", "<p>Gottler Bros offers specialized heavy haul transportation with 6 to 9 axle lowbed configurations designed to move oversized and overweight equipment safely and efficiently. Our fleet can be configured to meet a wide range of load requirements, allowing us to transport heavy machinery, industrial components, and large construction equipment across diverse project environments. We manage provincial compliance and permitting requirements to ensure every move is completed in accordance with applicable regulations. From secure loading and route planning to final delivery, our team follows proven transport practices that prioritize safety, reliability, and the protection of valuable equipment.</p>", "lowbed-mountain"),
            ("Truck &amp; Pup", "<p>Gottler Bros operates truck and pup configurations that provide efficient, high-capacity hauling for construction, industrial, and infrastructure projects. Designed to move large volumes of aggregate, gravel, soil, and other materials, our fleet helps keep projects supplied while reducing transportation costs and delays. The flexibility of our truck and pup units allows for rapid deployment across a variety of job sites, from road construction and site development to large-scale earthworks operations. With experienced operators and a commitment to dependable service, we deliver reliable turnaround times that help maintain productivity and keep projects on schedule.</p>", "truck-and-pup-glacier-2"),
            ("End Dumps", "<p>Gottler Bros operates a fleet of end dump trailers designed for efficient, large-volume material transportation across construction, industrial, and infrastructure projects. Our end dumps are ideal for hauling bulk gravel, soil, rock, aggregates, and other construction materials, providing a cost-effective solution for high-production operations. With fast and efficient unloading capabilities, these units help keep active job sites productive and minimize downtime. Whether supporting road construction, site development, earthworks, or industrial projects, our end dump fleet delivers reliable material movement to keep projects running smoothly and on schedule.</p>", "end-dump"),
            ("Water Trucks", "<p>Gottler Bros provides water truck services to support safe, efficient, and compliant project operations. Our water trucks are used for dust control and suppression on construction sites, industrial facilities, haul roads, and other high-traffic work areas, helping to improve visibility and reduce airborne particulates. We also provide road and site watering services to maintain surface conditions and support daily operations. During construction activities, our water trucks assist with compaction by providing the moisture required to achieve proper material density and stability. By supporting environmental and regulatory requirements, we help clients maintain safe work environments while minimizing the impact of dust and site operations.</p>", "water-truck"),
        ], ["lowbed-excavator", "lowbed-mountain", "blue-dump-truck", "truck-trailer-excavator", "truck-and-pup-1",
            "lowbed-loader", "dump-trucks", "end-dump", "truck-and-pup-glacier-2", "dump-truck-mountains",
            "dump-truck-pup", "water-truck-2", "truck-and-pup-2"])

service("/forestry/", "Forestry Services",
        "Expert forestry support including road, bridge construction, log hauling, and mechanical harvesting. Committed to safety and efficiency in forestry operations.",
        "log-truck-snow", "60%", "Forestry", [
            ("Road &amp; Bridge Construction", "<p>Gottler Bros provides comprehensive road and bridge construction support for industrial, resource, and infrastructure projects. Our team specializes in resource road development, creating durable access routes that support transportation, construction, and operational needs in challenging environments. We perform bridge installation and replacement projects with a focus on safety, quality, and long-term reliability. Our services also include culvert installation and drainage control to manage water flow, protect infrastructure, and maintain road integrity. From site grading to structural preparation, we deliver the groundwork and construction support needed to build safe, dependable transportation networks.</p>", "holt-creek-bridge"),
            ("Log Hauling &amp; Mechanical Harvesting", '<p>Through our affiliated company, <a href="/affiliated/"><strong>Double T Timber Ltd.</strong></a></p><p>Inquire: <a href="mailto:office@doublettimber.com">office@doublettimber.com</a></p>', "log-truck-red-2"),
        ], ["forest-site", "excavator-snow", "log-truck-snow-2", "log-loader", "log-loader-fog", "excavator-logs",
            "log-truck-red", "logs-cody"])


# ---------------------------------------------------------------- portfolio

PROJECTS = [
    ("Kicking Horse Canyon Constructors", "Phase 4", "3 Years", "canyon-work",
     ["Slope stabilization and channel work", "Drainage and culvert installation",
      "Rip rap, gabion walls, and dumpsites", "HDPE and FSR construction"]),
    ("CWP Constructors Ltd.", "Poboktan Crk Bridge Rehab", "1 Year", "poboktan-bridge",
     ["Civil works including rip rap placement", "Abutment excavation and backfilling",
      "Grade preparation for asphalt placement", "Topsoil placement and landscaping"]),
    ("Silverado Site Services Ltd.", "Holt Crk Bridge", "1 Week", "holt-bridge-install",
     ["Removal and installation of a new 60-foot steel girder bridge", "Rip rap installation", "Site grading and drainage"]),
    ("Ministry of Forests", "Blaeberry FSR Rip Rap", "3 Months", "blaeberry-rip-rap",
     ["Clearing and grubbing", "Drill, blast, and sorting of rip rap (25 kg to 1,000 kg classes)",
      "Hauling and placement of rip rap for future installation"]),
    ("Lake Louise Ski Area Ltd.", "Redemption Ridge", "7 Months", "ski-lift",
     ["Clearing, grubbing, and excavation", "Foundation prep and fine grading",
      "Rock breaking and tower base back-fill", "Material transport, culverts, and drainage installation"]),
]
write("/portfolio/", "Portfolio",
      "Selected Gottler Bros. projects: Kicking Horse Canyon, Poboktan Creek Bridge, Holt Creek Bridge, Blaeberry FSR and Lake Louise Ski Area.",
      page_hero("Portfolio", [("/", "Home"), (None, "Portfolio")], "canyon-work", "55%") + """
<section class="section tint">
  <div class="wrap projects">
""" + "\n".join(f"""    <article class="project">
      <div class="pm"><img src="{img(s)}" alt="{e(p)}" loading="lazy"></div>
      <div class="pb">
        <p class="client">{c}</p>
        <h2 class="display">{p}</h2>
        <span class="chip"><b>Duration:</b> {d}</span>
        <ul class="ticks">
{chr(10).join(f'          <li>{x}</li>' for x in items)}
        </ul>
      </div>
    </article>""" for c, p, d, s, items in PROJECTS) + """
  </div>
</section>
""" + CTA)


# ---------------------------------------------------------------- contact

write("/contact/", "Contact",
      "Contact Gottler Bros Trucking &amp; Excavating Ltd for heavy construction, railway, mining, and transportation services in British Columbia. Reach out for inquiries or career opportunities.",
      page_hero("Contact", [("/", "Home"), (None, "Contact")]) + f"""
<section class="section">
  <div class="wrap contact-grid">
    <div class="contact-list">
      <div class="contact-item"><span class="k">Phone</span><span class="v"><a class="big" href="tel:+12503446480">(250) 344-6480</a></span></div>
      <div class="contact-item"><span class="k">Email</span><span class="v"><a href="mailto:office@gottlerbros.com">office@gottlerbros.com</a></span></div>
      <div class="contact-item"><span class="k">Address</span><address class="v" style="font-style:normal">1141 11th Ave North,<br>Golden, British Columbia, V0A 1H2</address></div>
      <div class="contact-item"><span class="k">Hours</span><span class="v mono">Monday - Friday<br>8:00 am - 4:30 pm</span></div>
    </div>
    <div class="contact-photo"><img src="{img('contact-trucks')}" alt="Gottler Bros. trucks" loading="lazy"></div>
  </div>
</section>
""")


# ---------------------------------------------------------------- old URLs

redirect("/portfollio/", "/portfolio/")
redirect("/ourcompany/", "/core-values/")
redirect("/services/", "/railway/")

print("Built site.")
