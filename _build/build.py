#!/usr/bin/env python3
"""Builds every HTML page of rvf.sa (English + Arabic) from one place.

Run from the repository root:   python3 _build/build.py
Folders starting with "_" are not published by GitHub Pages.
Edit text in the T (shared) and page dictionaries below, then rebuild.
"""
import os, json

SITE = "https://www.rvf.sa"
I = "/assets/images/"
V = "/assets/videos/"
FAV = f'<link rel="icon" href="{I}favicon.svg?v=2" type="image/svg+xml">\n<link rel="icon" href="{I}favicon-32.png?v=2" type="image/png" sizes="32x32">\n<link rel="apple-touch-icon" href="{I}favicon-180.png?v=2">'
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700&family=Alexandria:wght@400;500;600;700&display=swap" rel="stylesheet">'
OG_IMG = SITE + I + "hero-carpets.jpg"
VERIFY = '<meta name="google-site-verification" content="kWxwWIBPkTmp_INHniXXtmmCd2P0RB9ZkoxQPCTirZA">'
KEYWORDS = "riyadh velvet factory, carpet, prayer rug, upholstery, carpets, polypropylene, factory, middle east, saudi arabia, riyadh, rvf, مصنع الرياض المخملي, سجاد صلاة, سجاد خفيف"

# ---------- media ----------
FLOOR_P = I + "df22b5_dc841ec9247445a78a75d23c09153128f000-eefac856.jpg"
FLOOR_V = V + "df22b5_dc841ec9247445a78a75d23c09153128.mp4"
SPIN_P = I + "df22b5_d9a7fc6f92a448ae9f3e040a54af9975f000-4b13fd7e.jpg"
SPIN_V = V + "df22b5_d9a7fc6f92a448ae9f3e040a54af9975.mp4"
MACH_P, MACH_V = I + "poster-machines.jpg", V + "machines.mp4"
EMP_P, EMP_V = I + "poster-employees.jpg", V + "employees.mp4"
KEY_P, KEY_V = I + "poster-key.jpg", V + "key.mp4"
PRODUCT_IMG = {
    "prayer-rugs": I + "162484_94f44dfc968f40a18a8d305930540478mv2-1458a45f.jpg",
    "light-carpet": I + "162484_7d0dfb7a624e42e8a11115da55d88875mv2-92143631.jpg",
    "upholsteries": I + "162484_367ea6af2ef248eaba73cd6c9f8c714cmv2_d_3856_4928_s_4_2-0bffcd19.jpg",
    "polypropylene-threads": I + "162484_584aeb5eb97d4e78964a44d51fcf3e0dmv2-e704282f.jpg",
}
SLUGS = list(PRODUCT_IMG)

# ---------- icons ----------
UP = '<svg viewBox="0 0 24 24" aria-hidden="true" class="ar-flip"><path d="M7 17L17 7M8 7h9v9"/></svg>'
DOWN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M6 13l6 6 6-6"/></svg>'
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l10.5-6.5z" fill="currentColor" stroke="none"/></svg>'
LONG = '<svg class="arr" viewBox="0 0 76 24" aria-hidden="true"><path d="M0 12h74M63 1l11 11-11 11"/></svg>'
GLOBE = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.8 3 2.8 15 0 18M12 3c-2.8 3-2.8 15 0 18"/></svg>'
X_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18.9 2H22l-6.8 7.8L23 22h-6.2l-4.8-6.3L6.4 22H3.3l7.3-8.3L1 2h6.3l4.4 5.8L18.9 2Zm-1.1 18h1.7L6.3 3.9H4.5L17.8 20Z"/></svg>'
IG_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.2c3.2 0 3.6 0 4.8.1 3.3.1 4.8 1.7 4.9 4.9.1 1.3.1 1.6.1 4.8s0 3.6-.1 4.8c-.1 3.2-1.7 4.8-4.9 4.9-1.3.1-1.6.1-4.8.1s-3.6 0-4.8-.1c-3.3-.1-4.8-1.7-4.9-4.9C2.2 15.6 2.2 15.2 2.2 12s0-3.6.1-4.8C2.4 3.9 3.9 2.4 7.2 2.3 8.4 2.2 8.8 2.2 12 2.2ZM12 0C8.7 0 8.3 0 7.1.1 2.7.3.3 2.7.1 7.1 0 8.3 0 8.7 0 12s0 3.7.1 4.9c.2 4.4 2.6 6.8 7 7C8.3 24 8.7 24 12 24s3.7 0 4.9-.1c4.4-.2 6.8-2.6 7-7 .1-1.2.1-1.6.1-4.9s0-3.7-.1-4.9c-.2-4.4-2.6-6.8-7-7C15.7 0 15.3 0 12 0Zm0 5.8a6.2 6.2 0 1 0 0 12.4 6.2 6.2 0 0 0 0-12.4ZM12 16a4 4 0 1 1 0-8 4 4 0 0 1 0 8Zm6.4-11.8a1.4 1.4 0 1 0 0 2.9 1.4 1.4 0 0 0 0-2.9Z"/></svg>'

# ---------- URLs per language ----------
URL = {
    "en": {"home": "/", "about": "/rvfstory/", "factory": "/factory/", "products": "/products/", "contact": "/contact-us/", "services": "/services/", "gallery": "/gallery/", "careers": "/careers/",
           **{s: f"/products/{s}/" for s in SLUGS}},
    "ar": {"home": "/home-ar/", "about": "/rvfstory-ar/", "factory": "/factory-ar/", "products": "/products-ar/", "contact": "/contact-us-ar/", "services": "/services-ar/", "gallery": "/gallery-ar/", "careers": "/careers-ar/",
           **{s: f"/products-ar/{s}/" for s in SLUGS}},
}

# ---------- shared text ----------
T = {
 "en": dict(
   dir="ltr", skip="Skip to content", menu="Menu", name="Riyadh Velvet Factory", wm1="Riyadh Velvet", wm2="Factory",
   other="العربية", other_lang="ar", other_label="عربي – Arabic",
   nav=[("about", "About Us"), ("factory", "Our Factory"), ("products", "Products"), ("services", "Services"), ("gallery", "Gallery"), ("careers", "Careers"), ("contact", "Contact Us")],
   contact="Contact", home="Home", careers="Careers", privacy="Privacy Policy", terms="Terms of Service",
   tagline="Colour, woven with faith. Made in Riyadh since 1983.",
   f_visit="Visit us", f_talk="Talk to us", f_explore="Explore", f_company="Company",
   address="Exit 15, New Al Kharj Road,<br>Second Industrial City, Riyadh, Saudi Arabia",
   hours="Saturday – Thursday, 6 am – 6 pm",
   rights="Riyadh Velvet Factory. All rights reserved.", woven="Woven in Riyadh, Saudi Arabia",
   x_label="RVF on X / Twitter", ig_label="RVF on Instagram",
   explore="Explore", enquire="Enquire", view_all="View all products", other_products="More products",
   cta_h='Let’s weave something <em>together</em>', cta_p="Wholesale, custom designs or a factory visit. Should you have any queries, we’re happy to help.",
   cta_btn="Get in touch",
   products=[("prayer-rugs", "Prayer Rugs", "Where our story began"), ("light-carpet", "Light Carpet", "Soft, light, colourful"),
             ("upholsteries", "Upholsteries", "Fabrics for every room"), ("polypropylene-threads", "Polypropylene Threads", "Spun in-house")],
   nums=[('<b>1983</b>', 'Founded · 1406 H'), ('<b data-count="100">100</b>', 'Manufacturing machines'),
         ('<b data-count="500" data-suffix="+">500+</b>', 'Employees'), ('<b data-count="43" data-suffix="+" data-since="1983">43+</b>', 'Years of experience')],
   rows=[("Spinning", "Our polypropylene threads are spun in-house, so colour and quality are controlled from the very first fibre.", SPIN_V, SPIN_P, "Watch: Spinning"),
         ("Weaving", "From 8 machines on day one to 100 operating today, weaving prayer rugs, light carpet and upholsteries.", MACH_V, MACH_P, "Watch: Our machines"),
         ("Our people", "More than 500 employees call this factory home, including 100 Saudi women working on our lines.", EMP_V, EMP_P, "Watch: Our people")],
   q_pill="Our founding belief", q="Prayer is a key to heaven", q_cite="What our father always said",
   story_pill="Our story", story_h='What does the <em>key</em> stand for?',
   story_p1='Our father always said: <strong>prayer is a key to heaven.</strong> There started our journey, and the key became our logo.',
   story_p2='It all began with the prayer rugs in 1983 (1406 H). The same belief is woven into everything we make today.',
   key_film="Watch the key film", key_label="Play: what does the key stand for?",
   over="Over", exp_h="years of combined experience", exp_p="We have the know-how you need.", floor="Watch the factory floor",
   k=("Address", "Email", "Phone", "Hours"),
   form_h="Enquiries / Feedback", sent="Thank you for contacting RVF. Our customer support will contact you soon.",
   f=("Name", "Email", "Phone (optional)", "Subject", "Message", "Submit enquiry"),
   ring="Riyadh Velvet Factory • Since 1983 • ",
 ),
 "ar": dict(
   dir="rtl", skip="انتقل إلى المحتوى", menu="القائمة", name="مصنع الرياض المخملي", wm1="مصنع الرياض المخملي", wm2="Riyadh Velvet Factory",
   other="English", other_lang="en", other_label="English",
   nav=[("about", "من نحن"), ("factory", "مصنعنا"), ("products", "منتجاتنا"), ("services", "خدماتنا"), ("gallery", "معرض الصور"), ("careers", "الوظائف"), ("contact", "اتصل بنا")],
   contact="تواصل", home="الرئيسية", careers="التوظيف", privacy="سياسة الخصوصية", terms="سياسة الاستخدام",
   tagline="ألوانٌ تُنسج بإيمان. صُنعت في الرياض منذ ١٩٨٣.",
   f_visit="زورونا", f_talk="تحدث إلينا", f_explore="استكشف", f_company="الشركة",
   address="مخرج ١٥، طريق الخرج الجديد<br>المدينة الصناعية الثانية، الرياض، المملكة العربية السعودية",
   hours="من السبت إلى الخميس، ٦ صباحاً – ٦ مساءً",
   rights="مصنع الرياض المخملي. جميع الحقوق محفوظة.", woven="صُنع في الرياض، المملكة العربية السعودية",
   x_label="حساب المصنع على إكس", ig_label="حساب المصنع على إنستغرام",
   explore="استكشف", enquire="استفسر", view_all="جميع المنتجات", other_products="منتجات أخرى",
   cta_h='لننسج شيئاً <em>معاً</em>', cta_p="للطلبات بالجملة أو التصاميم الخاصة أو زيارة المصنع. لأي استفسار، يسعدنا مساعدتك.",
   cta_btn="تواصل معنا",
   products=[("prayer-rugs", "سجاد الصلاة", "من هنا بدأت قصتنا"), ("light-carpet", "السجاد الخفيف", "ناعم وخفيف وملوّن"),
             ("upholsteries", "الأقمشة الشعبية", "أقمشة لكل غرفة"), ("polypropylene-threads", "خيوط بولي بروبلين", "نغزلها في مصنعنا")],
   nums=[('<b>١٩٨٣</b>', 'التأسيس · ١٤٠٦هـ'), ('<b data-count="100">١٠٠</b>', 'آلة تصنيع'),
         ('<b data-count="500" data-suffix="+">٥٠٠+</b>', 'موظف'), ('<b data-count="43" data-suffix="+" data-since="1983">٤٣+</b>', 'سنة من الخبرة')],
   rows=[("الغزل", "نغزل خيوط بولي بروبلين في مصنعنا، لنتحكم في اللون والجودة من أول خيط.", SPIN_V, SPIN_P, "شاهد: الغزل"),
         ("النسيج", "من ثماني آلات في يومنا الأول إلى ١٠٠ آلة نشغّلها اليوم، تنسج سجاد الصلاة والسجاد الخفيف والأقمشة الشعبية.", MACH_V, MACH_P, "شاهد: آلاتنا"),
         ("فريقنا", "أكثر من ٥٠٠ موظف يعتبرون المصنع بيتهم، منهم ١٠٠ امرأة سعودية يعملن في خطوط الإنتاج.", EMP_V, EMP_P, "شاهد: فريقنا")],
   q_pill="إيماننا منذ البداية", q="الصلاة مفتاح الجنة", q_cite="كما كان يقول والدنا دائماً",
   story_pill="قصتنا", story_h='ماذا يمثّل <em>المفتاح</em>؟',
   story_p1='لطالما قال والدنا: <strong>الصلاة مفتاح الجنة.</strong> من هنا بدأت مسيرتنا، وأصبح المفتاح شعارنا.',
   story_p2='بدأ كل شيء بسجادة الصلاة عام ١٩٨٣ (١٤٠٦هـ)، وما زال هذا الإيمان منسوجاً في كل ما نصنعه اليوم.',
   key_film="شاهد فيلم المفتاح", key_label="تشغيل: ماذا يمثّل المفتاح؟",
   over="أكثر من", exp_h="سنة من الحصاد والخبرة", exp_p="نحن نفهم ما تحتاجه.", floor="شاهد أرض المصنع",
   k=("العنوان", "البريد", "الهاتف", "ساعات العمل"),
   form_h="الاستفسارات / الملاحظات", sent="شكراً لتواصلك مع مصنع الرياض المخملي. سيتواصل معك فريق خدمة العملاء قريباً.",
   f=("الاسم", "البريد الإلكتروني", "رقم الجوال (اختياري)", "الموضوع", "الرسالة", "إرسال الاستفسار"),
   ring="مصنع الرياض المخملي • منذ ١٩٨٣ • صُنع في الرياض • ",
 ),
}


def other_lang(L): return "ar" if L == "en" else "en"


# ---------- chrome ----------
def head(L, key, title, desc, path, alt_path, robots=""):
    t = T[L]
    hl = other_lang(L)
    return f'''<!DOCTYPE html>
<html lang="{L}" dir="{t['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="keywords" content="{KEYWORDS}">
{VERIFY}{robots}
<link rel="canonical" href="{SITE}{path}">
<link rel="alternate" hreflang="{L}" href="{SITE}{path}">
<link rel="alternate" hreflang="{hl}" href="{SITE}{alt_path}">
<meta property="og:site_name" content="Riyadh Velvet Factory">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{OG_IMG}">
<meta name="twitter:card" content="summary_large_image">
{FAV}
{FONTS}
<link rel="stylesheet" href="/assets/style.css">
<meta name="theme-color" content="#050505">
</head>
<body class="lang-{L}">
'''


def header(L, active, other_href):
    t = T[L]; u = URL[L]
    links = "".join(f'<li><a href="{u[k]}"{" class=active aria-current=page" if k == active else ""}>{n}</a></li>' for k, n in t["nav"])
    return f'''<a class="skip" href="#main">{t['skip']}</a>
<header class="site-header">
  <div class="wrap bar">
    <div class="bar-start"></div>
    <a class="brand" href="{u['home']}" aria-label="{t['name']}"><img src="{I}rvf-key.svg" alt="" width="118" height="48"><span class="wm"><b>{t['name']}</b></span></a>
    <div class="bar-end">
      <a class="link txt" href="{u['contact']}">{t['contact']}</a>
      <a class="circ" href="{u['contact']}" aria-label="{t['contact']}">{UP}</a>
      <a class="circ lang-circ" href="{other_href}" lang="{t['other_lang']}" aria-label="{t['other_label']}" title="{t['other']}">{GLOBE}</a>
      <button class="menu-btn" aria-expanded="false" aria-controls="nav" aria-label="{t['menu']}"><span></span></button>
    </div>
    <nav id="nav" aria-label="Main">
      <ul>{links}</ul>
      <div class="nav-extra"><a class="btn" href="{u['contact']}">{t['cta_btn']}</a><a class="btn ghost" href="{other_href}" lang="{t['other_lang']}">{t['other']}</a></div>
    </nav>
  </div>
</header>'''


def footer(L, other_href):
    t = T[L]; u = URL[L]
    links = "".join(f'<li><a href="{u[k]}">{n}</a></li>' for k, n in t["nav"])
    prods = "".join(f'<li><a href="{u[s]}">{n}</a></li>' for s, n, _ in t["products"])
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="foot-top">
      <a class="brand" href="{u['home']}" aria-label="{t['name']}"><img src="{I}rvf-key.svg" alt="" width="118" height="48" loading="lazy"><span class="wm"><b>{t['name']}</b></span></a>
      <p class="tagline">{t['tagline']}</p>
      <div class="social">
        <a class="circ" href="https://twitter.com/rvfksa" aria-label="{t['x_label']}">{X_ICON}</a>
        <a class="circ" href="https://www.instagram.com/rvfksa/" aria-label="{t['ig_label']}">{IG_ICON}</a>
      </div>
    </div>
    <div class="foot-cols">
      <div><h4>{t['f_visit']}</h4><address class="muted">{t['address']}</address><h4 class="sp">{t['f_talk']}</h4><ul><li><a href="mailto:info@rvf.sa">info@rvf.sa</a></li><li><a href="tel:+966112919191" dir="ltr">+966 11 291 9191</a></li><li>{t['hours']}</li></ul></div>
      <div><h4>{t['f_explore']}</h4><ul>{links}</ul></div>
      <div><h4>{dict(t['nav'])['products']}</h4><ul>{prods}</ul></div>
      <div><h4>{t['f_company']}</h4><ul><li><a href="{u['careers']}">{t['careers']}</a></li><li><a href="/privacy-policy/">{t['privacy']}</a></li><li><a href="/terms-of-service/">{t['terms']}</a></li><li><a href="{other_href}" lang="{t['other_lang']}">{t['other']}</a></li></ul></div>
    </div>
    <div class="copy"><p>© 2018–<span class="yr">2026</span> {t['rights']}</p><p>{t['woven']}</p></div>
  </div>
</footer>
<script src="/assets/site.js" defer></script>
</body>
</html>
'''


# ---------- reusable blocks ----------
def page_hero(L, crumbs, title, lead, img, pill=None):
    t = T[L]; u = URL[L]
    cr = f'<a href="{u["home"]}">{t["home"]}</a>' + "".join(f'<span aria-hidden="true">/</span>' + (f'<a href="{h}">{n}</a>' if h else f'<span aria-current="page">{n}</span>') for n, h in crumbs)
    return f'''<section class="page-hero">
  <div class="hero-bg"><img src="{img}" alt="" fetchpriority="high"></div>
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb">{cr}</nav>
    {f'<span class="pill">{pill}</span>' if pill else ''}
    <h1 class="glow">{title}</h1>
    {f'<p class="lead">{lead}</p>' if lead else ''}
  </div>
</section>'''


def rows_block(L, open_first=True):
    t = T[L]
    return "".join(f'''<details class="row-item"{' open' if i == 0 and open_first else ''} name="steps"><summary><span class="t"><span class="n">0{i+1}</span><h3>{n}</h3></span>{LONG}</summary><div class="row-body"><p>{p}</p><button class="media" type="button" data-video="{v}" data-poster="{po}" aria-label="{lab}"><img src="{po}" alt="" loading="lazy"><span class="circ lg">{PLAY}</span></button></div></details>''' for i, (n, p, v, po, lab) in enumerate(t["rows"]))


def numbers_block(L):
    return '<section><div class="wrap"><div class="numbers">' + "".join(f'<div class="num reveal" style="--d:{i*0.08:.2f}s">{b}<span>{s}</span></div>' for i, (b, s) in enumerate(T[L]["nums"])) + '</div></div></section>'


def story_block(L, sid="story"):
    t = T[L]
    return f'''<section class="section" id="{sid}">
  <div class="wrap story">
    <button class="pic-a reveal" type="button" data-video="{KEY_V}" data-poster="{KEY_P}" aria-label="{t['key_label']}" data-tall="1">
      <video autoplay muted loop playsinline poster="{KEY_P}" aria-hidden="true"><source src="{KEY_V}" type="video/mp4"></video>
      <span class="circ lg">{PLAY}</span>
    </button>
    <div class="story-text reveal" style="--d:.1s">
      <span class="pill">{t['story_pill']}</span>
      <h2>{t['story_h']}</h2>
      <p>{t['story_p1']}</p>
      <p>{t['story_p2']}</p>
      <button class="link" type="button" data-video="{KEY_V}" data-poster="{KEY_P}" data-tall="1">{t['key_film']}<span class="circ">{UP}</span></button>
    </div>
    <div class="pic-b reveal" style="--d:.15s"><img src="{FLOOR_P}" alt="" loading="lazy"></div>
  </div>
</section>'''


def products_grid(L, exclude=None):
    t = T[L]; u = URL[L]
    items = [p for p in t["products"] if p[0] != exclude]
    return '<div class="products' + (' three' if exclude else '') + '">' + "".join(
        f'<a class="product reveal" style="--d:{i*0.08:.2f}s" href="{u[s]}"><span class="ph"><img src="{PRODUCT_IMG[s]}" alt="" loading="lazy"></span><span class="meta"><span><h3>{n}</h3><small>{sm}</small></span><span class="circ">{UP}</span></span></a>'
        for i, (s, n, sm) in enumerate(items)) + '</div>'


def marquee(L):
    mq = "".join(f'<span{" class=o" if i % 2 else ""}>{n}</span><i>✦</i>' for i, (_, n, _) in enumerate(T[L]["products"]))
    return f'<div class="marquee" aria-hidden="true"><div class="track">{mq*2}</div></div>'


def quote_block(L):
    t = T[L]
    return f'''<section class="section quote-sec">
  <div class="wrap reveal">
    <span class="pill">{t['q_pill']}</span>
    <blockquote><p class="glow">{t['q']}</p><cite>{t['q_cite']}</cite></blockquote>
  </div>
</section>'''


def exp_block(L):
    t = T[L]
    return f'''<section class="exp">
  <video autoplay muted loop playsinline poster="{FLOOR_P}" aria-hidden="true"><source src="{FLOOR_V}" type="video/mp4"></video>
  <div class="reveal">
    <span class="over">{t['over']}</span>
    <span class="big glow-accent"><span data-count="43" data-since="1983">{'٤٣' if L == 'ar' else '43'}</span></span>
    <h2>{t['exp_h']}</h2>
    <p>{t['exp_p']}</p>
    <button class="btn ghost" type="button" data-video="{FLOOR_V}" data-poster="{FLOOR_P}">{t['floor']}</button>
  </div>
</section>'''


def cta_block(L):
    t = T[L]; u = URL[L]
    return f'''<section class="section cta-band">
  <div class="wrap reveal">
    <h2 class="glow">{t['cta_h']}</h2>
    <p class="lead">{t['cta_p']}</p>
    <a class="link big-link" href="{u['contact']}">{t['cta_btn']}<span class="circ lg">{UP}</span></a>
  </div>
</section>'''


def contact_block(L, next_url, with_map=True):
    t = T[L]
    return f'''<div class="contact">
      <div class="reveal">
        <ul class="info">
          <li><span class="k">{t['k'][0]}</span><address>{t['address']}</address></li>
          <li><span class="k">{t['k'][1]}</span><a href="mailto:info@rvf.sa">info@rvf.sa</a></li>
          <li><span class="k">{t['k'][2]}</span><a href="tel:+966112919191" dir="ltr">+966 11 291 9191</a></li>
          <li><span class="k">{t['k'][3]}</span><span>{t['hours']}</span></li>
        </ul>
        <div class="social">
          <a class="circ" href="https://twitter.com/rvfksa" aria-label="{t['x_label']}">{X_ICON}</a>
          <a class="circ" href="https://www.instagram.com/rvfksa/" aria-label="{t['ig_label']}">{IG_ICON}</a>
        </div>
      </div>
      <form class="form reveal" style="--d:.1s" action="https://formsubmit.co/info@rvf.sa" method="POST">
        <h3>{t['form_h']}</h3>
        <p class="sent" role="status" hidden>{t['sent']}</p>
        <input type="hidden" name="_subject" value="RVF website enquiry">
        <input type="hidden" name="_template" value="table">
        <input type="hidden" name="_next" value="{next_url}">
        <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <div class="row">
          <label>{t['f'][0]}<input name="name" required autocomplete="name"></label>
          <label>{t['f'][1]}<input type="email" name="email" required autocomplete="email"></label>
        </div>
        <div class="row">
          <label>{t['f'][2]}<input type="tel" name="phone" autocomplete="tel"></label>
          <label>{t['f'][3]}<input name="subject"></label>
        </div>
        <label>{t['f'][4]}<textarea name="message" rows="4" required></textarea></label>
        <button class="btn" type="submit">{t['f'][5]}</button>
      </form>
    </div>
    {f'<div class="map reveal"><iframe title="{t["name"]}" loading="lazy" src="https://maps.google.com/maps?q=Riyadh%20Velvet%20Factory%2C%20Second%20Industrial%20City%2C%20Riyadh&output=embed"></iframe></div>' if with_map else ''}'''


# ---------- pages ----------
HOME = {
 "en": dict(
   title="Riyadh Velvet Factory | Prayer Rugs, Carpet & Upholstery | Riyadh, Saudi Arabia",
   desc="Riyadh Velvet Factory is the largest carpet manufacturing factory in Saudi Arabia. We produce prayer rugs, carpet, upholsteries and polypropylene threads.",
   h1a="Colour, woven", h1b="with faith", scroll="Scroll down",
   hero_p="The largest carpet factory in Saudi Arabia. Prayer rugs, light carpet, upholsteries and polypropylene threads, made in Riyadh since 1983.",
   explore_products="Explore products",
   intro='Since 1983, <b>Riyadh Velvet Factory</b> has grown from 8 machines into the largest carpet factory in Saudi Arabia, and the 3rd largest in the Middle East.',
   cards=[("About Us", "about", PRODUCT_IMG["prayer-rugs"]), ("Our Factory", "factory", FLOOR_P), ("Our Products", "products", PRODUCT_IMG["light-carpet"])],
   fac_pill="Inside the factory", fac_h='From thread to carpet, <em>under one roof</em>',
   fac_p="We started in 1983 with 8 manufacturing machines. Today we spin, weave and finish under one roof in Riyadh.",
   prod_pill="Our products", prod_h='Colour you can <em>feel</em>',
   prod_p="Prayer rugs, light carpet, upholsteries and polypropylene threads. Choose a product to learn more.",
 ),
 "ar": dict(
   title="مصنع الرياض المخملي | سجاد الصلاة والسجاد والأقمشة | الرياض، السعودية",
   desc="مصنع الرياض المخملي هو أكبر مصنع سجاد في المملكة العربية السعودية. نحن نصنع سجاد الصلاة والسجاد الخفيف، بالإضافة إلى الأقمشة الشعبية وخيوط بولي بروبلين.",
   h1a="ألوانٌ تُنسج", h1b="بإيمان", scroll="انتقل للأسفل",
   hero_p="أكبر مصنع للسجاد في المملكة العربية السعودية. سجاد الصلاة والسجاد الخفيف والأقمشة الشعبية وخيوط بولي بروبلين، صُنعت في الرياض منذ ١٩٨٣.",
   explore_products="تصفّح منتجاتنا",
   intro='منذ عام ١٩٨٣، نما <b>مصنع الرياض المخملي</b> من ثماني آلات ليصبح أكبر مصنع للسجاد في المملكة، والثالث على مستوى الشرق الأوسط.',
   cards=[("من نحن", "about", PRODUCT_IMG["prayer-rugs"]), ("مصنعنا", "factory", FLOOR_P), ("منتجاتنا", "products", PRODUCT_IMG["light-carpet"])],
   fac_pill="داخل المصنع", fac_h='من الخيط إلى السجادة، <em>تحت سقف واحد</em>',
   fac_p="بدأنا عام ١٩٨٣ بثماني آلات تصنيع. واليوم نغزل وننسج ونشطّب تحت سقف واحد في الرياض.",
   prod_pill="منتجاتنا", prod_h='ألوان <em>تلمسها</em>',
   prod_p="سجاد الصلاة، السجاد الخفيف، الأقمشة الشعبية وخيوط بولي بروبلين. اختر منتجاً لمعرفة المزيد.",
 ),
}


def home_page(L):
    t = T[L]; c = HOME[L]; u = URL[L]
    ringid = "ring-" + L
    cards = "".join(f'<a class="card reveal" style="--d:{i*0.08:.2f}s" href="{u[k]}"><img src="{img}" alt="" loading="lazy"><h3>{n}</h3><span class="link">{t["explore"]}<span class="circ">{UP}</span></span></a>' for i, (n, k, img) in enumerate(c["cards"]))
    text_attr = ' direction="ltr"' if L == "ar" else ""
    tp_attr = ' textLength="342"' if L == "en" else ""
    body = f'''<main id="main">
<section class="hero" id="home">
  <div class="hero-bg"><picture><source media="(max-width:700px) and (orientation:portrait)" srcset="{I}hero-carpets-mobile.webp" type="image/webp"><source srcset="{I}hero-carpets-1600.webp 1600w, {I}hero-carpets-2400.webp 2400w" sizes="100vw" type="image/webp"><img src="{I}hero-carpets.jpg" alt="" fetchpriority="high" width="2400" height="1350"></picture></div>
  <div class="wrap hero-inner">
    <div>
      <div class="badge" aria-hidden="true">
        <svg class="ring" viewBox="0 0 140 140"><defs><path id="{ringid}" d="M70,70 m-55,0 a55,55 0 1,1 110,0 a55,55 0 1,1 -110,0"/></defs><text{text_attr}><textPath href="#{ringid}"{tp_attr}>{t['ring']}</textPath></text></svg>
        <span class="core"><img src="{I}rvf-key.svg" alt="" width="60" height="25"></span>
      </div>
      <h1 class="glow"><span>{c['h1a']}</span> <span class="l2">{c['h1b']}</span><a class="circ scroll-cue" href="#about" aria-label="{c['scroll']}">{DOWN}</a></h1>
    </div>
    <div class="hero-side">
      <p>{c['hero_p']}</p>
      <a class="link" href="{u['products']}">{c['explore_products']}<span class="circ">{UP}</span></a>
    </div>
  </div>
</section>

<section class="intro" id="about">
  <div class="wrap">
    <p class="big reveal">{c['intro']}</p>
    <div class="cards">{cards}</div>
  </div>
</section>

<section class="section approach" id="factory">
  <div class="wrap">
    <div class="head center reveal">
      <span class="pill">{c['fac_pill']}</span>
      <h2 class="glow">{c['fac_h']}</h2>
      <p class="lead">{c['fac_p']}</p>
    </div>
    <div class="rows reveal">{rows_block(L)}</div>
  </div>
</section>

{story_block(L)}

{numbers_block(L)}

<section class="section" id="products">
  <div class="wrap">
    <div class="prod-head reveal">
      <div><span class="pill">{c['prod_pill']}</span><h2 class="glow">{c['prod_h']}</h2></div>
      <p class="lead">{c['prod_p']}</p>
    </div>
    {products_grid(L)}
  </div>
</section>

{marquee(L)}

{quote_block(L)}

{exp_block(L)}

{cta_block(L)}
</main>
'''
    return head(L, "home", c["title"], c["desc"], u["home"], URL[other_lang(L)]["home"]) + header(L, None, URL[other_lang(L)]["home"]) + "\n" + body + footer(L, URL[other_lang(L)]["home"])


ABOUT = {
 "en": dict(title="About Us | Riyadh Velvet Factory", desc="The story of Riyadh Velvet Factory: founded in Riyadh in 1983, today the largest carpet factory in Saudi Arabia.",
   h1='Woven in Riyadh <em>since 1983</em>', lead="A family story that began with prayer rugs and grew into the largest carpet factory in Saudi Arabia.",
   intro='We started in 1983 (1406 H) with <b>8 machines</b>. Today <b>100 machines</b> and more than <b>500 people</b> make Riyadh Velvet Factory the largest carpet factory in Saudi Arabia, and the 3rd largest in the Middle East.',
   j_pill="Our journey", j_h='From 8 machines <em>to 100</em>',
   journey=[("1983", "Where it all began", "Founded in Riyadh in 1406 H with 8 manufacturing machines, starting with prayer rugs."),
            ("100", "Machines today", "We now spin, weave and finish under one roof in Riyadh's Second Industrial City."),
            ("500+", "People", "More than 500 employees call this factory home."),
            ("100", "Saudi women", "100 Saudi women work on our production lines."),
            ("3rd", "In the Middle East", "The largest carpet factory in Saudi Arabia, and the 3rd largest in the region.")],
   people_pill="Our people", people_h='The hands behind <em>every rug</em>', people_p="More than 500 employees, including 100 Saudi women, bring our carpets to life every day.", people_btn="Watch: Our people"),
 "ar": dict(title="من نحن | مصنع الرياض المخملي", desc="قصة مصنع الرياض المخملي: تأسس في الرياض عام ١٩٨٣، وهو اليوم أكبر مصنع للسجاد في المملكة العربية السعودية.",
   h1='نُنسج في الرياض <em>منذ ١٩٨٣</em>', lead="قصة عائلية بدأت بسجادة الصلاة، ونمت لتصبح أكبر مصنع للسجاد في المملكة.",
   intro='بدأنا عام ١٩٨٣ (١٤٠٦هـ) <b>بثماني آلات</b>. واليوم بفضل <b>١٠٠ آلة</b> وأكثر من <b>٥٠٠ موظف</b> أصبح مصنع الرياض المخملي أكبر مصنع للسجاد في المملكة، والثالث على مستوى الشرق الأوسط.',
   j_pill="مسيرتنا", j_h='من ٨ آلات <em>إلى ١٠٠</em>',
   journey=[("١٩٨٣", "حيث بدأ كل شيء", "تأسس في الرياض عام ١٤٠٦هـ بثماني آلات تصنيع، وكانت البداية بسجادة الصلاة."),
            ("١٠٠", "آلة اليوم", "نغزل وننسج ونشطّب تحت سقف واحد في المدينة الصناعية الثانية بالرياض."),
            ("٥٠٠+", "موظف", "أكثر من ٥٠٠ موظف يعتبرون المصنع بيتهم."),
            ("١٠٠", "امرأة سعودية", "١٠٠ امرأة سعودية يعملن في خطوط الإنتاج."),
            ("الثالث", "في الشرق الأوسط", "أكبر مصنع للسجاد في المملكة، والثالث على مستوى المنطقة.")],
   people_pill="فريقنا", people_h='الأيدي التي تصنع <em>كل سجادة</em>', people_p="أكثر من ٥٠٠ موظف، منهم ١٠٠ امرأة سعودية، يصنعون سجادنا كل يوم.", people_btn="شاهد: فريقنا"),
}


def about_page(L):
    t = T[L]; c = ABOUT[L]; u = URL[L]; o = URL[other_lang(L)]
    journey = "".join(f'<li class="reveal" style="--d:{i*0.06:.2f}s"><b class="glow-accent">{a}</b><div><h3>{h}</h3><p>{p}</p></div></li>' for i, (a, h, p) in enumerate(c["journey"]))
    body = f'''<main id="main">
{page_hero(L, [(dict(t['nav'])['about'], None)], c['h1'], c['lead'], I + 'page-about.webp')}
<section class="intro"><div class="wrap"><p class="big reveal">{c['intro']}</p></div></section>
{story_block(L)}
{quote_block(L)}
<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="head reveal"><span class="pill">{c['j_pill']}</span><h2 class="glow">{c['j_h']}</h2></div>
    <ol class="journey">{journey}</ol>
  </div>
</section>
<section class="section split-media" style="padding-top:0">
  <div class="wrap split">
    <div class="reveal"><span class="pill">{c['people_pill']}</span><h2 class="glow">{c['people_h']}</h2><p class="lead">{c['people_p']}</p></div>
    <button class="media reveal" type="button" data-video="{EMP_V}" data-poster="{EMP_P}" aria-label="{c['people_btn']}"><img src="{EMP_P}" alt="" loading="lazy"><span class="circ lg">{PLAY}</span></button>
  </div>
</section>
{numbers_block(L)}
{cta_block(L)}
</main>
'''
    return head(L, "about", c["title"], c["desc"], u["about"], o["about"]) + header(L, "about", o["about"]) + "\n" + body + footer(L, o["about"])


FACTORY = {
 "en": dict(title="Our Factory | Riyadh Velvet Factory", desc="Inside Riyadh Velvet Factory: 100 machines spinning, weaving and finishing carpet under one roof in Riyadh.",
   h1='From thread to carpet, <em>under one roof</em>', lead="We started in 1983 with 8 manufacturing machines. Today we spin, weave and finish under one roof in Riyadh.",
   cap_pill="Capabilities", cap_h='What happens <em>inside</em>',
   films_pill="Films", films_h='See the factory <em>at work</em>',
   films=[("Our machines", "From 8 to 100 machines", MACH_V, MACH_P), ("Our people", "500+ employees, 100 Saudi women", EMP_V, EMP_P), ("Spinning", "Threads made in-house", SPIN_V, SPIN_P)]),
 "ar": dict(title="مصنعنا | مصنع الرياض المخملي", desc="داخل مصنع الرياض المخملي: ١٠٠ آلة تغزل وتنسج وتشطّب السجاد تحت سقف واحد في الرياض.",
   h1='من الخيط إلى السجادة، <em>تحت سقف واحد</em>', lead="بدأنا عام ١٩٨٣ بثماني آلات تصنيع. واليوم نغزل وننسج ونشطّب تحت سقف واحد في الرياض.",
   cap_pill="قدراتنا", cap_h='ماذا يحدث <em>في الداخل</em>',
   films_pill="أفلام", films_h='شاهد المصنع <em>أثناء العمل</em>',
   films=[("آلاتنا", "من ٨ إلى ١٠٠ آلة", MACH_V, MACH_P), ("فريقنا", "أكثر من ٥٠٠ موظف، منهم ١٠٠ امرأة سعودية", EMP_V, EMP_P), ("الغزل", "خيوط تُصنع في مصنعنا", SPIN_V, SPIN_P)]),
}


def factory_page(L):
    t = T[L]; c = FACTORY[L]; u = URL[L]; o = URL[other_lang(L)]
    films = "".join(f'<button class="card film reveal" style="--d:{i*0.08:.2f}s" type="button" data-video="{v}" data-poster="{p}" aria-label="{n}"><img src="{p}" alt="" loading="lazy"><h3>{n}</h3><span class="link">{s}<span class="circ">{PLAY}</span></span></button>' for i, (n, s, v, p) in enumerate(c["films"]))
    body = f'''<main id="main">
{page_hero(L, [(dict(t['nav'])['factory'], None)], c['h1'], c['lead'], I + 'page-factory.webp')}
{numbers_block(L)}
<section class="section approach">
  <div class="wrap">
    <div class="head center reveal"><span class="pill">{c['cap_pill']}</span><h2 class="glow">{c['cap_h']}</h2></div>
    <div class="rows reveal">{rows_block(L)}</div>
  </div>
</section>
{exp_block(L)}
<section class="section">
  <div class="wrap">
    <div class="head reveal"><span class="pill">{c['films_pill']}</span><h2 class="glow">{c['films_h']}</h2></div>
    <div class="cards">{films}</div>
  </div>
</section>
{cta_block(L)}
</main>
'''
    return head(L, "factory", c["title"], c["desc"], u["factory"], o["factory"]) + header(L, "factory", o["factory"]) + "\n" + body + footer(L, o["factory"])


PRODUCTS = {
 "en": dict(title="Products | Riyadh Velvet Factory", desc="Prayer rugs, light carpet, upholsteries and polypropylene threads, made by Riyadh Velvet Factory in Riyadh.",
   h1='Colour you can <em>feel</em>', lead="Prayer rugs, light carpet, upholsteries and polypropylene threads. Choose a product to learn more."),
 "ar": dict(title="منتجاتنا | مصنع الرياض المخملي", desc="سجاد الصلاة والسجاد الخفيف والأقمشة الشعبية وخيوط بولي بروبلين، من صنع مصنع الرياض المخملي في الرياض.",
   h1='ألوان <em>تلمسها</em>', lead="سجاد الصلاة، السجاد الخفيف، الأقمشة الشعبية وخيوط بولي بروبلين. اختر منتجاً لمعرفة المزيد."),
}


def products_page(L):
    t = T[L]; c = PRODUCTS[L]; u = URL[L]; o = URL[other_lang(L)]
    body = f'''<main id="main">
{page_hero(L, [(dict(t['nav'])['products'], None)], c['h1'], c['lead'], I + 'page-products.webp')}
<section class="section"><div class="wrap">{products_grid(L)}</div></section>
{marquee(L)}
{cta_block(L)}
</main>
'''
    return head(L, "products", c["title"], c["desc"], u["products"], o["products"]) + header(L, "products", o["products"]) + "\n" + body + footer(L, o["products"])


PRODUCT_TEXT = {
 "en": {
  "prayer-rugs": ("Where our story began. Prayer rugs were the first thing we made in 1983, inspired by our father’s words: prayer is a key to heaven.", "They are still at the heart of our factory today, woven on our own machines in Riyadh."),
  "light-carpet": ("Soft, light and colourful carpet for homes and mosques alike.", "Woven on our own machines in Riyadh, from threads we spin in-house."),
  "upholsteries": ("Upholstery fabrics for every room.", "Woven in our Riyadh factory alongside our carpets and prayer rugs."),
  "polypropylene-threads": ("Polypropylene threads, spun in-house in our own spinning hall.", "Making our own threads lets us control colour and quality from the very first fibre."),
 },
 "ar": {
  "prayer-rugs": ("من هنا بدأت قصتنا. كانت سجادة الصلاة أول ما صنعناه عام ١٩٨٣، مستلهمين كلمات والدنا: الصلاة مفتاح الجنة.", "وما زالت في قلب مصنعنا حتى اليوم، تُنسج على آلاتنا في الرياض."),
  "light-carpet": ("سجاد ناعم وخفيف وملوّن للمنازل والمساجد.", "يُنسج على آلاتنا في الرياض، من خيوط نغزلها في مصنعنا."),
  "upholsteries": ("أقمشة شعبية لكل غرفة.", "تُنسج في مصنعنا بالرياض إلى جانب السجاد وسجاد الصلاة."),
  "polypropylene-threads": ("خيوط بولي بروبلين نغزلها في صالة الغزل الخاصة بمصنعنا.", "صناعة خيوطنا بأنفسنا تتيح لنا التحكم في اللون والجودة من أول خيط."),
 },
}


def product_page(L, slug):
    t = T[L]; u = URL[L]; o = URL[other_lang(L)]
    name, sub = next((n, s) for k, n, s in t["products"] if k == slug)
    p1, p2 = PRODUCT_TEXT[L][slug]
    img = PRODUCT_IMG[slug]
    subj = ("Enquiry: " if L == "en" else "استفسار: ") + name
    desc = f"{name} | {t['name']}. {p1}"
    body = f'''<main id="main">
<section class="product-hero">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="{u['home']}">{t['home']}</a><span aria-hidden="true">/</span><a href="{u['products']}">{dict(t['nav'])['products']}</a><span aria-hidden="true">/</span><span aria-current="page">{name}</span></nav>
    <div class="ph-grid">
      <button class="ph-img reveal" type="button" data-gallery='["{img}"]' data-title="{name}" aria-label="{name}"><img src="{img}" alt="{name}" fetchpriority="high"></button>
      <div class="ph-text reveal" style="--d:.1s">
        <span class="pill">{sub}</span>
        <h1 class="glow">{name}</h1>
        <p class="lead">{p1}</p>
        <p class="muted">{p2}</p>
        <div class="ph-actions">
          <a class="btn" href="{u['contact']}?subject={subj.replace(' ', '%20')}">{t['enquire']} <svg class="arr" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
          <a class="link" href="{u['products']}">{t['view_all']}<span class="circ">{UP}</span></a>
        </div>
      </div>
    </div>
  </div>
</section>
<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="head reveal"><h2 class="glow">{t['other_products']}</h2></div>
    {products_grid(L, exclude=slug)}
  </div>
</section>
{cta_block(L)}
</main>
'''
    title = f"{name} | {t['name']}"
    return head(L, slug, title, desc, u[slug], o[slug]) + header(L, "products", o[slug]) + "\n" + body + footer(L, o[slug])


CONTACT = {
 "en": dict(title="Contact Us | Riyadh Velvet Factory", desc="Contact Riyadh Velvet Factory in Riyadh: wholesale, custom designs or a factory visit.",
   h1='Let’s weave something <em>together</em>', lead="Wholesale, custom designs or a factory visit. Should you have any queries, we’re happy to help."),
 "ar": dict(title="اتصل بنا | مصنع الرياض المخملي", desc="تواصل مع مصنع الرياض المخملي في الرياض: الطلبات بالجملة أو التصاميم الخاصة أو زيارة المصنع.",
   h1='لننسج شيئاً <em>معاً</em>', lead="للطلبات بالجملة أو التصاميم الخاصة أو زيارة المصنع. لأي استفسار، يسعدنا مساعدتك."),
}


def contact_page(L):
    t = T[L]; c = CONTACT[L]; u = URL[L]; o = URL[other_lang(L)]
    body = f'''<main id="main">
{page_hero(L, [(dict(t['nav'])['contact'], None)], c['h1'], c['lead'], I + 'page-contact.webp')}
<section class="section" id="contact">
  <div class="wrap">
    {contact_block(L, SITE + u['contact'] + '?sent=1')}
  </div>
</section>
</main>
'''
    return head(L, "contact", c["title"], c["desc"], u["contact"], o["contact"]) + header(L, "contact", o["contact"]) + "\n" + body + footer(L, o["contact"])


SERVICES = {
 "en": dict(title="Services | Riyadh Velvet Factory", desc="Wholesale supply, custom designs and factory visits at Riyadh Velvet Factory in Riyadh.",
   h1='Working <em>with us</em>', lead="Wholesale, custom designs or a factory visit. Here is how we can help.",
   s_pill="What we offer", s_h='Three ways to <em>work together</em>',
   items=[("Wholesale", "Prayer rugs, light carpet, upholsteries and polypropylene threads, supplied in wholesale quantities from our factory in Riyadh.", "Wholesale enquiry", PRODUCT_IMG["light-carpet"]),
          ("Custom designs", "Have a design in mind? Talk to us about custom designs for your carpets and prayer rugs.", "Custom design enquiry", PRODUCT_IMG["prayer-rugs"]),
          ("Factory visits", "See how we spin, weave and finish under one roof. Contact us to arrange a visit to our factory in Riyadh's Second Industrial City.", "Factory visit request", FLOOR_P)],
   ask="Enquire"),
 "ar": dict(title="خدماتنا | مصنع الرياض المخملي", desc="التوريد بالجملة والتصاميم الخاصة وزيارات المصنع في مصنع الرياض المخملي بالرياض.",
   h1='اعمل <em>معنا</em>', lead="للطلبات بالجملة أو التصاميم الخاصة أو زيارة المصنع. هكذا يمكننا مساعدتك.",
   s_pill="ماذا نقدّم", s_h='ثلاث طرق <em>للعمل معاً</em>',
   items=[("البيع بالجملة", "سجاد الصلاة والسجاد الخفيف والأقمشة الشعبية وخيوط بولي بروبلين، نوردها بكميات الجملة من مصنعنا في الرياض.", "استفسار عن البيع بالجملة", PRODUCT_IMG["light-carpet"]),
          ("التصاميم الخاصة", "لديك تصميم في ذهنك؟ تحدّث معنا عن التصاميم الخاصة لسجادك وسجاد الصلاة.", "استفسار عن تصميم خاص", PRODUCT_IMG["prayer-rugs"]),
          ("زيارة المصنع", "شاهد كيف نغزل وننسج ونشطّب تحت سقف واحد. تواصل معنا لترتيب زيارة لمصنعنا في المدينة الصناعية الثانية بالرياض.", "طلب زيارة المصنع", FLOOR_P)],
   ask="استفسر"),
}


def services_page(L):
    t = T[L]; c = SERVICES[L]; u = URL[L]; o = URL[other_lang(L)]
    items = "".join(f'''<article class="svc reveal"><div class="svc-img"><img src="{img}" alt="" loading="lazy"></div><div class="svc-text"><span class="n">0{i+1}</span><h3>{h}</h3><p>{p}</p><a class="link" href="{u['contact']}?subject={subj.replace(' ', '%20')}">{c['ask']}<span class="circ">{UP}</span></a></div></article>''' for i, (h, p, subj, img) in enumerate(c["items"]))
    body = f'''<main id="main">
{page_hero(L, [(dict(t['nav'])['services'], None)], c['h1'], c['lead'], I + 'page-products.webp')}
<section class="section">
  <div class="wrap">
    <div class="head center reveal"><span class="pill">{c['s_pill']}</span><h2>{c['s_h']}</h2></div>
    <div class="svcs">{items}</div>
  </div>
</section>
<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="prod-head reveal"><h2>{HOME[L]['prod_h']}</h2><p class="lead">{HOME[L]['prod_p']}</p></div>
    {products_grid(L)}
  </div>
</section>
{cta_block(L)}
</main>
'''
    return head(L, "services", c["title"], c["desc"], u["services"], o["services"]) + header(L, "services", o["services"]) + "\n" + body + footer(L, o["services"])


GALLERY = {
 "en": dict(title="Gallery | Riyadh Velvet Factory", desc="Photos and films of Riyadh Velvet Factory: our products, machines and people.",
   h1='Our factory <em>in pictures</em>', lead="Our products, our machines and our people. Tap a photo to enlarge it, or a film to play it.",
   ph_pill="Photos", ph_h='Products', f_pill="Films", f_h='Inside the <em>factory</em>',
   films=[("The factory floor", FLOOR_V, FLOOR_P), ("Our machines", MACH_V, MACH_P), ("Our people", EMP_V, EMP_P), ("Spinning", SPIN_V, SPIN_P), ("What does the key stand for?", KEY_V, KEY_P)]),
 "ar": dict(title="معرض الصور | مصنع الرياض المخملي", desc="صور وأفلام من مصنع الرياض المخملي: منتجاتنا وآلاتنا وفريقنا.",
   h1='مصنعنا <em>بالصور</em>', lead="منتجاتنا وآلاتنا وفريقنا. اضغط على الصورة لتكبيرها، أو على الفيلم لتشغيله.",
   ph_pill="صور", ph_h='المنتجات', f_pill="أفلام", f_h='داخل <em>المصنع</em>',
   films=[("أرض المصنع", FLOOR_V, FLOOR_P), ("آلاتنا", MACH_V, MACH_P), ("فريقنا", EMP_V, EMP_P), ("الغزل", SPIN_V, SPIN_P), ("ماذا يمثّل المفتاح؟", KEY_V, KEY_P)]),
}


def gallery_page(L):
    t = T[L]; c = GALLERY[L]; u = URL[L]; o = URL[other_lang(L)]
    imgs = [PRODUCT_IMG[k] for k, _, _ in t["products"]]
    names = [n for _, n, _ in t["products"]]
    gal = json.dumps(imgs).replace('"', "&quot;")
    photos = "".join(f'<button class="g-item reveal" style="--d:{i*0.06:.2f}s" type="button" data-gallery="{gal}" data-start="{i}" data-title="{names[i]}" aria-label="{names[i]}"><img src="{src}" alt="{names[i]}" loading="lazy"><span class="cap">{names[i]}</span></button>' for i, src in enumerate(imgs))
    films = "".join(f'<button class="card film reveal" style="--d:{i*0.06:.2f}s" type="button" data-video="{v}" data-poster="{p}"{" data-tall=1" if v == KEY_V else ""} aria-label="{n}"><img src="{p}" alt="" loading="lazy"><h3>{n}</h3><span class="link"><span class="circ">{PLAY}</span></span></button>' for i, (n, v, p) in enumerate(c["films"]))
    body = f'''<main id="main">
{page_hero(L, [(dict(t['nav'])['gallery'], None)], c['h1'], c['lead'], I + 'page-about.webp')}
<section class="section">
  <div class="wrap">
    <div class="head reveal"><span class="pill">{c['ph_pill']}</span><h2>{c['ph_h']}</h2></div>
    <div class="g-grid">{photos}</div>
  </div>
</section>
<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="head reveal"><span class="pill">{c['f_pill']}</span><h2>{c['f_h']}</h2></div>
    <div class="cards">{films}</div>
  </div>
</section>
{cta_block(L)}
</main>
'''
    return head(L, "gallery", c["title"], c["desc"], u["gallery"], o["gallery"]) + header(L, "gallery", o["gallery"]) + "\n" + body + footer(L, o["gallery"])


CAREERS = {
 "en": dict(title="Careers | Riyadh Velvet Factory", desc="Join the team at Riyadh Velvet Factory, the largest carpet factory in Saudi Arabia.",
   h1='Grow <em>with us</em>', lead="Join more than 500 people at the largest carpet factory in Saudi Arabia.",
   w_pill="Why RVF", w_h='A factory that feels <em>like home</em>',
   why=[("500+", "colleagues", "More than 500 employees call this factory home."), ("100", "Saudi women", "100 Saudi women work on our production lines."), ('<span data-count="43" data-suffix="+" data-since="1983">43+</span>', "years", "Decades of know-how, passed on every day on the factory floor.")],
   a_pill="How to apply", a_h='Send us <em>your CV</em>',
   a_p='Email your CV to <a href="mailto:info@rvf.sa?subject=Careers">info@rvf.sa</a> with the subject “Careers”, and tell us which kind of work interests you. Our team will contact you if there is a suitable opening.',
   a_btn="Email your CV"),
 "ar": dict(title="الوظائف | مصنع الرياض المخملي", desc="انضم إلى فريق مصنع الرياض المخملي، أكبر مصنع للسجاد في المملكة العربية السعودية.",
   h1='انمُ <em>معنا</em>', lead="انضم إلى أكثر من ٥٠٠ موظف في أكبر مصنع للسجاد في المملكة.",
   w_pill="لماذا نحن", w_h='مصنع تشعر فيه <em>بأنك في بيتك</em>',
   why=[("٥٠٠+", "زميل", "أكثر من ٥٠٠ موظف يعتبرون المصنع بيتهم."), ("١٠٠", "امرأة سعودية", "١٠٠ امرأة سعودية يعملن في خطوط الإنتاج."), ('<span data-count="43" data-suffix="+" data-since="1983">٤٣+</span>', "سنة", "عقود من الخبرة تنتقل كل يوم في أرض المصنع.")],
   a_pill="طريقة التقديم", a_h='أرسل لنا <em>سيرتك الذاتية</em>',
   a_p='أرسل سيرتك الذاتية إلى <a href="mailto:info@rvf.sa?subject=Careers">info@rvf.sa</a> بعنوان «التوظيف»، وأخبرنا بنوع العمل الذي يهمّك. سيتواصل معك فريقنا عند توفر فرصة مناسبة.',
   a_btn="أرسل سيرتك الذاتية"),
}


def careers_page(L):
    t = T[L]; c = CAREERS[L]; u = URL[L]; o = URL[other_lang(L)]
    why = "".join(f'<div class="num reveal" style="--d:{i*0.08:.2f}s"><b>{a}</b><span><strong>{b}</strong><br>{p}</span></div>' for i, (a, b, p) in enumerate(c["why"]))
    body = f'''<main id="main">
{page_hero(L, [(dict(t['nav'])['careers'], None)], c['h1'], c['lead'], I + 'page-factory.webp')}
<section class="section">
  <div class="wrap">
    <div class="head reveal"><span class="pill">{c['w_pill']}</span><h2>{c['w_h']}</h2></div>
    <div class="numbers three">{why}</div>
  </div>
</section>
<section class="section split-media" style="padding-top:0">
  <div class="wrap split">
    <div class="reveal"><span class="pill">{c['a_pill']}</span><h2>{c['a_h']}</h2><p class="lead prose-links">{c['a_p']}</p><a class="btn" href="mailto:info@rvf.sa?subject=Careers">{c['a_btn']}</a></div>
    <button class="media reveal" type="button" data-video="{EMP_V}" data-poster="{EMP_P}" aria-label="{dict(t['nav'])['careers']}"><img src="{EMP_P}" alt="" loading="lazy"><span class="circ lg">{PLAY}</span></button>
  </div>
</section>
{cta_block(L)}
</main>
'''
    return head(L, "careers", c["title"], c["desc"], u["careers"], o["careers"]) + header(L, "careers", o["careers"]) + "\n" + body + footer(L, o["careers"])


# ---------- legal + 404 (English only) ----------
def legal_page(path, title, desc, inner):
    L = "en"
    body = f'<main id="main" class="page"><section class="wrap prose">{inner}</section></main>\n'
    return head(L, None, title, desc, path, "/home-ar/") + header(L, None, "/home-ar/") + "\n" + body + footer(L, "/home-ar/")


def extract_prose(path):
    s = open(path, encoding="utf-8").read()
    a = s.index('<section class="wrap prose">') + len('<section class="wrap prose">')
    return s[a:s.index("</section>", a)]


def write(path, html):
    d = os.path.dirname(path)
    if d: os.makedirs(d, exist_ok=True)
    open(path, "w", encoding="utf-8").write(html)


def main():
    for L in ("en", "ar"):
        u = URL[L]
        write(u["home"].strip("/") + "/index.html" if u["home"] != "/" else "index.html", home_page(L))
        write(u["about"].strip("/") + "/index.html", about_page(L))
        write(u["factory"].strip("/") + "/index.html", factory_page(L))
        write(u["products"].strip("/") + "/index.html", products_page(L))
        write(u["contact"].strip("/") + "/index.html", contact_page(L))
        write(u["services"].strip("/") + "/index.html", services_page(L))
        write(u["gallery"].strip("/") + "/index.html", gallery_page(L))
        write(u["careers"].strip("/") + "/index.html", careers_page(L))
        for s in SLUGS:
            write(u[s].strip("/") + "/index.html", product_page(L, s))
    # legal pages keep their own text; only the chrome is rebuilt
    for path, title, desc in (("/privacy-policy/", "Privacy Policy | Riyadh Velvet Factory", "Privacy policy of Riyadh Velvet Factory."),
                              ("/terms-of-service/", "Terms of Service | Riyadh Velvet Factory", "Terms of service of Riyadh Velvet Factory.")):
        f = path.strip("/") + "/index.html"
        write(f, legal_page(path, title, desc, extract_prose(f)))
    nf = ('<span class="pill">404</span><h1 class="glow">Page not found</h1><p class="lead">This page does not exist or has moved. / <span lang="ar">هذه الصفحة غير موجودة.</span></p>'
          '<p style="display:flex;gap:.8rem;flex-wrap:wrap;margin-top:2rem"><a class="btn" href="/">Go to the home page</a> <a class="btn ghost" href="/home-ar/" lang="ar">الصفحة الرئيسية</a></p>')
    write("404.html", legal_page("/404.html", "Page not found | Riyadh Velvet Factory", "Page not found.", nf).replace("<head>", '<head>\n<meta name="robots" content="noindex">', 1))
    # sitemap
    urls = [URL[L][k] for L in ("en", "ar") for k in URL[L]] + ["/privacy-policy/", "/terms-of-service/"]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE}{p}</loc></url>\n" for p in urls) + "</urlset>\n")
    print("built", len(urls), "pages")


if __name__ == "__main__":
    main()
