#!/usr/bin/env python3
"""Makes one real address per service (e.g. /study-australia/) from index.html.
Run from this folder after every change to index.html, then commit the folders it writes.
Each folder's index.html is a copy of the site that opens on that service, with its own
title, search description and canonical address. Wording comes from text already on the site."""
import json, os, re, html, shutil
ROOT = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()

def mn_of(en):
    m = re.search(r'"' + re.escape(en) + r'"\s*:\s*"((?:[^"\\\n]|\\.)*)"', src)
    assert m, 'no Mongolian text for: ' + en
    return json.loads('"' + m.group(1) + '"')

SITE = 'EduMaster Consulting Group'
FAM_EN = "Study abroad and visa help for Australia and Ireland. For students who want to study abroad, families inviting relatives to visit, and anyone facing a visa refusal or problem."
FAM_MN = mn_of("Study abroad and visa help for Australia and Ireland.") + ' ' + mn_of("For students who want to study abroad, families inviting relatives to visit, and anyone facing a visa refusal or problem.")
ABOUT_EN = "EduMaster Consulting Group is an education consultancy based in Mongolia. We help students, private schools, universities and companies connect with Australia and Ireland."
ABOUT_MN = "EduMaster Consulting Group нь Монголд төвтэй боловсролын зөвлөх компани юм. Бид сурагч, хувийн сургууль, их дээд сургууль, компаниудыг Австрали, Ирландтай холбоход тусалдаг."
CONTACT_EN = "Meet one of our advisers online about studying abroad or your visa, and work out the right next step together."
CONTACT_MN = "Гадаадад суралцах, визийн асуудлаар манай зөвлөхтэй онлайнаар уулзаж, танд тохирох шийдлийг хамтдаа гаргаарай."

# slug, state, English title, Mongolian title, English description, Mongolian description
PAGES = [
 ('study-and-visa', {'page': 'families'}, 'Study & Visa Help', mn_of('Study & Visa Help'), FAM_EN, FAM_MN),
 ('study-australia', {'page': 'families', 'service': 'study', 'country': 'au', 'anim': 'info'}, 'Study in Australia', mn_of('Study in Australia'), FAM_EN, FAM_MN),
 ('study-ireland', {'page': 'families', 'service': 'study', 'country': 'ie', 'anim': 'info'}, 'Study in Ireland', mn_of('Study in Ireland'), FAM_EN, FAM_MN),
 ('visa-help', {'page': 'visahelp'}, 'Visa help', 'Визийн зөвлөгөө', 'Student and visitor visas, and refusal reviews with a registered migration agent.', mn_of('Student and visitor visas, and refusal reviews with a registered migration agent.')),
 ('health-insurance', {'page': 'families', 'service': 'insurance', 'anim': 'step2'}, 'Health insurance', mn_of('Health insurance'), 'The right student cover arranged before you travel.', mn_of('The right student cover arranged before you travel.')),
 ('educational-partnership', {'page': 'schools'}, 'Educational partnership', mn_of('Educational partnership'), "We connect Mongolian private schools with accredited Australian institutions, for study tours, student pathways and teacher training.", mn_of("We connect Mongolian private schools with accredited Australian institutions, for study tours, student pathways and teacher training.")),
 ('professional-development', {'page': 'business'}, 'Professional Development & Research', mn_of('Professional Development & Research'), "We assess an institution's current situation and, based on its needs, strengths and areas to improve, advise on setting development goals and improving quality and performance.", mn_of("We assess an institution's current situation and, based on its needs, strengths and areas to improve, advise on setting development goals and improving quality and performance.")),
 ('pte-preparation', {'page': 'pte'}, 'PTE Practice', mn_of('PTE Practice'), 'Study and practise with PTE Academic, and reach your goal.', mn_of('Study and practise with PTE Academic, and reach your goal.')),
 ('about', {'page': 'about'}, 'About Us', mn_of('About Us'), ABOUT_EN, ABOUT_MN),
 ('contact', {'page': 'contact'}, 'Book a consultation', mn_of('Book a consultation'), CONTACT_EN, CONTACT_MN),
 # the old site had an English address, /en/; it opens the home page in English
 ('en', {'page': 'home', 'lang': 'en'}, 'EduMaster Consulting Group | Study abroad, visas and educational partnerships', None, 'Study abroad in Australia and Ireland, student and visitor visas, health insurance and educational partnerships. Free consultation.', None),
]

def esc(x): return html.escape(x, quote=True)
def sub1(pat, repl, text):
    new, n = re.subn(pat, lambda m: repl, text, count=1, flags=re.S)
    assert n == 1, pat
    return new

SITEMAP = ['<url><loc>https://edumaster.mn/</loc></url>']
for slug, st, te, tm, de, dm in PAGES:
    url = f'https://edumaster.mn/{slug}/'
    english_only = tm is None
    if english_only:
        title_mn = title_en = te
        dm = de
    else:
        title_mn, title_en = f'{tm} | {SITE}', f'{te} | {SITE}'
    t = src
    t = sub1(r'<title>.*?</title>', f'<title>{esc(title_mn)}</title>', t)
    t = sub1(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(dm)}">', t)
    t = sub1(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', t)
    t = sub1(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{esc(title_mn)}">', t)
    t = sub1(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{esc(dm)}">', t)
    t = sub1(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', t)
    if english_only:
        t = t.replace('<html lang="mn">', '<html lang="en">', 1)
    svc = {'st': st, 'tm': title_mn, 'te': title_en, 'dm': dm, 'de': de, 'on': True}
    if english_only:  # after the visitor switches to Mongolian, use the Mongolian home title and description
        svc['tm'] = re.search(r"HOME_T=\{mn:'([^']*)'", src).group(1)
        svc['dm'] = re.search(r"HOME_D=\{mn:'([^']*)'", src).group(1)
    inject = '<base href="/"><script>window.__SVC=' + json.dumps(svc, ensure_ascii=False).replace('</', '<\\/') + ';</script>'
    t = sub1(r'<meta charset=utf8>', '<meta charset=utf8>' + inject, t)
    out = os.path.join(ROOT, slug)
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(t)
    SITEMAP.append(f'<url><loc>{url}</loc></url>')
open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  ' + '\n  '.join(SITEMAP) + '\n</urlset>\n')
print('wrote', len(PAGES), 'pages')
