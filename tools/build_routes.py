"""Build the route pages (routes/<slug>/index.html) and the routes hub from the country pages.

Route pages reuse the country pages' own content (the "For your situation" blocks, the
essentials and the costs table) plus the compare page's right-to-work and visa rows, so the
facts stay in one place. Re-run after editing a country page or the compare page:
    python3 tools/build_routes.py
"""
import os, re, json, html

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
os.chdir(ROOT)
SITE = 'https://paramedicpathways.net/'

NAME = {'UK': 'the UK', 'IE': 'Ireland', 'AU': 'Australia', 'NZ': 'New Zealand', 'CA': 'Canada', 'US': 'the US'}
TITLE_NAME = {'UK': 'the UK', 'IE': 'Ireland', 'AU': 'Australia', 'NZ': 'New Zealand', 'CA': 'Canada', 'US': 'the United States'}
GN = {'UK': 'United Kingdom', 'IE': 'Ireland', 'AU': 'Australia', 'NZ': 'New Zealand', 'CA': 'Canada', 'US': 'United States'}
SLUG = {'UK': 'united-kingdom', 'IE': 'ireland', 'AU': 'australia', 'NZ': 'new-zealand', 'CA': 'canada', 'US': 'united-states'}

# (slug, origins, destination, origin label for headings)
ROUTES = [
    ('uk-to-australia', ['UK'], 'AU', 'the UK'),
    ('uk-to-new-zealand', ['UK'], 'NZ', 'the UK'),
    ('uk-to-canada', ['UK'], 'CA', 'the UK'),
    ('uk-to-ireland', ['UK'], 'IE', 'the UK'),
    ('uk-to-united-states', ['UK'], 'US', 'the UK'),
    ('australia-and-new-zealand-to-uk', ['AU', 'NZ'], 'UK', 'Australia or New Zealand'),
    ('ireland-to-uk', ['IE'], 'UK', 'Ireland'),
    ('new-zealand-to-australia', ['NZ'], 'AU', 'New Zealand'),
    ('australia-to-new-zealand', ['AU'], 'NZ', 'Australia'),
    ('australia-and-new-zealand-to-canada', ['AU', 'NZ'], 'CA', 'Australia or New Zealand'),
    ('us-to-canada', ['US'], 'CA', 'the US'),
]


def strip(t):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t))).strip()


def section(s, sid):
    m = re.search(r'<section class="sec" id="' + sid + r'">(.*?)</section>', s, re.S)
    return m.group(1) if m else ''


compare = open('compare/index.html').read()


def cmp_cell(row, c):
    i = compare.find('<section class="cmp-row"><h2>' + row)
    j = compare.find('</section>', i)
    m = re.search(r'<div class="cmp-cell" data-c="' + c + r'"><h3>[^<]*</h3>(.*?)</div>', compare[i:j], re.S)
    return m.group(1).strip() if m else ''


tpl = open('about/index.html').read()


# Route-specific facts where the destination's general rows do not apply to this origin
OVERRIDE = {
    'new-zealand-to-australia': {
        'reg': 'Register through Trans-Tasman mutual recognition: apply to Ahpra with your current Paramedic Council registration, with no qualification assessment. Ahpra aims to decide New Zealand applications within 30 days.',
        'rtw': 'New Zealand citizens can live and work in Australia without applying for a visa: the Special Category Visa (subclass 444) is granted on arrival.',
        'visa': 'No visa application for New Zealand citizens; the Special Category Visa (subclass 444) is granted on arrival. Other nationals need a work visa such as the Skills in Demand (subclass 482) visa, AUD 4,015 for the main applicant.',
    },
    'australia-to-new-zealand': {
        'reg': 'Register through Trans-Tasman mutual recognition: apply to the Paramedic Council with your current Ahpra registration, for NZ$450.',
        'rtw': 'Australian citizens and permanent residents can live and work in New Zealand without applying for a visa in advance; a resident visa is granted on arrival.',
        'visa': 'No visa application for Australian citizens; a resident visa is granted on arrival. Other nationals usually need an Accredited Employer Work Visa, from about NZ$1,540.',
    },
    'ireland-to-uk': {
        'rtw': 'Irish citizens can live and work in the UK without a visa under the Common Travel Area.',
        'visa': 'No visa for Irish citizens. Other nationals registered in Ireland need a Health and Care Worker visa: £324 for up to three years or £628 for longer.',
    },
    'us-to-canada': {
        'rtw': 'Express Entry (paramedics are NOC 32102), provincial nominee programmes or an employer-specific work permit. US citizens cannot use International Experience Canada working holidays.',
        'visa': 'Express Entry: CAD 990, plus the CAD 600 right of permanent residence fee and CAD 85 for biometrics. US citizens are not eligible for an IEC working holiday.',
    },
    'australia-and-new-zealand-to-uk': {
        'rtw': 'Aged 18 to 35: the Youth Mobility Scheme gives up to three years with no sponsor. Otherwise a Health and Care Worker visa, which needs a job offer and sponsorship.',
    },
}


def page(slug, origins, dest, olabel):
    dpage = open(f'countries/{SLUG[dest]}/index.html').read()
    dstamp = re.search(r'<span class="stamp">(Checked [A-Za-z]+ \d{4})</span>', section(dpage, 'situation') + section(dpage, 'essentials'))
    blocks = []
    for frm, stage, body in re.findall(r'<article class="situation" data-from="([^"]*)" data-stage="([^"]*)">(.*?)</article>', section(dpage, 'situation'), re.S):
        f = frm.split()
        if any(o in f for o in origins) or (frm == '*' and stage == 'grad') or frm == 'ALL':
            blocks.append(body.strip().replace('href="#', f'href="../../countries/{SLUG[dest]}/index.html#'))
    facts = re.findall(r'<div class="fact"><span class="label">(.*?)</span><span>(.*?)</span></div>', section(dpage, 'essentials'), re.S)
    keep = [f for f in facts if re.match(r'(Regulator|Registration|Overseas applicants|Processing)', f[0])][:4]
    costs = re.search(r'<table class="paytable texttable">.*?</table>', section(dpage, 'costs'), re.S)
    costs_note = re.search(r'<p class="note">(.*?)</p>', section(dpage, 'costs'), re.S)
    rtw = cmp_cell('Right to work', dest)
    visa = cmp_cell('Visa cost and time', dest)
    reg = cmp_cell('Overseas route and cost', dest)
    o = OVERRIDE.get(slug, {})
    rtw, visa, reg = o.get('rtw', rtw), o.get('visa', visa), o.get('reg', reg)
    dn = TITLE_NAME[dest]
    h1 = f'Moving from {olabel} to {dn} as a paramedic'
    title = f'Paramedic moving from {olabel} to {dn}: registration, visa and costs'
    desc = (f'How a paramedic from {olabel} gets registered and allowed to work in {dn}: the registration route, '
            f'visa options, official fees, typical waiting times and current jobs, with links to the official sources.')
    P = '../../'
    body = []
    body.append(f'<section class="page-head"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="{P}index.html">Home</a><span aria-hidden="true">/</span><a href="{P}routes/index.html">Routes</a><span aria-hidden="true">/</span><span aria-current="page">{html.escape(olabel[0].upper()+olabel[1:])} to {dn}</span></nav>'
                f'<div class="sec-head"><h1>{h1}</h1><p>Registration, right to work, costs and timing for paramedics registered in {olabel}. Taken from the <a href="{P}countries/{SLUG[dest]}/index.html">{GN[dest]} guide</a>, which links each point to its official source.</p></div></div></section>')
    if blocks:
        body.append('<section class="sec" id="route"><div class="wrap"><div class="sec-head"><span class="label">Your route</span><h2>What changes for you</h2>'
                    + (f'<span class="stamp">{dstamp.group(1)}</span>' if dstamp else '') + '</div><div class="situations">'
                    + ''.join(f'<article class="situation">{b}</article>' for b in blocks) + '</div></div></section>')
    steps = [
        f'Check how the regulator in {dn} treats a qualification from {olabel} (above) and gather your documents early: transcripts, course outlines, registration certificates and police checks.',
        f'Apply for registration. {strip(reg)}' if reg else 'Apply for registration with the regulator.',
        f'Sort out the right to work. {strip(rtw)}' if rtw else 'Sort out your right to work.',
        f'Find a post and apply. See current <a href="{P}jobs/index.html#country={dest}">jobs in {dn}</a>.',
        'Do not resign, book flights or sign a lease until your registration and visa are confirmed in writing.',
    ]
    body.append('<section class="sec" id="steps"><div class="wrap"><div class="sec-head"><span class="label">Step by step</span><h2>The order to do things in</h2></div><ol class="steps">'
                + ''.join(f'<li><span>{s}</span></li>' for s in steps) + '</ol></div></section>')
    if keep:
        body.append('<section class="sec" id="essentials"><div class="wrap"><div class="sec-head"><span class="label">Essentials</span><h2>Registration in ' + dn + '</h2></div><div class="facts">'
                    + ''.join(f'<div class="fact"><span class="label">{a}</span><span>{b}</span></div>' for a, b in keep) + '</div></div></section>')
    if costs:
        body.append('<section class="sec" id="costs"><div class="wrap"><div class="sec-head"><span class="label">Costs and time</span><h2>What it costs and how long it takes</h2><span class="stamp">Checked December 2026</span>'
                    '<p>Official fees for one applicant, before travel, translations, police checks and English tests. Confirm on the official page before you pay.</p></div>'
                    f'<div class="paytable-wrap">{costs.group(0)}</div>' + (f'<p class="note">{costs_note.group(1)}</p>' if costs_note else '') + '</div></section>')
    if visa:
        body.append(f'<section class="sec" id="visa"><div class="wrap"><div class="sec-head"><span class="label">Visa</span><h2>Visa cost and time</h2></div><div class="prose">{visa if visa.lstrip().startswith('<p') else '<p>' + visa + '</p>'}</div></div></section>')
    others = [r for r in ROUTES if r[0] != slug and (r[2] == dest or set(r[1]) & set(origins))]
    body.append('<section class="sec" id="more"><div class="wrap"><div class="sec-head"><span class="label">Keep reading</span><h2>Next steps</h2></div><ul class="plain">'
                f'<li><a href="{P}countries/{SLUG[dest]}/index.html">The full {GN[dest]} guide</a>, with regions, pay, training and every official source</li>'
                f'<li><a href="{P}jobs/index.html#country={dest}">Current paramedic jobs in {dn}</a></li>'
                f'<li><a href="{P}compare/index.html">Compare all six countries side by side</a></li>'
                f'<li><a href="{P}faq/index.html">Common questions</a> about working holidays, driving licences, police checks and more</li>'
                + ''.join(f'<li><a href="{P}routes/{r[0]}/index.html">{r[3][0].upper() + r[3][1:]} to {TITLE_NAME[r[2]]}</a></li>' for r in others[:4])
                + '</ul><p class="note">General information only, not legal or immigration advice. See our <a href="' + P + 'legal/index.html">terms</a>.</p></div></section>')

    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Routes", "item": SITE + 'routes/'},
        {"@type": "ListItem", "position": 3, "name": f'{olabel} to {dn}', "item": SITE + f'routes/{slug}/'}]}
    s = tpl
    s = re.sub(r'<title>.*?</title>', f'<title>{html.escape(title)} | Paramedic Pathways</title>', s)
    s = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + html.escape(desc), s)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + html.escape(title), s)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + html.escape(desc), s)
    s = s.replace(SITE + 'about/', SITE + f'routes/{slug}/').replace(' aria-current="page"', '')
    s = s.replace('href="../', 'href="../../').replace('src="../', 'src="../../')
    s = s.replace('</head>', '<script type="application/ld+json">' + json.dumps(crumbs) + '</script>\n</head>', 1)
    i, j = s.find('<main'), s.find('</main>')
    s = s[:i] + '<main id="main">\n' + '\n'.join(body) + '\n' + s[j:]
    os.makedirs(f'routes/{slug}', exist_ok=True)
    open(f'routes/{slug}/index.html', 'w').write(s)
    return h1, desc


made = [(r, page(*r)) for r in ROUTES]

# hub page
s = tpl.replace(' aria-current="page"', '')
title = 'Paramedic routes between countries'
desc = 'Step-by-step guides for paramedics moving between the UK, Ireland, Australia, New Zealand, Canada and the US: registration, visas, costs and jobs.'
s = re.sub(r'<title>.*?</title>', f'<title>{title} | Paramedic Pathways</title>', s)
s = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + desc, s)
s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + title, s)
s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + desc, s)
s = s.replace(SITE + 'about/', SITE + 'routes/')
items = ''.join(f'<li><a href="{r[0]}/index.html">{h1}</a><br><span class="muted">{html.escape(d[:150])}…</span></li>' for r, (h1, d) in made)
i, j = s.find('<main'), s.find('</main>')
s = s[:i] + ('<main id="main">\n<section class="page-head"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="../index.html">Home</a><span aria-hidden="true">/</span><span aria-current="page">Routes</span></nav>'
             '<div class="sec-head"><h1>Routes between countries</h1><p>Pick the move you are planning. Each guide covers registration, the right to work, official fees and waiting times, and links to current jobs.</p></div></div></section>'
             f'<section class="sec" style="padding-top:28px"><div class="wrap prose"><ul class="routelist">{items}</ul><p>Moving somewhere else? Use the <a href="../index.html">route picker</a> on the home page or the <a href="../compare/index.html">comparison</a>.</p></div></section>\n') + s[j:]
os.makedirs('routes', exist_ok=True)
open('routes/index.html', 'w').write(s)
print('built', len(made), 'route pages')
