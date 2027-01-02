# -*- coding: utf-8 -*-
"""Static site generator for Positron 3D.
Run from anywhere: python _build/build.py  (writes pages to repo root)."""
import os, re, sys, tomllib
io = sys.stdout
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

NAV_ITEMS = [
    ("Home", "index.html"),
    ("Our Projects ▾", "printers.html"),  # dropdown handled specially
    ("Documentation", "documentation.html"),
    ("Gallery", "gallery.html"),
    ("Blog", "blog.html"),
    ("Merch", "https://nomadsgalaxy-shop.fourthwall.com"),
    ("Credits", "credits.html"),
    ("Contact", "contact.html"),
]

BSKY = '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor"><path d="M5.7 3.3C8.2 5.2 10.9 9 12 11c1.1-2 3.8-5.8 6.3-7.7 1.8-1.4 4.7-2.4 4.7.9 0 .7-.4 5.5-.6 6.3-.7 2.6-3.4 3.3-5.7 2.9 4.1.7 5.1 3 2.9 5.3-4.3 4.4-6.1-1.1-6.6-2.5-.1-.3-.2-.4-.2-.3-.1-.1-.1 0-.2.3-.5 1.4-2.3 6.9-6.6 2.5-2.2-2.3-1.2-4.6 2.9-5.3-2.3.4-5-.3-5.7-2.9C2.7 9.8 2.3 5 2.3 4.2c0-3.3 2.9-2.3 4.7-.9z"/></svg>'
GH = '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor"><path d="M12 .5C5.7.5.5 5.7.5 12c0 5.1 3.3 9.4 7.9 10.9.6.1.8-.3.8-.6v-2c-3.2.7-3.9-1.5-3.9-1.5-.5-1.3-1.3-1.7-1.3-1.7-1.1-.7 0-.7 0-.7 1.2 0 1.8 1.2 1.8 1.2 1 1.8 2.7 1.3 3.4 1 .1-.8.4-1.3.7-1.6-2.6-.3-5.3-1.3-5.3-5.8 0-1.3.5-2.3 1.2-3.1-.1-.3-.5-1.5.1-3.1 0 0 1-.3 3.3 1.2a11.5 11.5 0 016 0C17 4.6 18 4.9 18 4.9c.6 1.6.2 2.8.1 3.1.8.8 1.2 1.8 1.2 3.1 0 4.5-2.7 5.5-5.3 5.8.4.4.8 1.1.8 2.3v3.3c0 .3.2.7.8.6 4.6-1.5 7.9-5.8 7.9-10.9C23.5 5.7 18.3.5 12 .5z"/></svg>'
DISCORD = '<svg viewBox="0 -28.5 256 256" width="18" height="18" preserveAspectRatio="xMidYMid"><path fill="currentColor" fill-rule="nonzero" d="M216.856339,16.5966031 C200.285002,8.84328665 182.566144,3.2084988 164.041564,0 C161.766523,4.11318106 159.108624,9.64549908 157.276099,14.0464379 C137.583995,11.0849896 118.072967,11.0849896 98.7430163,14.0464379 C96.9108417,9.64549908 94.1925838,4.11318106 91.8971895,0 C73.3526068,3.2084988 55.6133949,8.86399117 39.0420583,16.6376612 C5.61752293,67.146514 -3.4433191,116.400813 1.08711069,164.955721 C23.2560196,181.510915 44.7403634,191.567697 65.8621325,198.148576 C71.0772151,190.971126 75.7283628,183.341335 79.7352139,175.300261 C72.104019,172.400575 64.7949724,168.822202 57.8887866,164.667963 C59.7209612,163.310589 61.5131304,161.891452 63.2445898,160.431257 C105.36741,180.133187 151.134928,180.133187 192.754523,160.431257 C194.506336,161.891452 196.298154,163.310589 198.110326,164.667963 C191.183787,168.842556 183.854737,172.420929 176.223542,175.320965 C180.230393,183.341335 184.861538,190.991831 190.096624,198.16893 C211.238746,191.588051 232.743023,181.531619 254.911949,164.955721 C260.227747,108.668201 245.831087,59.8662432 216.856339,16.5966031 Z M85.4738752,135.09489 C72.8290281,135.09489 62.4592217,123.290155 62.4592217,108.914901 C62.4592217,94.5396472 72.607595,82.7145587 85.4738752,82.7145587 C98.3405064,82.7145587 108.709962,94.5189427 108.488529,108.914901 C108.508531,123.290155 98.3405064,135.09489 85.4738752,135.09489 Z M170.525237,135.09489 C157.88039,135.09489 147.510584,123.290155 147.510584,108.914901 C147.510584,94.5396472 157.658606,82.7145587 170.525237,82.7145587 C183.391518,82.7145587 193.761324,94.5189427 193.539891,108.914901 C193.539891,123.290155 183.391518,135.09489 170.525237,135.09489 Z"/></svg>'

def header(active):
    links = []
    for label, href in NAV_ITEMS:
        if label.startswith("Our Projects"):
            cur = ' aria-current="page"' if active in ("printers","positron","proton","prusawire","gluon","painter") else ""
            links.append(
                '<li class="nav__item dropdown">'
                f'<a href="printers.html" aria-haspopup="true"{cur}>Our Projects ▾</a>'
                '<ul class="dropdown__menu">'
                '<li><a href="positron.html">Positron</a></li>'
                '<li><a href="painter.html">Paint Your Positron</a></li>'
                '<li><a href="proton.html">Proton</a></li>'
                '<li><a href="prusawire.html">Prusawire</a></li>'
                '<li><a href="gluon.html">Gluon Extruder</a></li>'
                '</ul></li>')
            continue
        ext = ' target="_blank" rel="noopener"' if href.startswith("http") else ""
        key = href.replace(".html","")
        cur = ' aria-current="page"' if key == active else ""
        links.append(f'<li><a href="{href}"{ext}{cur}>{label}</a></li>')
    links_html = "\n          ".join(links)
    return f'''  <header class="site-header">
    <div class="container">
      <nav class="nav" aria-label="Main navigation">
        <a class="nav__brand" href="index.html"><img src="assets/img/logo.svg" alt="Positron 3D"></a>
        <ul class="nav__links">
          {links_html}
        </ul>
        <div class="nav__social">
          <a href="https://bsky.app/profile/positron3d.com" target="_blank" rel="noopener" aria-label="Bluesky">{BSKY}</a>
          <a href="https://github.com/Positron3D" target="_blank" rel="noopener" aria-label="GitHub">{GH}</a>
        </div>
        <div class="nav__cta"><a class="btn btn--sm" href="contact.html">About / Contact</a></div>
        <button class="nav__toggle" aria-label="Toggle menu" aria-expanded="false">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M3 6h18M3 12h18M3 18h18"/></svg>
        </button>
      </nav>
    </div>
  </header>'''

def footer(extra_scripts=""):
    return f'''  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-brand" style="max-width:280px">
          <img src="assets/img/logo.svg" alt="Positron 3D">
          <p>Compact, portable, capable. The ultimate open-source portable 3D printer.</p>
          <p>📍 Philadelphia, PA</p>
        </div>
        <div class="footer-col">
          <h4>Projects</h4>
          <ul>
            <li><a href="positron.html">Positron</a></li>
            <li><a href="proton.html">Proton</a></li>
            <li><a href="prusawire.html">Prusawire</a></li>
            <li><a href="gluon.html">Gluon Extruder</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h4>Explore</h4>
          <ul>
            <li><a href="documentation.html">Documentation</a></li>
            <li><a href="painter.html">Paint Your Positron</a></li>
            <li><a href="gallery.html">Gallery</a></li>
            <li><a href="blog.html">Blog</a></li>
            <li><a href="credits.html">Credits</a></li>
            <li><a href="https://www.printables.com/@Positron3D_4402425" target="_blank" rel="noopener">Printables</a></li>
            <li><a href="https://nomadsgalaxy-shop.fourthwall.com" target="_blank" rel="noopener">Merch</a></li>
            <li><a href="contact.html">Contact</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h4>Community</h4>
          <div class="footer-social">
            <a href="https://discord.gg/positron" target="_blank" rel="noopener" aria-label="Discord">{DISCORD}</a>
            <a href="https://bsky.app/profile/positron3d.com" target="_blank" rel="noopener" aria-label="Bluesky">{BSKY}</a>
            <a href="https://github.com/Positron3D" target="_blank" rel="noopener" aria-label="GitHub">{GH}</a>
          </div>
          <p style="margin-top:16px"><a class="btn btn--sm" href="https://www.paypal.com/donate/?hosted_button_id=P3WHJNXLBCJDA" target="_blank" rel="noopener">♥ Donate</a></p>
        </div>
      </div>
      <div class="footer-bottom">
        <span>© 2026 Positron3D Design Group</span>
        <span>Open source · Built by the community</span>
      </div>
    </div>
  </footer>

{extra_scripts}  <script src="assets/js/main.js"></script>
</body>
</html>'''

def page(active, title, desc, body, extra_head="", extra_scripts=""):
    head = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:type" content="website">
  <link rel="icon" type="image/png" href="assets/img/logo-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/css/style.css">
{extra_head}</head>
<body>

'''
    return head + header(active) + "\n\n" + body + "\n\n" + footer(extra_scripts) + "\n"

def page_hero(title, sub, img):
    return f'''  <section class="page-hero">
    <div class="page-hero__bg" style="background-image:url('assets/img/{img}')"></div>
    <div class="container">
      <h1>{title}</h1>
      <p class="lead center">{sub}</p>
    </div>
  </section>'''

def write(name, html):
    with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
        f.write(html)
    io.write("wrote %s (%d bytes)\n" % (name, len(html)))

# ---------------------------------------------------------------- PARTNERS
# One grid, shared by the homepage and Credits.
PARTNER_GRID = '''      <div class="logos">
        <a class="logo-card" href="https://ldomotion.com" target="_blank" rel="noopener"><div class="logo-card__chip" style="--chip-bg:#35669a;padding:16px 8px"><img src="assets/img/partner-ldo.webp" alt="LDO Motors"></div><h3>LDO Motors</h3></a>
        <a class="logo-card" href="https://sendcutsend.com" target="_blank" rel="noopener"><div class="logo-card__chip" style="--chip-bg:#cc2127;padding:8px"><img src="assets/img/partner-sendcutsend.png" alt="SendCutSend"></div><h3>SendCutSend</h3></a>
        <a class="logo-card" href="https://siraya.tech/?sca_ref=10844692.cJs7XSw1FJ" target="_blank" rel="noopener"><div class="logo-card__chip"><img src="assets/img/partner-siraya.png" alt="Siraya Tech"></div><h3>Siraya Tech - Filaments and Resins</h3></a>
        <a class="logo-card" href="https://www.prusa3d.com/#a_aid=nomad&a_bid=11110002" target="_blank" rel="noopener"><div class="logo-card__chip" style="--chip-bg:#fd5000"><img src="assets/img/partner-prusa.png" alt="Prusa Research"></div><h3>Prusa Research</h3></a>
        <a class="logo-card" href="https://numakers.com/Positron3d" target="_blank" rel="noopener"><div class="logo-card__chip"><img src="assets/img/partner-numakers.webp" alt="Numakers"></div><h3>Numakers - Filaments</h3></a>
        <a class="logo-card" href="https://kb-3d.com/store/affiliatepage/2143-kb3d-x-nomad.html?affp=22155" target="_blank" rel="noopener"><div class="logo-card__chip"><img src="assets/img/partner-kb3d.svg" alt="KB3D"></div><h3>KB3D - Positron Kits and Posi-Wrap</h3></a>
      </div>
'''

# ---------------------------------------------------------------- HOME
home_body = '''  <section class="hero">
    <div class="hero__bg" style="background-image:url('assets/img/hero.jpg')"></div>
    <div class="hero__inner">
      <p class="eyebrow">Open-source 3D printing</p>
      <h1>Compact. <span class="highlight">Portable.</span> Capable.</h1>
      <p class="lead">Positron is the ultimate portable 3D printer — lightweight, reliable, and fully open source, with an assembly approachable for makers of every skill level.</p>
      <div class="hero__cta">
        <a class="btn" href="printers.html">Explore Our Projects</a>
        <a class="btn btn--ghost" href="positron.html">Build Your Own</a>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <h2 class="center">Official Project Partners</h2>
      <p class="lead center" style="margin-bottom:46px">The makers and manufacturers who help bring Positron to life.</p>
      <!-- Partner chips: match each chip to its logo (--chip-bg) and trim logo padding. See the "partners / logos" note in assets/css/style.css. -->
''' + PARTNER_GRID + '''      <img class="section-photo" src="assets/img/3dprinttopia-sponsors.jpg" alt="Two Positron printers on a table at 3DPrintTopia, with partner plates, including SendCutSend, in front of them" width="2000" height="1333" loading="lazy">
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="grid grid--3">
        <article class="card">
          <div class="card__media"><img src="assets/img/card-printers.jpg" alt="Positron printer" loading="lazy"></div>
          <div class="card__body"><h3>Our Projects</h3><p>Meet the Positron, Prusawire, and more chaotic projects.</p><a class="btn btn--sm" href="printers.html">More Details</a></div>
        </article>
        <article class="card">
          <div class="card__media"><img src="assets/img/community-1.jpg" alt="Building a Positron kit" loading="lazy"></div>
          <div class="card__body"><h3>Documentation</h3><p>Got the kit? Time to build! Guides, the Wiki, and source files.</p><a class="btn btn--sm" href="documentation.html">More Details</a></div>
        </article>
        <article class="card">
          <div class="card__media"><img src="assets/img/card-discord.jpg" alt="Positron community" loading="lazy"></div>
          <div class="card__body"><h3>Discord Community</h3><p>Join our Discord for additional resources, support, and community mods.</p><a class="btn btn--sm" href="https://discord.gg/positron" target="_blank" rel="noopener">More Details</a></div>
        </article>
      </div>
    </div>
  </section>

  <section class="section section--alt">
    <div class="container">
      <div class="split split--rev">
        <div class="split__text">
          <p class="eyebrow">About Us</p>
          <h2>Positron 3D</h2>
          <p>We are a group of creators with a passion for breaking the mold. The Positron printer was meant to be an ultra-portable solution, so that makers can take their craft mobile.</p>
          <a class="btn" href="contact.html">Learn more</a>
        </div>
        <div class="split__media"><img src="assets/img/about.jpg" alt="Positron printer detail"></div>
      </div>
    </div>
  </section>

  <section class="banner">
    <div class="banner__bg" style="background-image:url('assets/img/banner.jpg')"></div>
    <div class="container"><h2>Compact, <span class="highlight">Portable</span>, Capable.</h2></div>
  </section>


  <section class="section section--alt">
    <div class="container">
      <div class="split">
        <div class="split__text">
          <p class="eyebrow">Positron v3.2 Features</p>
          <h2>Award-nominated by design</h2>
          <p>The Positron Printer has been nominated for the 3D Printing Industry Awards — Best Desktop FFF 3D Printer of the Year. Here's why:</p>
          <div class="grid" style="gap:22px;margin-top:24px">
            <div class="feature"><div class="feature__icon">⚙️</div><div><h4>Fast &amp; Reliable</h4><p>Using high-quality hardware and a lightweight toolhead, the Positron pushes plastic at up to 30 mm³/s with its high-flow hotend.</p></div></div>
            <div class="feature"><div class="feature__icon">📦</div><div><h4>Compact</h4><p>The Positron sports the largest print-volume-to-printer-size ratio of any printer on the market — perfect for tight spaces, or packing in as many as possible.</p></div></div>
            <div class="feature"><div class="feature__icon">🔧</div><div><h4>Easily Repairable</h4><p>Most components are accessible within just a few screws, so almost any part can be replaced or repaired as needed.</p></div></div>
          </div>
        </div>
        <div class="split__media center"><img src="assets/img/award.webp" alt="3D Printing Industry Awards 2024 — Nominated, Desktop FFF" style="max-width:min(340px, 100%);margin:0 auto"></div>
      </div>
    </div>
  </section>'''
write("index.html", page("index", "Positron 3D — Compact, Portable, Capable",
      "Positron is the ultimate portable 3D printer designed to be lightweight, reliable, and capable. Fully open source and an approachable assembly.", home_body))

# ---------------------------------------------------------------- PRINTERS
printers_body = page_hero("Our Projects", "At Positron 3D, we make printers fun. Here are a few of our chaotic projects.", "feature-bg.jpg") + '''

  <section class="section">
    <div class="container">
      <div class="grid grid--2 grid--projects">
        <article class="card">
          <div class="card__media"><img src="assets/img/printer-positron.jpg" alt="Positron v3.2" loading="lazy"></div>
          <div class="card__body"><h3>Positron v3.2</h3><p>Fits in a filament box — the first of our chaotic projects.</p><div class="btn-row"><a class="btn btn--sm" href="positron.html">Buy</a><a class="btn btn--sm btn--ghost" href="https://wiki.positron3d.com/Printers/Positron/" target="_blank" rel="noopener">Documentation</a></div></div>
        </article>
        <article class="card">
          <div class="card__media"><img src="assets/img/printer-proton.jpg" alt="Proton" loading="lazy"></div>
          <div class="card__body"><h3>Proton</h3><p>Aka the Anti-Proton — our tech demo of how big a Positron can go.</p><a class="btn btn--sm" href="proton.html">Details</a></div>
        </article>
        <article class="card">
          <div class="card__media"><img src="assets/img/printer-prusawire.jpg" alt="Prusawire" loading="lazy"></div>
          <div class="card__body"><h3>Prusawire</h3><p>Our 2025 April Fools joke that grew into a real printer.</p><div class="btn-row"><a class="btn btn--sm" href="https://prusawire.positron3d.com/bom.html" target="_blank" rel="noopener">Get Parts</a><a class="btn btn--sm btn--ghost" href="https://prusawire.positron3d.com" target="_blank" rel="noopener">Documentation</a></div></div>
        </article>
        <article class="card">
          <div class="card__media"><img src="assets/img/gluon-side.jpg" alt="Gluon extruder" loading="lazy"></div>
          <div class="card__body"><h3>Gluon Extruder</h3><p>A tiny 6:1 extruder that hides its gears behind the motor.</p><a class="btn btn--sm" href="gluon.html">Details</a></div>
        </article>
      </div>
    </div>
  </section>'''
write("printers.html", page("printers", "Our Projects | Positron 3D",
      "At Positron 3D, we make printers fun. Explore the Positron, Proton, Prusawire, and Gluon extruder.", printers_body))

# ---------------------------------------------------------------- POSITRON
positron_body = page_hero("Get a Positron", "The Positron v3.2 comes as a complete D.I.Y. kit. Pick a store near you, or print and source the parts yourself.", "card-printers.jpg") + '''

  <section class="section">
    <div class="container">
      <h2 class="center">Buy a Kit</h2>
      <p class="lead center" style="margin-bottom:46px">Kits sell out, so check more than one store.</p>
      <div class="grid grid--4">
        <div class="region-block"><h3>USA / Canada</h3>
          <a class="store" href="https://collabs.shop/tzhpj4" target="_blank" rel="noopener"><b>West 3D *</b><span class="loc"></span></a>
          <a class="store" href="https://www.fabreeko.com/products/positron-v3-2-3d-printer-kit-by-ldo" target="_blank" rel="noopener"><b>Fabreeko</b><span class="loc">Florida</span></a>
          <a class="store" href="https://kb-3d.com/store/positron/1154-ldo-positron-v32-3d-printer-build-kit-1714355343710.html?affp=22155" target="_blank" rel="noopener"><b>KB3D *</b><span class="loc">Ohio</span></a>
          <a class="store" href="https://www.matterhackers.com/store/l/ldo-positron-3d-printer-kit/sk/MVXG5G0R" target="_blank" rel="noopener"><b>MatterHackers</b><span class="loc">PA / CA</span></a>
        </div>
        <div class="region-block"><h3>UK</h3>
          <a class="store" href="https://www.onetwo3d.co.uk/product/ldo-positron-3-2-diy-kit/" target="_blank" rel="noopener"><b>OneTwo3D</b><span class="loc"></span></a>
        </div>
        <div class="region-block"><h3>EU / Israel</h3>
          <a class="store" href="https://levendigs.com/products/pre-order-ldo-positron-v3-2-kit-ldo-motors" target="_blank" rel="noopener"><b>Levendigs</b><span class="loc">Netherlands</span></a>
          <a class="store" href="https://en.ravmeimad.shop/product-page/ldo-positron-v3-2-diy-kit" target="_blank" rel="noopener"><b>Ravmeimad</b><span class="loc">Israel</span></a>
        </div>
        <div class="region-block"><h3>Australia</h3>
          <a class="store" href="https://store.dremc.com.au/products/ldo-positron-v3-2-diy-kit" target="_blank" rel="noopener"><b>DREMC</b><span class="loc">Brisbane</span></a>
        </div>
      </div>
      <p class="center" style="margin-top:30px">No store near you? <a href="https://ldomotion.com/resellers" target="_blank" rel="noopener">See all LDO resellers →</a></p>
      <p class="center" style="color:var(--muted)">* Affiliate link. It helps support the Positron Project.</p>
    </div>
  </section>

  <section class="section section--alt">
    <div class="container">
      <h2 class="center">Parts</h2>
      <p class="lead center" style="margin-bottom:46px">Most kits don't include the 3D-printed parts. Buy a set, or print your own.</p>
      <div class="grid grid--3">
        <div class="region-block"><h3>Printed Parts</h3>
          <p>Ready-made sets, produced by Positron 3D.</p>
          <a class="store" href="https://collabs.shop/lk3cdn" target="_blank" rel="noopener"><b>West 3D *</b><span class="loc">USA</span></a>
          <a class="store" href="https://www.fabreeko.com/products/printed-parts-for-positron-v3-2-3d-printer-ldo-kit" target="_blank" rel="noopener"><b>Fabreeko</b><span class="loc">Florida</span></a>
          <a class="store" href="https://kb-3d.com/store/positron/1147-8341-printed-parts-kit-for-positron-v32-multiple-colors-1714569690334.html?affp=22155" target="_blank" rel="noopener"><b>KB3D *</b><span class="loc">Ohio</span></a>
        </div>
        <div class="region-block"><h3>Print Your Own</h3>
          <p>Free files. Print most parts in ABS or ASA.</p>
          <a class="store" href="painter.html"><b>Try Your Colors</b><span class="loc">3D preview</span></a>
          <a class="store" href="https://www.printables.com/model/932474-positron-3d-parts" target="_blank" rel="noopener"><b>Printables</b><span class="loc">All parts</span></a>
          <a class="store" href="https://github.com/Positron3D/Positron" target="_blank" rel="noopener"><b>GitHub</b><span class="loc">Newest files</span></a>
        </div>
        <div class="region-block"><h3>Spare Parts</h3>
          <p>Single parts for repairs and self-sourcing.</p>
          <a class="store" href="https://kb-3d.com/store/affiliatepage/2143-kb3d-x-nomad.html?affp=22155" target="_blank" rel="noopener"><b>KB3D *</b><span class="loc">Ohio</span></a>
          <a class="store" href="https://www.fabreeko.com/collections/positron-3d" target="_blank" rel="noopener"><b>Fabreeko</b><span class="loc">Florida</span></a>
          <a class="store" href="https://levendigs.com/nl/collections/positron-kits-and-parts" target="_blank" rel="noopener"><b>Levendigs</b><span class="loc">Netherlands</span></a>
        </div>
      </div>
      <p class="center" style="margin-top:30px;color:var(--muted)">* Affiliate link. It helps support the Positron Project.</p>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <h2 class="center" style="margin-bottom:46px">Why a Positron?</h2>
      <div class="grid grid--3">
        <div class="feature feature--center"><div class="feature__icon">✈️</div><div><h4>Portable</h4><p>Passed through over 50 airports, the Positron adheres to FAA regulations and counts as a personal item on most airlines. #DontPrintOnPlanes</p></div></div>
        <div class="feature feature--center"><div class="feature__icon">💎</div><div><h4>High Quality</h4><p>Positron kits are made of high-quality machined parts, ensuring they survive the travel.</p></div></div>
        <div class="feature feature--center"><div class="feature__icon">🔓</div><div><h4>Open Source</h4><p>Completely open source — customize the printer however you see fit to better suit your needs. Make it your own.</p></div></div>
      </div>
      <p class="center" style="margin-top:46px"><a class="btn" href="https://wiki.positron3d.com/Printers/Positron/" target="_blank" rel="noopener">Read the Documentation</a></p>
    </div>
  </section>

  <section class="section section--alt">
    <div class="container">
      <h2 class="center">Positron v3 Forks</h2>
      <p class="lead center" style="margin-bottom:46px">We no longer support the original v3, but these community forks carry it on.</p>
      <div class="grid grid--3">
        <article class="card"><div class="card__body"><h3>Positron LT</h3><p>The first Positron fork to make the original v3 more accessible. Many LT team members are now part of the Positron team.</p><a class="btn btn--sm" href="https://github.com/Audiotronix/Positron_LT" target="_blank" rel="noopener">Details</a></div></article>
        <article class="card"><div class="card__body"><h3>JourneyMaker</h3><p>One of the first Positron v3 forks with machined parts available.</p><a class="btn btn--sm" href="https://github.com/mcfazio2001/JourneyMaker-Positron" target="_blank" rel="noopener">Details</a></div></article>
        <article class="card"><div class="card__body"><h3>Lemontron</h3><p>Building off the LT and JourneyMaker, the Lemontron turns the v3 into an easy-to-print unibody design.</p><a class="btn btn--sm" href="https://lemontron.com" target="_blank" rel="noopener">Details</a></div></article>
      </div>
    </div>
  </section>'''
write("positron.html", page("positron", "Buy a Positron v3.2 | Positron 3D",
      "The Positron v3.2 portable 3D printer — D.I.Y. kits, parts, and forks. Find where to buy worldwide.", positron_body))

# ---------------------------------------------------------------- PROTON
# Color painter: 3D preview of the printed parts in any primary/accent colors.
# Logic in assets/js/painter.js; model in assets/models/positron-v3-2.json (from the v3.2.2 CAD).
painter_body = '''  <section class="page-hero painter-hero">
    <div class="page-hero__bg" style="background-image:url('assets/img/card-printers.jpg')"></div>
    <div class="container">
      <h1>Paint Your Positron</h1>
      <p class="lead center">Try filament colors on the Positron v3.2 before you print a single part.</p>
    </div>
  </section>

  <section class="section section--tight">
    <div class="container painter">
      <div class="painter__stage" id="stage">
        <canvas id="view" role="img" aria-label="3D view of a Positron v3.2 in the chosen colors"></canvas>
        <p class="painter__hint" id="hint">Loading the printer…</p>
        <div id="partbox" class="painter__part" hidden>
          <h3 id="pname"></h3>
          <div class="painter__row"><input type="color" id="pcol" aria-label="Color for this part"><button class="btn btn--sm btn--ghost" id="preset">Back to scheme</button><button class="btn btn--sm btn--ghost" id="pclose">Done</button></div>
        </div>
        <div class="painter__views" id="views"></div>
      </div>
      <div class="painter__panel">
        <div><h3>Colors</h3><div id="cols"></div>
          <div class="painter__row"><button class="btn btn--sm btn--ghost" id="undo">Undo</button><button class="btn btn--sm btn--ghost" id="swap">Swap</button><button class="btn btn--sm" id="copy">Copy Colors</button></div>
          <p class="painter__msg" id="msg" aria-live="polite"></p></div>
        <div><h3>Ideas</h3><div class="painter__ideas" id="ideas"></div></div>
      </div>
    </div>
  </section>

  <section class="section section--alt">
    <div class="container">
      <div class="grid grid--3">
        <div class="feature feature--center"><div><h4>Primary</h4><p>Side panels, toolhead housing, extruder body, Z drive and the back of the touchscreen. Files marked "Primary".</p></div></div>
        <div class="feature feature--center"><div><h4>Accent</h4><p>Front bumper, grills, corners, mid panels, toolboard cover and touchscreen front. Files marked "Accent" or [a].</p></div></div>
        <div class="feature feature--center"><div><h4>Ready to Print?</h4><p>Print most parts in ABS or ASA, then follow the docs.</p><p><a class="btn btn--sm" href="https://github.com/Positron3D/Positron/tree/main/Printed%20Parts%20%26%20CAD%20Models/Current%20Release%20Printed%20Parts" target="_blank" rel="noopener">Get the Files</a></p></div></div>
      </div>
    </div>
  </section>'''
painter_scripts = '''  <script src="https://cdn.jsdelivr.net/npm/three@0.128.0/build/three.min.js"></script>
  <script src="assets/js/painter.js"></script>
'''
write("painter.html", page("painter", "Paint Your Positron | Positron 3D",
      "Try filament colors on a 3D Positron v3.2, part by part, before you print.", painter_body, extra_scripts=painter_scripts))

proton_body = page_hero("Proton", "Me Me Big Boi.", "printer-proton.jpg") + '''

  <section class="section">
    <div class="container">
      <div class="split">
        <div class="split__text">
          <p class="eyebrow">The Proton</p>
          <h2>It's a larger Positron</h2>
          <p>TL;DR — the Proton (aka Anti-Proton) is the Positron's big brother. We built it to see how big we could go with the design, and the answer was: pretty big.</p>
          <p>It's a tech demo, so it won't be going into production. There are no kits, and none are planned.</p>
          <ul class="specs">
            <li><b>Build Volume</b> 300 × 260 × 260 mm</li>
            <li><b>Status</b> Tech demo, not going into production</li>
          </ul>
          <p style="margin-top:20px">Want one you can actually build? That's the Positron.</p>
          <a class="btn" href="positron.html">See the Positron</a>
        </div>
        <div class="split__media"><img src="assets/img/proton-1.jpg" alt="Proton printer"></div>
      </div>
    </div>
  </section>

  <section class="section section--alt">
    <div class="container">
      <div class="grid grid--2">
        <img src="assets/img/proton-2.jpg" alt="Proton printer detail" style="border-radius:16px">
        <img src="assets/img/printer-proton.jpg" alt="Proton printer" style="border-radius:16px">
      </div>
    </div>
  </section>'''
write("proton.html", page("proton", "Proton | Positron 3D",
      "The Proton — the Positron's big brother. A 300×260×260mm tech demo, not going into production.", proton_body))

# ---------------------------------------------------------------- PRUSAWIRE
prusawire_body = page_hero("Prusawire", "Our 2025 April Fools joke that grew into a real printer.", "printer-prusawire.jpg") + '''

  <section class="section">
    <div class="container">
      <div class="grid grid--3">
        <article class="card"><div class="card__body"><h3>Parts List</h3><p>Everything you need to buy for the 2026.R1 build.</p><a class="btn btn--sm" href="https://prusawire.positron3d.com/bom.html" target="_blank" rel="noopener">Get Parts</a></div></article>
        <article class="card"><div class="card__body"><h3>Printables</h3><p>Print files for the 2026.R1 release. Post your make when you finish.</p><a class="btn btn--sm" href="https://www.printables.com/model/1788294-prusawire-2026r1" target="_blank" rel="noopener">Get the Files</a></div></article>
        <article class="card"><div class="card__body"><h3>Assembly Manual</h3><p>The full 2026.R1 build guide, as a PDF.</p><a class="btn btn--sm" href="https://github.com/Positron3D/Prusawire/blob/main/Manuals/Prusawire_2026.R1_Assembly_Manual.pdf" target="_blank" rel="noopener">Open the Manual</a></div></article>
        <article class="card"><div class="card__body"><h3>Documentation</h3><p>Belts, software, tuning, and the FAQ.</p><a class="btn btn--sm" href="https://prusawire.positron3d.com" target="_blank" rel="noopener">Open the Docs</a></div></article>
        <article class="card"><div class="card__body"><h3>Configurator</h3><p>Pick your options, see the printer, and download your STLs.</p><a class="btn btn--sm" href="https://configurator.positron3d.com" target="_blank" rel="noopener">Plan Your Build</a></div></article>
        <article class="card"><div class="card__body"><h3>GitHub</h3><p>All the source files, plus the changelog.</p><a class="btn btn--sm" href="https://github.com/Positron3D/Prusawire" target="_blank" rel="noopener">See the Files</a></div></article>
      </div>
    </div>
  </section>

  <section class="section section--alt">
    <div class="container">
      <div class="grid grid--2">
        <img src="assets/img/prusawire-1.jpg" alt="Prusawire update" style="border-radius:16px">
        <img src="assets/img/prusawire-2.jpg" alt="Prusawire rendering" style="border-radius:16px">
      </div>
      <p class="center" style="margin-top:30px;color:var(--muted)">Early development, through Beta 1, was led by Ella Fox.</p>
    </div>
  </section>'''
write("prusawire.html", page("prusawire", "Prusawire | Positron 3D",
      "The Prusawire — turn a Prusa MK3 or MK4 into a Voron-style printer. Parts list, print files, docs, and assembly manual.", prusawire_body))

# ---------------------------------------------------------------- GLUON
def _rows(rows):
    return "\n            ".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)

gluon_flow = [
    ("Bambu Lab Translucent Pink PETG<small>280°C</small>", "23 mm³/s", "31 mm³/s"),
    ("FormFutura ApolloX<small>280°C</small>", "22.1 mm³/s", "29.3 mm³/s"),
    ("Polymaker PolyFlex TPU 95A<small>250°C</small>", "16.8 mm³/s", "34.2 mm³/s"),
]
gluon_cost = [
    ("Laser-cut gear<small>Single-piece price</small>", "1", "$20"),
    ("Motor<small>LDO 36 mm pancake, LDO-36STH20-1004AHG</small>", "1", "$20"),
    ("Bearings<small>Pack of 10</small>", "5", "$15"),
    ("Ruthex threaded inserts<small>M3 and M3S, 100 of each</small>", "4 + 3", "$20"),
    ("M3x12 socket head screws<small>Pack of 50</small>", "4", "$5"),
    ("M3x6 countersunk screws<small>Pack of 30</small>", "3", "$5"),
    ("3x16 mm dowel pins<small>Pack of 100</small>", "2", "$7"),
    ("Aluminum M3 washers, 6 mm OD<small>0.5 mm and 1 mm thick, 10 of each</small>", "2 + 3", "$10"),
    ("Spring<small>10 mm long, 6 mm OD, 1.2 mm wire, pack of 10</small>", "1", "$4"),
]
gluon_body = page_hero("Gluon Extruder", "Small extruder. Big pull.", "feature-bg.jpg") + f'''

  <section class="section">
    <div class="container">
      <div class="split">
        <div class="split__text">
          <p class="eyebrow">The Gluon</p>
          <h2>The gears hide behind the motor</h2>
          <p>The Gluon is an ultra-compact direct drive extruder. A large ring gear sits right behind the motor, and its outer teeth grip the filament directly, so the whole thing stays small.</p>
          <p><strong>Designed and tested by Georgijs</strong>, building on Nomad's original Gluon concept.</p>
          <ul class="specs">
            <li><b>Status</b> Open beta, files still changing</li>
            <li><b>Gear ratio</b> 6:1</li>
            <li><b>Pulling force</b> About 32.6 N (3.33 kgf), theoretical</li>
            <li><b>Width</b> 60 mm</li>
            <li><b>Depth</b> 31.4 mm, back to motor</li>
            <li><b>Height</b> 46 mm, or 54 mm with the mounting bracket</li>
          </ul>
        </div>
        <div class="split__media"><img src="assets/img/gluon-side.jpg" alt="Orange Gluon extruder with a black LDO pancake motor, showing the ring gear below the motor"></div>
      </div>
    </div>
  </section>

  <section class="section section--alt">
    <div class="container container--narrow">
      <h2 class="center">How Fast Does It Push?</h2>
      <p class="lead center">Tested by Georgijs with a Rapido UHF and a 0.4 mm CHT nozzle.</p>
      <div class="table-wrap">
        <table class="table">
          <thead><tr><th>Filament</th><th>Sustained</th><th>Peak*</th></tr></thead>
          <tbody>
            {_rows(gluon_flow)}
          </tbody>
        </table>
      </div>
      <p class="center" style="margin-top:16px;color:var(--muted)">* Over a 30 mm extrusion. Sustained is the flow it can hold indefinitely.</p>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <h2 class="center" style="margin-bottom:46px">Up Close</h2>
      <div class="grid grid--3">
        <img src="assets/img/gluon-front.jpg" alt="Gluon extruder from the front, with its spring-loaded idler on the left" style="border-radius:16px" loading="lazy">
        <img src="assets/img/gluon-toolhead-1.jpg" alt="Gluon on an orange toolhead with a short hotend" style="border-radius:16px" loading="lazy">
        <img src="assets/img/gluon-toolhead-2.jpg" alt="Gluon on an orange toolhead with a long high-flow hotend" style="border-radius:16px" loading="lazy">
      </div>
    </div>
  </section>

  <section class="section section--alt">
    <div class="container container--narrow">
      <h2 class="center">What It Costs to Build</h2>
      <p class="lead center">About $106 if you buy every pack. You'll have plenty of hardware left over.</p>
      <div class="table-wrap">
        <table class="table">
          <thead><tr><th>Part</th><th>You need</th><th>Price</th></tr></thead>
          <tbody>
            {_rows(gluon_cost)}
          </tbody>
          <tfoot><tr><td>Total</td><td></td><td>$106</td></tr></tfoot>
        </table>
      </div>
      <p class="center" style="margin-top:16px;color:var(--muted)">Approximate, with prices rounded up.</p>
    </div>
  </section>

  <section class="section">
    <div class="container center">
      <h2>Build Your Own</h2>
      <p class="lead">Find the files on Printables, as the Gluon Toolhead - Slimstruder.</p>
      <p class="lead"><strong>It's still a beta.</strong> The files aren't complete and there's no build guide yet. You'll need to get the ring gear made yourself, and don't print the parts in PLA.</p>
      <div class="btn-row btn-row--center"><a class="btn" href="https://www.printables.com/model/1896716-gluon-toolhead-slimstruder" target="_blank" rel="noopener">Get the Files</a><a class="btn btn--ghost" href="https://github.com/Positron3D/Gluon-Extruder" target="_blank" rel="noopener">See the Original Concept</a></div>
    </div>
  </section>'''
write("gluon.html", page("gluon", "Gluon Extruder | Positron 3D",
      "The Gluon — an ultra-compact 6:1 extruder, designed by Georgijs. Specs, flow tests, and build cost.", gluon_body))

# ---------------------------------------------------------------- DOCUMENTATION
docs_body = page_hero("Documentation", "Pick your printer. Guides, manuals, and source files for each one.", "feature-bg.jpg") + '''

  <section class="section">
    <div class="container">
      <h2 class="center">Positron</h2>
      <p class="lead center" style="margin-bottom:46px">Got the kit? Time to build.</p>
      <div class="grid grid--2 grid--projects">
        <article class="card"><div class="card__body"><h3>Positron Wiki</h3><p>Setup, maintenance, troubleshooting, and how it all works.</p><a class="btn btn--sm" href="https://wiki.positron3d.com/Printers/Positron/" target="_blank" rel="noopener">Open the Wiki</a></div></article>
        <article class="card"><div class="card__body"><h3>Positron GitHub</h3><p>Source files, printable parts, and mods.</p><a class="btn btn--sm" href="https://github.com/Positron3D/Positron" target="_blank" rel="noopener">See the Files</a></div></article>
        <article class="card card--wide"><div class="card__body"><h3>LDO Assembly Guide</h3><p>The step-by-step guide for building your v3.2 kit.</p><a class="btn btn--sm" href="https://ldomotion.com/p/assembly/Positron-V32" target="_blank" rel="noopener">Open the Guide</a></div></article>
      </div>
    </div>
  </section>

  <section class="section section--alt">
    <div class="container">
      <h2 class="center">Prusawire</h2>
      <p class="lead center" style="margin-bottom:46px">Converting a Prusa MK3 or MK4? You want these.</p>
      <div class="grid grid--3">
        <article class="card"><div class="card__body"><h3>Prusawire Docs</h3><p>Parts list, belts, software, and tuning.</p><a class="btn btn--sm" href="https://prusawire.positron3d.com" target="_blank" rel="noopener">Open the Docs</a></div></article>
        <article class="card"><div class="card__body"><h3>Assembly Manual</h3><p>The full 2026.R1 build guide, as a PDF.</p><a class="btn btn--sm" href="https://github.com/Positron3D/Prusawire/blob/main/Manuals/Prusawire_2026.R1_Assembly_Manual.pdf" target="_blank" rel="noopener">Open the Manual</a></div></article>
        <article class="card"><div class="card__body"><h3>Prusawire GitHub</h3><p>Source files, printable parts, and mods.</p><a class="btn btn--sm" href="https://github.com/Positron3D/Prusawire" target="_blank" rel="noopener">See the Files</a></div></article>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container center">
      <h2>Find us on Printables</h2>
      <p class="lead">Download our models, and post your makes.</p>
      <p style="margin-top:24px"><a class="btn" href="https://www.printables.com/@Positron3D_4402425" target="_blank" rel="noopener">Our Printables Page</a></p>
    </div>
  </section>'''
write("documentation.html", page("documentation", "Documentation | Positron 3D",
      "Documentation for the Positron and Prusawire — guides, assembly manuals, and source files.", docs_body))

# ---------------------------------------------------------------- CREDITS
team = [
    ("The Nomad", "Founder, Creative Lead"),
    ("Joescalon", "Pi Manager & Wiki Guru + Printer Go Brrrinator"),
    ("Smiksky", "Software Steward & GitHub Grappler"),
    ("Physx", "Cybersecurity & Community Relations"),
    ("ZakAss", "Master of Metal & RedNeck Engineering Consultant"),
    ("Galactic Dust Bunny", 'CAD Guru & Lead of "Stopping Nomad from Doing it Wrong"'),
    ("Mitch 3D", "Designer of Backpacks & Crazy Delta Machines"),
    ("Koosh", "The Accountant & Proton Designer"),
    ("Birb", "Designer"),
    ("Safe", "Prusawire Shill & Maintainer"),
    ("ErikBuild", "Software Dev & Documentation God"),
    ("TheNexusAvenger", "Klipper Profiles Maintainer & Software Engineer"),
]
team_cards = "\n        ".join(
    f'<div class="team-card"><div class="name">{n}</div><div class="role">{r}</div></div>' for n, r in team)

ldo = [
    ("Jason", "His passion for the project and support for open source have helped us thrive."),
    ("Dave", "He told us straight up when designs were dumb, then helped us redesign most of the Positron into what it is today."),
    ("Cameron", "He guided us while our team was small, with sound advice on how to approach the project."),
    ("Rebecca", "She and her team are behind the LDO Guide we all follow. Their work makes the build approachable at any skill level."),
]
thanks = [
    ("Our Retailers", "You spotted this quirky machine and took a leap of faith. Supporting the community together has been a joy, and we're proud to call many of you friends."),
    ("Our Reviewers", "Your honest feedback led to countless tweaks to parts and software. We never ask for anything in return when we send out a printer, so it stays that way."),
    ("Our Beta Testers", "You've been with us through many iterations, starting with the original v3 Alpha. Your feedback is the foundation the current design is built on."),
    ("The Voron Team", "Steve, Nero, and others gave us critical feedback and set the example for open-source printers. We heavily copied their homework, but re-wrote the answers in our own words."),
]
def _people(items):
    return "\n        ".join(
        f'<article class="card"><div class="card__body"><h3>{n}</h3><p>{d}</p></div></article>' for n, d in items)

credits_body = page_hero("Credits", "None of this would have been possible without the people behind the Positron Project.", "banner.jpg") + f'''

  <section class="section">
    <div class="container">
      <h2 class="center">The Original Duo</h2>
      <p class="lead center">Kralyn and Danning designed the first Positron and started this journey. Work has since pulled them away, but they trusted Nomad to carry the torch. They still keep in touch, and they're incredibly proud of how far it has come.</p>
    </div>
  </section>

  <section class="section section--alt">
    <div class="container">
      <h2 class="center">The Positron Team</h2>
      <p class="lead center" style="margin-bottom:46px">The crew that keeps this crazy dream alive.</p>
      <div class="team-grid">
        {team_cards}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <h2 class="center">Our Sponsors</h2>
      <p class="lead center" style="margin-bottom:46px">The makers and manufacturers who help bring Positron to life.</p>
{PARTNER_GRID}    </div>
  </section>

  <section class="section section--alt">
    <div class="container">
      <h2 class="center">The LDO Team</h2>
      <p class="lead center" style="margin-bottom:46px">There are many more faces at LDO than these four. Without them, Positron might never have happened.</p>
      <div class="grid grid--4">
        {_people(ldo)}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <h2 class="center" style="margin-bottom:46px">And Thank You To</h2>
      <div class="grid grid--4">
        {_people(thanks)}
      </div>
    </div>
  </section>'''
write("credits.html", page("credits", "Credits | Positron 3D",
      "Thank you to the Positron team, the LDO team, our retailers, reviewers, beta testers, the Voron team, and the original duo.", credits_body))

# ---------------------------------------------------------------- CONTACT
contact_body = page_hero("About &amp; Contact", "Get in touch with the team behind the Positron Project.", "card-discord.jpg") + '''

  <section class="section">
    <div class="container">
      <div class="grid grid--2">
        <div><p class="eyebrow">About Us</p><h2>Who we are</h2><p>Started by the original designers of the Positron 3D printer, Positron 3D is the management company tasked with helping manufacturers produce high-quality parts and kits, and with ensuring the open-source nature of the Positron Project.</p></div>
        <div><p class="eyebrow">Our Goal</p><h2>What we do</h2><p>Our goal is to maintain the Positron project, ensure it remains open source, and build relationships with manufacturers to bring high-quality kits to everyone who wishes to get one.</p></div>
      </div>
    </div>
  </section>

  <section class="section section--alt">
    <div class="container">
      <div class="prose center" style="margin:0 auto">
        <p class="eyebrow">Join the community</p>
        <h2>Talk to us on Discord</h2>
        <p class="lead">The fastest way to reach the team — and the best place for build help, mods, and community support — is our Discord.</p>
        <a class="btn" href="https://discord.gg/positron" target="_blank" rel="noopener"><svg viewBox="0 -28.5 256 256" width="20" height="20" preserveAspectRatio="xMidYMid"><path fill="currentColor" fill-rule="nonzero" d="M216.856339,16.5966031 C200.285002,8.84328665 182.566144,3.2084988 164.041564,0 C161.766523,4.11318106 159.108624,9.64549908 157.276099,14.0464379 C137.583995,11.0849896 118.072967,11.0849896 98.7430163,14.0464379 C96.9108417,9.64549908 94.1925838,4.11318106 91.8971895,0 C73.3526068,3.2084988 55.6133949,8.86399117 39.0420583,16.6376612 C5.61752293,67.146514 -3.4433191,116.400813 1.08711069,164.955721 C23.2560196,181.510915 44.7403634,191.567697 65.8621325,198.148576 C71.0772151,190.971126 75.7283628,183.341335 79.7352139,175.300261 C72.104019,172.400575 64.7949724,168.822202 57.8887866,164.667963 C59.7209612,163.310589 61.5131304,161.891452 63.2445898,160.431257 C105.36741,180.133187 151.134928,180.133187 192.754523,160.431257 C194.506336,161.891452 196.298154,163.310589 198.110326,164.667963 C191.183787,168.842556 183.854737,172.420929 176.223542,175.320965 C180.230393,183.341335 184.861538,190.991831 190.096624,198.16893 C211.238746,191.588051 232.743023,181.531619 254.911949,164.955721 C260.227747,108.668201 245.831087,59.8662432 216.856339,16.5966031 Z M85.4738752,135.09489 C72.8290281,135.09489 62.4592217,123.290155 62.4592217,108.914901 C62.4592217,94.5396472 72.607595,82.7145587 85.4738752,82.7145587 C98.3405064,82.7145587 108.709962,94.5189427 108.488529,108.914901 C108.508531,123.290155 98.3405064,135.09489 85.4738752,135.09489 Z M170.525237,135.09489 C157.88039,135.09489 147.510584,123.290155 147.510584,108.914901 C147.510584,94.5396472 157.658606,82.7145587 170.525237,82.7145587 C183.391518,82.7145587 193.761324,94.5189427 193.539891,108.914901 C193.539891,123.290155 183.391518,135.09489 170.525237,135.09489 Z"/></svg> Join our Discord</a>
      </div>
    </div>
  </section>'''
write("contact.html", page("contact", "About & Contact | Positron 3D",
      "About Positron 3D and how to reach us. For business inquiries only — not for printer or sponsorship requests.", contact_body))

# ---------------------------------------------------------------- GALLERY
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gallery.toml"), "rb") as f:
    gallery_data = tomllib.load(f)

gallery_items = gallery_data.get("photos", [])

categories = []
seen = set()
for item in gallery_items:
    cat = item.get("category", "")
    if cat and cat not in seen:
        seen.add(cat)
        categories.append(cat)

def _gallery_item_html(item):
    img = "assets/img/" + item["file"]
    cap = item["caption"]
    cat = item.get("category", "")
    cat_attr = f' data-category="{cat}"' if cat else ""
    return f'''<div class="gallery-item"{cat_attr}>
          <a href="{img}" class="glightbox" data-gallery="gallery" data-glightbox="title: {cap}">
            <img src="{img}" alt="{cap}" loading="lazy">
          </a>
          <div class="gallery-item__caption">{cap}</div>
        </div>'''

gallery_grid_html = "\n        ".join(_gallery_item_html(p) for p in gallery_items)

filter_html = ""
if categories:
    btns = ['<button data-filter="all" class="active">All</button>']
    btns += [f'<button data-filter="{c}">{c.title()}</button>' for c in categories]
    filter_html = '''      <div class="gallery-filters">
        %s
      </div>''' % "\n        ".join(btns)

gallery_body = page_hero("Gallery", "Community builds, printer beauty shots, and project highlights.", "banner.jpg") + f'''

  <section class="section">
    <div class="container">
{filter_html}
      <div class="gallery-grid">
        {gallery_grid_html}
      </div>
    </div>
  </section>'''

gallery_head = '  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/glightbox@3.3.1/dist/css/glightbox.min.css">\n'
gallery_scripts = '''  <script src="https://cdn.jsdelivr.net/npm/glightbox@3.3.1/dist/js/glightbox.min.js"></script>
  <script>
  (function() {
    var lightbox = GLightbox({ selector: ".glightbox" });
    document.querySelectorAll(".gallery-filters button").forEach(function(btn) {
      btn.addEventListener("click", function() {
        var cat = btn.getAttribute("data-filter");
        document.querySelectorAll(".gallery-filters button").forEach(function(b) {
          b.classList.remove("active");
        });
        btn.classList.add("active");
        document.querySelectorAll(".gallery-item").forEach(function(item) {
          item.hidden = !(cat === "all" || item.getAttribute("data-category") === cat);
        });
        lightbox.destroy();
        lightbox = GLightbox({ selector: ".gallery-item:not([hidden]) .glightbox" });
      });
    });
  })();
  </script>
'''

write("gallery.html", page("gallery", "Gallery | Positron 3D",
      "Community builds, printer beauty shots, and project highlights from the Positron 3D community.",
      gallery_body, gallery_head, gallery_scripts))

# ---------------------------------------------------------------- BLOG
# Posts are Blog/*.md (front matter + markdown), rendered by assets/py/blogmd.py.
# Output: blog.html (index) + blog-<slug>.html per post. `--drafts` also builds draft: true posts.
import glob, html as _html
sys.path.insert(0, os.path.join(ROOT, "assets", "py"))
try:
    import blogmd
except ImportError:
    sys.exit("The blog needs Python-Markdown: pip install -r _build/requirements.txt")

def _esc(s): return _html.escape(s, quote=True)

# Posts saved from the blog editor with images arrive as one .zip (post + images): unpack each
# into its own folder, Blog/<date-slug>/, first.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blogzip

# --lenient (the Cloudflare deploy build): a broken post or zip is skipped with a warning instead of
# stopping the whole deploy. Posts can reach main by direct upload, so one bad file mustn't block the
# site. PR checks and local builds stay strict, so problems are caught before merge when possible.
LENIENT = "--lenient" in sys.argv
def problem(msg):
    if not LENIENT:
        sys.exit(msg)
    io.write("WARNING, skipped: %s\n" % msg)
for zpath in sorted(glob.glob(os.path.join(ROOT, "Blog", "*.zip"))):
    try:
        folder, names = blogzip.unpack(zpath, os.path.join(ROOT, "Blog"))
        io.write("unpacked %s into Blog/%s/: %s\n" % (os.path.basename(zpath), folder, ", ".join(names)))
    except (blogzip.ZipError, OSError, ValueError) as e:
        problem("Blog/%s: %s" % (os.path.basename(zpath), e))

# A post is either Blog/<date-slug>.md (text only) or a folder Blog/<date-slug>/ holding one .md and
# its images. Names starting with "_" (and the README) are never published.
sources = []
for path in sorted(glob.glob(os.path.join(ROOT, "Blog", "*"))):
    name = os.path.basename(path)
    if name.startswith(("_", ".")) or name.upper() == "README.MD":
        continue
    if os.path.isdir(path):
        mds = glob.glob(os.path.join(path, "*.md"))
        if len(mds) != 1:
            problem("Blog/%s/: a post folder needs exactly one .md file, found %d" % (name, len(mds)))
            continue
        sources.append((name, mds[0], "Blog/%s/" % name))
    elif name.endswith(".md"):
        sources.append((name[:-3], path, "Blog/"))

posts = []
for stem, path, prefix in sources:
    label = os.path.relpath(path, ROOT)
    with open(path, encoding="utf-8") as f:
        try:
            meta, body_html = blogmd.render(f.read(), src_prefix=prefix)
        except blogmd.PostError as e:
            problem("%s: %s" % (label, e))
            continue
    if meta["draft"] and "--drafts" not in sys.argv:
        io.write("draft, not published: %s (remove 'draft: true' to publish)\n" % label)
        continue
    # Browsers save a second download as "name (1).md"; that suffix isn't part of the post's name.
    slug = re.sub(r"^\d{4}-\d{2}-\d{2}-|\s*\(\d+\)$", "", stem).lower()
    if not re.fullmatch(r"[a-z0-9-]+", slug):
        problem("%s: post names may only use a-z, 0-9 and dashes" % label)
        continue
    if any(p["slug"] == slug for p in posts):
        problem("%s: another post already uses the slug %r" % (label, slug))
        continue
    posts.append(dict(meta, slug=slug, body=body_html))
posts.sort(key=lambda p: p["date_obj"], reverse=True)

def _byline(p):
    tags = "".join(f'<span class="tag">{_esc(t)}</span>' for t in p["tags"])
    draft = '<span class="tag tag--draft">Draft</span>' if p["draft"] else ""
    return (f'<p class="post-meta"><time datetime="{p["date"]}">{p["date_obj"]:%B} {p["date_obj"].day}, {p["date_obj"].year}</time>'
            f' · {_esc(p["author"])} · {p["minutes"]} min read</p><p class="post-tags">{draft}{tags}</p>')

SITE = "https://positron3d.com/"
FEED_LINK = '  <link rel="alternate" type="application/rss+xml" title="Positron 3D Blog" href="feed.xml">\n'

for p in posts:
    cover = f'<img class="post-cover" src="{_esc(p["cover"])}" alt="">' if p.get("cover") else ""
    og = f'  <meta property="og:image" content="https://positron3d.com/{_esc(p["cover"])}">\n' if p.get("cover") else ""
    og += FEED_LINK
    body = f'''  <article class="section post">
    <div class="container prose">
      <p class="eyebrow"><a href="blog.html">← Blog</a></p>
      <h1>{_esc(p["title"])}</h1>
      {_byline(p)}
      {cover}
      <div class="post-body">
{p["body"]}
      </div>
    </div>
  </article>'''
    write("blog-%s.html" % p["slug"], page("blog", "%s | Positron 3D" % _esc(p["title"]),
          _esc(p.get("summary", p["title"])), body, og))

cards = "\n".join(f'''        <article class="card">
          {f'<a class="card__media" href="blog-{p["slug"]}.html"><img src="{_esc(p["cover"])}" alt="" loading="lazy"></a>' if p.get("cover") else ""}
          <div class="card__body">
            <h3><a href="blog-{p["slug"]}.html">{_esc(p["title"])}</a></h3>
            {_byline(p)}
            <p>{_esc(p.get("summary", ""))}</p>
            <a class="btn btn--sm" href="blog-{p["slug"]}.html">Read post</a>
          </div>
        </article>''' for p in posts) or '        <p class="lead center">No posts yet. Check back soon.</p>'
blog_body = page_hero("Blog", "News, build logs and deep dives from the Positron Team.", "banner.jpg") + f'''

  <section class="section">
    <div class="container">
      <div class="post-list">
{cards}
      </div>
      <p class="center blog-links"><a href="feed.xml">RSS feed</a></p>
    </div>
  </section>'''
write("blog.html", page("blog", "Blog | Positron 3D", "News, build logs and deep dives from the Positron Team.", blog_body, FEED_LINK))

# RSS 2.0 feed of published posts (never drafts), with full content and absolute links for feed readers.
from email.utils import format_datetime
import datetime as _dt
from urllib.parse import urljoin
def _abs_url(u, base=SITE):
    """Resolve a URL as the browser does on the post page (feed readers need absolute, normalised links)."""
    return urljoin(base, u)
def _absolute(html_text, base):
    return re.sub(r'\b(src|href)="([^"]+)"', lambda m: '%s="%s"' % (m.group(1), _html.escape(_abs_url(_html.unescape(m.group(2)), base))), html_text)
def _cdata(text):
    return "<![CDATA[" + text.replace("]]>", "]]]]><![CDATA[>") + "]]>"
def _rfc822(d):
    return format_datetime(_dt.datetime(d.year, d.month, d.day, 12, tzinfo=_dt.timezone.utc))
feed_items = []
for p in [p for p in posts if not p["draft"]][:30]:
    url = SITE + "blog-%s.html" % p["slug"]
    cover = f'<img src="{_esc(p["cover"])}" alt="">' if p.get("cover") else ""
    tags = "".join(f"\n      <category>{_esc(t)}</category>" for t in p["tags"])
    enclosure = ""
    if p.get("cover"):
        cpath = os.path.normpath(os.path.join(ROOT, p["cover"]))
        ctype = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp", ".gif": "image/gif", ".avif": "image/avif"}.get(os.path.splitext(cpath)[1].lower())
        if ctype and os.path.isfile(cpath):
            enclosure = f'\n      <enclosure url="{_esc(_abs_url(p["cover"]))}" length="{os.path.getsize(cpath)}" type="{ctype}"/>'
    feed_items.append(f'''    <item>
      <title>{_esc(p["title"])}</title>
      <link>{url}</link>
      <guid isPermaLink="true">{url}</guid>
      <pubDate>{_rfc822(p["date_obj"])}</pubDate>
      <dc:creator>{_esc(p["author"])}</dc:creator>
      <description>{_esc(p.get("summary", p["title"]))}</description>{tags}{enclosure}
      <content:encoded>{_cdata(_absolute(cover + p["body"], url))}</content:encoded>
    </item>''')
latest = max([p["date_obj"] for p in posts if not p["draft"]], default=_dt.date(2026, 1, 1))
feed = f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:dc="http://purl.org/dc/elements/1.1/">
  <channel>
    <title>Positron 3D Blog</title>
    <link>{SITE}blog.html</link>
    <description>News, build logs and deep dives from the Positron Team.</description>
    <language>en</language>
    <lastBuildDate>{_rfc822(latest)}</lastBuildDate>
    <atom:link href="{SITE}feed.xml" rel="self" type="application/rss+xml"/>
    <image>
      <url>{SITE}assets/img/logo-icon.png</url>
      <title>Positron 3D Blog</title>
      <link>{SITE}blog.html</link>
    </image>
{chr(10).join(feed_items)}
  </channel>
</rss>
'''
write("feed.xml", feed)


# Editor toolbar icons: Lucide 1.48.0 (ISC licence, lucide.dev), vendored so the page needs no icon font.
EDITOR_ICONS = {
    'undo': '<path d="M9 14 4 9l5-5" /> <path d="M4 9h10.5a5.5 5.5 0 0 1 5.5 5.5a5.5 5.5 0 0 1-5.5 5.5H11" />',
    'redo': '<path d="m15 14 5-5-5-5" /> <path d="M20 9H9.5A5.5 5.5 0 0 0 4 14.5A5.5 5.5 0 0 0 9.5 20H13" />',
    'p': '<path d="M13 4v16" /> <path d="M17 4v16" /> <path d="M19 4H9.5a4.5 4.5 0 0 0 0 9H13" />',
    'h2': '<path d="M4 12h8" /> <path d="M4 18V6" /> <path d="M12 18V6" /> <path d="M21 18h-4c0-4 4-3 4-6 0-1.5-2-2.5-4-1" />',
    'h3': '<path d="M4 12h8" /> <path d="M4 18V6" /> <path d="M12 18V6" /> <path d="M17.5 10.5c1.7-1 3.5 0 3.5 1.5a2 2 0 0 1-2 2" /> <path d="M17 17.5c2 1.5 4 .3 4-1.5a2 2 0 0 0-2-2" />',
    'bold': '<path d="M6 12h9a4 4 0 0 1 0 8H7a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1h7a4 4 0 0 1 0 8" />',
    'italic': '<line x1="19" x2="10" y1="4" y2="4" /> <line x1="14" x2="5" y1="20" y2="20" /> <line x1="15" x2="9" y1="4" y2="20" />',
    'strike': '<path d="M16 4H9a3 3 0 0 0-2.83 4" /> <path d="M14 12a4 4 0 0 1 0 8H6" /> <line x1="4" x2="20" y1="12" y2="12" />',
    'mark': '<path d="m9 11-6 6v3h9l3-3" /> <path d="m22 12-4.6 4.6a2 2 0 0 1-2.8 0l-5.2-5.2a2 2 0 0 1 0-2.8L14 4" />',
    'code': '<path d="m16 18 6-6-6-6" /> <path d="m8 6-6 6 6 6" />',
    'link': '<path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71" /> <path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71" />',
    'ul': '<path d="M3 5h.01" /> <path d="M3 12h.01" /> <path d="M3 19h.01" /> <path d="M8 5h13" /> <path d="M8 12h13" /> <path d="M8 19h13" />',
    'ol': '<path d="M11 5h10" /> <path d="M11 12h10" /> <path d="M11 19h10" /> <path d="M4 4h1v5" /> <path d="M4 9h2" /> <path d="M6.5 20H3.4c0-1 2.6-1.925 2.6-3.5a1.5 1.5 0 0 0-2.6-1.02" />',
    'task': '<path d="M13 5h8" /> <path d="M13 12h8" /> <path d="M13 19h8" /> <path d="m3 17 2 2 4-4" /> <path d="m3 7 2 2 4-4" />',
    'quote': '<path d="M17 5H3" /> <path d="M21 12H8" /> <path d="M21 19H8" /> <path d="M3 12v7" />',
    'note': '<circle cx="12" cy="12" r="10" /> <path d="M12 16v-4" /> <path d="M12 8h.01" />',
    'tip': '<path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5" /> <path d="M9 18h6" /> <path d="M10 22h4" />',
    'warning': '<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3" /> <path d="M12 9v4" /> <path d="M12 17h.01" />',
    'details': '<path d="m7 15 5 5 5-5" /> <path d="m7 9 5-5 5 5" />',
    'tabs': '<rect width="18" height="18" x="3" y="3" rx="2" /> <path d="M3 9h18" /> <path d="M9 21V9" />',
    'table': '<path d="M12 3v18" /> <rect width="18" height="18" x="3" y="3" rx="2" /> <path d="M3 9h18" /> <path d="M3 15h18" />',
    'fence': '<path d="m10 9-3 3 3 3" /> <path d="m14 15 3-3-3-3" /> <rect x="3" y="3" width="18" height="18" rx="2" />',
    'image': '<path d="M16 5h6" /> <path d="M19 2v6" /> <path d="M21 11.5V19a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h7.5" /> <path d="m21 15-3.086-3.086a2 2 0 0 0-2.828 0L6 21" /> <circle cx="9" cy="9" r="2" />',
    'video': '<rect x="3" y="3" width="18" height="18" rx="2" /> <path d="M9 9.003a1 1 0 0 1 1.517-.859l4.997 2.997a1 1 0 0 1 0 1.718l-4.997 2.997A1 1 0 0 1 9 14.996z" />',
    'toc': '<path d="M8 5h13" /> <path d="M13 12h8" /> <path d="M13 19h8" /> <path d="M3 10a2 2 0 0 0 2 2h3" /> <path d="M3 5v12a2 2 0 0 0 2 2h3" />',
    'hr': '<path d="M5 12h14" />',
    'up': '<path d="m5 12 7-7 7 7" /> <path d="M12 19V5" />',
    'down': '<path d="M12 5v14" /> <path d="m19 12-7 7-7-7" />',
    'trash': '<path d="M3 6h18" /> <path d="M19 6v14c0 1-1 2-2 2H7c-1 0-2-1-2-2V6" /> <path d="M8 6V4c0-1 1-2 2-2h4c1 0 2 1 2 2v2" />',
}
def _icon(cmd):
    return '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + EDITOR_ICONS[cmd] + '</svg>'

editor_body = '''  <section class="section section--tight editor">
    <div class="container">
      <p class="eyebrow">Positron Team</p>
      <h1>Blog editor</h1>
      <p class="lead">Write the post as it will look on the site. <b>Save</b> gives you a <code>.md</code>, or a <code>.zip</code> with the post and all its images when it has any. Upload that file to the <code>Blog/</code> folder on GitHub; the site unpacks a zip into the post\'s own folder. <a href="https://github.com/Positron3D/PosiWebsite/blob/main/Blog/README.md" target="_blank" rel="noopener">How publishing works</a> · <a href="https://github.com/Positron3D/PosiWebsite/blob/main/Blog/_TEMPLATE.md" target="_blank" rel="noopener">Formatting reference</a></p>
      <div class="editor__actions">
        <button type="button" class="btn btn--sm btn--ghost" id="ed-new">New</button>
        <label class="btn btn--sm btn--ghost">Open<input type="file" id="ed-open" accept=".md,.zip,text/markdown,application/zip" hidden></label>
        <button type="button" class="btn btn--sm" id="ed-save">Save .md</button>
        <a class="btn btn--sm btn--ghost" id="ed-upload" target="_blank" rel="noopener">Upload to GitHub</a>
        <span class="editor__file" id="ed-filename"></span>
        <span class="editor__status" id="ed-status" role="status"></span>
      </div>
      <div class="editor__fields">
        <label>Title<input id="ed-title" required></label>
        <label>Date<input id="ed-date" type="date" required></label>
        <label>Author<input id="ed-author" required></label>
        <label>Tags<input id="ed-tags" placeholder="positron, build log"></label>
        <label class="editor__wide">Summary<input id="ed-summary" placeholder="One sentence for the blog page and link previews"></label>
        <label>Cover image<input id="ed-cover" placeholder="cover.jpg"></label>
        <label class="editor__check" title="Drafts are uploaded but never shown on the site"><input type="checkbox" id="ed-draft"> Draft (won\'t be published)</label>
      </div>
      <div class="editor__bar">
        <div class="editor__modes" role="group" aria-label="Editing mode">
          <button type="button" data-mode="visual" aria-pressed="true">Visual</button><button type="button" data-mode="markdown" aria-pressed="false">Markdown</button>
        </div>
        <div class="editor__toolbar" role="toolbar" aria-label="Formatting">
            <span class="editor__group"><button type="button" data-cmd="undo" aria-pressed="false">''' + _icon("undo") + '''</button><button type="button" data-cmd="redo" aria-pressed="false">''' + _icon("redo") + '''</button></span>
            <span class="editor__group"><button type="button" data-cmd="p" aria-pressed="false">''' + _icon("p") + '''</button><button type="button" data-cmd="h2" aria-pressed="false">''' + _icon("h2") + '''</button><button type="button" data-cmd="h3" aria-pressed="false">''' + _icon("h3") + '''</button></span>
            <span class="editor__group"><button type="button" data-cmd="bold" aria-pressed="false">''' + _icon("bold") + '''</button><button type="button" data-cmd="italic" aria-pressed="false">''' + _icon("italic") + '''</button><button type="button" data-cmd="strike" aria-pressed="false">''' + _icon("strike") + '''</button><button type="button" data-cmd="mark" aria-pressed="false">''' + _icon("mark") + '''</button><button type="button" data-cmd="code" aria-pressed="false">''' + _icon("code") + '''</button><button type="button" data-cmd="link" aria-pressed="false">''' + _icon("link") + '''</button></span>
            <span class="editor__group"><button type="button" data-cmd="ul" aria-pressed="false">''' + _icon("ul") + '''</button><button type="button" data-cmd="ol" aria-pressed="false">''' + _icon("ol") + '''</button><button type="button" data-cmd="task" aria-pressed="false">''' + _icon("task") + '''</button><button type="button" data-cmd="quote" aria-pressed="false">''' + _icon("quote") + '''</button></span>
            <span class="editor__group"><button type="button" data-cmd="note" aria-pressed="false">''' + _icon("note") + '''</button><button type="button" data-cmd="tip" aria-pressed="false">''' + _icon("tip") + '''</button><button type="button" data-cmd="warning" aria-pressed="false">''' + _icon("warning") + '''</button><button type="button" data-cmd="details" aria-pressed="false">''' + _icon("details") + '''</button><button type="button" data-cmd="tabs" aria-pressed="false">''' + _icon("tabs") + '''</button></span>
            <span class="editor__group"><button type="button" data-cmd="table" aria-pressed="false">''' + _icon("table") + '''</button><button type="button" data-cmd="fence" aria-pressed="false">''' + _icon("fence") + '''</button><button type="button" data-cmd="image" aria-pressed="false">''' + _icon("image") + '''</button><button type="button" data-cmd="video" aria-pressed="false">''' + _icon("video") + '''</button><button type="button" data-cmd="toc" aria-pressed="false">''' + _icon("toc") + '''</button><button type="button" data-cmd="hr" aria-pressed="false">''' + _icon("hr") + '''</button></span>
        </div>
        <div class="editor__images">
          <input type="file" id="ed-images" accept="image/*" multiple hidden>
          <span class="editor__hint">New images:</span>
          <label>Placement <select id="ed-align"><option value="right">Right, text wraps</option><option value="left">Left, text wraps</option><option value="center">Centred</option><option value="full">Full width</option><option value="wide">Extra wide</option><option value="">Inline</option></select></label>
          <label>Size <select id="ed-width"><option value="240">Small</option><option value="320" selected>Medium</option><option value="480">Large</option><option value="">Original</option></select></label>
          <span class="editor__hint editor__tip">Type <kbd>/</kbd> for blocks · <kbd>##</kbd> <kbd>-</kbd> <kbd>&gt;</kbd> then space to format · drag or paste images in</span>
        </div>
      </div>
      <div class="editor__page" id="ed-visual-wrap">
        <div class="post prose">
          <div id="ed-head" class="editor__head"></div>
          <div class="post-body editor__visual" id="ed-visual" aria-label="Post (visual editor)" spellcheck="true"></div>
        </div>
        <div class="editor__menu" id="ed-menu" role="listbox" aria-label="Insert a block" hidden></div>
        <div class="editor__bubble" id="ed-bubble" role="toolbar" aria-label="Format selection" hidden><button type="button" data-cmd="bold" aria-pressed="false">''' + _icon("bold") + '''</button><button type="button" data-cmd="italic" aria-pressed="false">''' + _icon("italic") + '''</button><button type="button" data-cmd="strike" aria-pressed="false">''' + _icon("strike") + '''</button><button type="button" data-cmd="mark" aria-pressed="false">''' + _icon("mark") + '''</button><button type="button" data-cmd="code" aria-pressed="false">''' + _icon("code") + '''</button><button type="button" data-cmd="link" aria-pressed="false">''' + _icon("link") + '''</button><span class="editor__bubble-sep"></span><button type="button" data-cmd="h2" aria-pressed="false">''' + _icon("h2") + '''</button><button type="button" data-cmd="h3" aria-pressed="false">''' + _icon("h3") + '''</button><button type="button" data-cmd="quote" aria-pressed="false">''' + _icon("quote") + '''</button></div>
        <div class="editor__bubble editor__imgbar is-below" id="ed-imgbar" role="toolbar" aria-label="Selected image" hidden><button type="button" class="is-text" data-place="left" title="Left, text wraps around it">Left</button><button type="button" class="is-text" data-place="center" title="Centred, on its own line">Centre</button><button type="button" class="is-text" data-place="right" title="Right, text wraps around it">Right</button><button type="button" class="is-text" data-place="full" title="Full width of the text">Full</button><button type="button" class="is-text" data-place="wide" title="Wider than the text">Wide</button><span class="editor__bubble-sep"></span><button type="button" class="is-text" data-size="240" title="Small">S</button><button type="button" class="is-text" data-size="320" title="Medium">M</button><button type="button" class="is-text" data-size="480" title="Large">L</button><span class="editor__bubble-sep"></span><button type="button" data-move="-1" title="Move up a paragraph" aria-label="Move up a paragraph">''' + _icon("up") + '''</button><button type="button" data-move="1" title="Move down a paragraph" aria-label="Move down a paragraph">''' + _icon("down") + '''</button><span class="editor__bubble-sep"></span><input id="ed-alt" placeholder="Describe the image" aria-label="Image description"><button type="button" data-delete title="Delete image" aria-label="Delete image">''' + _icon("trash") + '''</button></div>
        <div class="editor__linkbox" id="ed-linkbox" hidden>
          <input id="ed-link-url" placeholder="Paste or type a link" aria-label="Link address">
          <button type="button" class="btn btn--sm" id="ed-link-apply">Apply</button>
          <a class="btn btn--sm btn--ghost" id="ed-link-open" target="_blank" rel="noopener" hidden>Open</a>
          <button type="button" class="btn btn--sm btn--ghost" id="ed-link-remove" hidden>Remove</button>
        </div>
      </div>
      <textarea id="ed-body" class="editor__source" spellcheck="true" aria-label="Post text (Markdown)" hidden></textarea>
      <p class="editor__note" id="ed-image-list"></p>
    </div>
  </section>'''
# The editor lives at an unlisted URL: linked from nowhere on the site, noindex, and no-referrer so
# following its links out doesn't leak the address. The repo is public, so this hides it from
# visitors and search engines, not from someone reading the source. Change the name to rotate it.
EDITOR_PAGE = "write-2dd844bf192f9cb1.html"
write(EDITOR_PAGE, page("blog", "Blog editor | Positron 3D", "Draft a Positron 3D blog post.", editor_body,
      '  <meta name="robots" content="noindex, nofollow">\n  <meta name="referrer" content="no-referrer">\n',
      '  <script src="https://cdn.jsdelivr.net/npm/turndown@7.2.4/dist/turndown.js"></script>\n'
      '  <script src="https://cdn.jsdelivr.net/npm/turndown-plugin-gfm@1.0.2/dist/turndown-plugin-gfm.js"></script>\n'
      '  <script src="assets/js/blog-editor.js"></script>\n'))

# Remove pages of posts that were deleted, renamed or turned back into drafts.
built = {"blog-%s.html" % p["slug"] for p in posts}
for old in glob.glob(os.path.join(ROOT, "blog-*.html")):
    if os.path.basename(old) not in built:
        os.remove(old)
        io.write("removed %s\n" % os.path.basename(old))

io.write("Done.\n")
