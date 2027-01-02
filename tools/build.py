#!/usr/bin/env python3
"""Builds the parts of the Checkerz site that are made from lists.

Run from the repo folder:  python3 tools/build.py
It also runs by itself on GitHub whenever a list below changes.

Made from:                         Makes:
  academy/index.html (LESSONS)       academy/<lesson>/index.html, academy/all/index.html
  data/lesson-notes.txt              the written steps on each lesson page
  data/videos.json                   each video's upload time and length in seconds, for Google
  data/products.json                 demo/index.html
  data/fixes.json                    fix/index.html
  tools/calcs.py                     calculators/index.html and a page for each calculator
  everything                         sitemap.xml, robots.txt, 404.html
It also puts the shared menu, previews and offer panels into the hand-made pages, between cz: markers.
Don't edit the made pages by hand. Change the list, then run this.
"""
import datetime, html, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calcs import CALCS

SITE = 'https://checkerzshop.github.io'   # change this one line if the site gets its own address
SHOP = 'https://shop.checkerz.co.uk'
SIGNUP = SHOP + '#content-section-oWVRMJO4WA'
CHECKER = 'https://shop.checkerz.co.uk/b/yDiG2'
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
TODAY = datetime.date.today().isoformat()
esc = lambda s: html.escape(str(s), quote=True)
read = lambda p: open(p, encoding='utf8').read()


def write(path, text):
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    if not os.path.exists(path) or read(path) != text:
        open(path, 'w', encoding='utf8').write(text)
        print('wrote', path)


MENU = [('/', 'Money Pulse'), ('/calculators/', 'Calculators'), ('/academy/', 'Excel Academy'), ('/fix/', 'Fix of the day'), ('/this-or-that/', 'This or That'),
        ('/demo/', 'Live demos'), (CHECKER, 'Free Checker'), (SHOP, 'Shop')]


def menu(here):
    links = ''.join(f'<a href="{u}"{" aria-current=page" if u == here else ""}>{t}</a>' for u, t in MENU)
    return f'<div class="cz-menu" role="navigation" aria-label="Checkerz pages"><div>{links}</div></div>'


OFFER = f'''<aside class="cz-offer" aria-label="Free from Checkerz"><div><b>Free: Pay Yourself &amp; Making Tax Digital Checker</b><p>Two quick answers in Excel: how to pay yourself, and whether Making Tax Digital affects you.</p><a href="{CHECKER}">Get it free</a></div><div><b>Tax dates and new tools, by email</b><p>Leave your email in the shop and we'll send the odd reminder. You can stop at any time.</p><a href="{SIGNUP}">Join the list</a></div></aside>'''


def previews(title, text, url, image, w=1200, h=630, icon=True):
    ic = '<link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" href="/assets/icon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/assets/icon-180.png">\n' if icon else ''
    return ic + f'''<meta property="og:type" content="website"><meta property="og:site_name" content="Checkerz"><meta property="og:locale" content="en_GB">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(text)}"><meta property="og:url" content="{SITE}{url}">
<meta property="og:image" content="{SITE}{image}"><meta property="og:image:width" content="{w}"><meta property="og:image:height" content="{h}"><meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/assets/site.css"><script src="/assets/site.js" defer></script>'''


LOGO = '<svg width="30" height="30" viewBox="0 0 100 100" aria-hidden="true"><defs><linearGradient id="g1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f3d98b"/><stop offset=".55" stop-color="#d4af37"/><stop offset="1" stop-color="#a8781f"/></linearGradient></defs><circle cx="50" cy="50" r="46" fill="#0a0a0b" stroke="url(#g1)" stroke-width="2.5"/><circle cx="50" cy="50" r="40" fill="none" stroke="url(#g1)"/><path d="M66 33A22 22 0 1 0 66 67" fill="none" stroke="url(#g1)" stroke-width="8" stroke-linecap="round"/><rect x="63" y="45" width="10" height="10" transform="rotate(45 68 50)" fill="url(#g1)"/></svg>'
TRI = '<i><svg width="26" height="28" viewBox="0 0 20 22" aria-hidden="true"><path d="M2 1l17 10L2 21z" fill="#111"/></svg></i>'
FINE = "Shown in Microsoft 365. All names and figures in the lessons are made-up examples. Emma's voice is AI-generated. Microsoft and Excel are trademarks of Microsoft. Checkerz isn't connected with Microsoft."


def page(url, title, text, body, image='/assets/og/checkerz.jpg', w=1200, h=630, here='', home='/', label='', head='', noindex=False):
    robots = '<meta name="robots" content="noindex">\n' if noindex else f'<link rel="canonical" href="{SITE}{url}">\n'
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(text)}">
{robots}{previews(title, text, url, image, w, h)}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Montserrat:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/page.css">
{head}</head>
<body>
{menu(here)}
<div class="top"><div class="wrap"><a class="brand" href="{home}">{LOGO}<b>Checkerz</b><span>{esc(label)}</span></a><a class="shop" href="{SHOP}">Shop</a></div></div>
<main class="wrap">
{body}
</main>
</body>
</html>
'''


# ---------- lessons ----------
src = read('academy/index.html')


def js_list(name):
    block = re.search(r'const ' + name + r'=\[\n(.*?)\n\];', src, re.S).group(1)
    return json.loads('[' + re.sub(r',\s*$', '', block) + ']')


COURSES = js_list('COURSES')
now = datetime.datetime.now(datetime.timezone.utc)


def is_live(l):
    if not l.get('yt'):
        return False
    if l.get('from'):
        t = datetime.datetime.fromisoformat(l['from'].replace('Z', '+00:00'))
        return (t if t.tzinfo else t.replace(tzinfo=datetime.timezone.utc)) <= now
    return True


LESSONS = [l for l in js_list('LESSONS') if is_live(l)]
NOTES = {}
for line in read('data/lesson-notes.txt').splitlines():
    if line and not line.startswith('#'):
        k, answer, steps, tip = line.split(' § ')
        NOTES[k] = (answer, steps.split(' // '), tip)
VIDEOS = json.loads(read('data/videos.json'))
code = lambda s: re.sub(r'`([^`]+)`', r'<code>\1</code>', esc(s))
# Titles set by hand, where Google shows what people really type
SEARCH = {'circular': 'How to find a circular reference in Excel and fix it', 'hyperlink': 'How to hyperlink in Excel: Add a link to a cell', 'recover': 'How to recover an unsaved Excel file'}
VAGUE = {'One short formula', 'A quick recap', 'Start here', 'Your first list', 'Dates that fill themselves in', 'Error checking', 'Linked sheets'}


def heading(l):
    return l['title'] if 'Excel' in l['title'] else l['title'] + ' in Excel'


def needs(l):
    n = l.get('needs')
    return '' if not n else ' · Excel 365 only' if n == '365' else f' · Excel {n} or later'


def steps_html(k):
    a, st, tip = NOTES[k]
    return '<ol class="steps">' + ''.join(f'<li>{code(s)}</li>' for s in st) + '</ol>', f'<p class="tip"><b>Tip:</b> {code(tip)}</p>'


def formula_html(l):
    return f'<h2>The formula</h2><div class="fx"><code>{esc(l["formula"])}</code><button type="button" id="copy">Copy</button></div>' if l.get('formula') else ''


def embed(l):
    return f'<div class="play" data-watch="{esc(l["id"])}"><iframe src="https://www.youtube-nocookie.com/embed/{esc(l["yt"])}?rel=0" title="{esc(l["title"])}" loading="lazy" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe></div>'


def player(l, depth='../img/'):
    return f'<div class="play" data-yt="{esc(l["yt"])}" data-id="{esc(l["id"])}" data-title="{esc(l["title"])}"><button type="button" aria-label="Play the video: {esc(l["title"])}"><img src="{depth}{l["id"]}.jpg" alt="" width="800" height="450">{TRI}</button></div>'


urls = ['/', '/academy/', '/academy/all/', '/academy/sage-dashboard/', '/this-or-that/', '/fix/', '/demo/', '/follow/', '/calculators/']
HELP = {'prices': ('Pricing &amp; Profit Calculator', 'Bp6RI'), 'run': ('Cash Flow Forecast', 'qBaPI'), 'build': ('Business Budget', 'bVoJe'), 'dates': ('Rota &amp; Extra Hours Planner', '637H2')}
missing = []
for c in COURSES:
    group = [l for l in LESSONS if l['course'] == c['id']]
    for i, l in enumerate(group):
        k, url = l['id'], f'/academy/{l["id"]}/'
        n = NOTES.get(k)
        if not n:
            missing.append(k)
        answer = n[0] if n else f'A short video lesson: {l["title"].lower()}.'
        plain = answer.replace('`', '')
        topic = '' if l['topic'] in VAGUE or l['topic'].lower() in l['title'].lower() else ': ' + l['topic']
        # Lead with the words people search for, e.g. "VLOOKUP in Excel: Find any price in a list"
        title = f'{l["topic"]} in Excel: {l["title"]} | Checkerz' if topic and 'Excel' not in l['title'] and 'Excel' not in l['topic'] else f'{heading(l)}{topic} | Checkerz'
        if k in SEARCH:
            title = f'{SEARCH[k]} | Checkerz'
        near = [x for x in group[max(0, i - 2):i + 4] if x is not l][:4]
        st, tip = steps_html(k) if n else ('', '')
        ld = {'@context': 'https://schema.org', '@graph': [
            {'@type': 'BreadcrumbList', 'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': 'Excel Academy', 'item': SITE + '/academy/'},
                {'@type': 'ListItem', 'position': 2, 'name': 'All lessons', 'item': SITE + '/academy/all/'},
                {'@type': 'ListItem', 'position': 3, 'name': l['title'], 'item': SITE + url}]},
            {'@type': 'LearningResource', 'name': heading(l), 'description': plain, 'url': SITE + url, 'image': f'{SITE}/academy/img/{k}.jpg', 'inLanguage': 'en-GB', 'isAccessibleForFree': True, 'learningResourceType': 'Lesson', 'provider': {'@type': 'Organization', 'name': 'Checkerz', 'url': SITE + '/'}}]}
        if k in VIDEOS:
            when, secs = VIDEOS[k]
            ld['@graph'].append({'@type': 'VideoObject', 'name': heading(l), 'description': plain, 'thumbnailUrl': [f'{SITE}/academy/img/{k}.jpg'], 'uploadDate': when, 'duration': f'PT{secs // 60}M{secs % 60}S', 'embedUrl': f'https://www.youtube-nocookie.com/embed/{l["yt"]}', 'url': SITE + url, 'inLanguage': 'en-GB'})
        head = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('<', '\\u003c') + '</script>\n'
        h = HELP.get(c['id'])
        done = f'<p>Rather have it ready-made? The <a href="https://shop.checkerz.co.uk/b/{h[1]}">{h[0]}</a> does the sums for you.</p>' if h else ''
        go = f'<a class="btn go" href="../{group[i + 1]["id"]}/">Next: {esc(group[i + 1]["title"])}</a>' if i + 1 < len(group) else '<a class="btn go" href="../">Choose another topic</a>'
        related = ('<h2>More like this</h2><ul class="list">' + ''.join(f'<li><a href="../{x["id"]}/">{esc(x["title"])}<small>{esc(x["topic"])}</small></a></li>' for x in near) + '</ul>') if near else ''
        body = f'''<p class="crumb"><a href="../">Excel Academy</a> › <a href="../#topic-{c["id"]}">{esc(c["title"])}</a></p>
<article class="les"><h1>{esc(heading(l))}</h1>
<p class="lead">{code(answer)}</p>
{embed(l)}
<p class="meta">{esc(l["topic"])} · {esc(l["len"])} video · free{esc(needs(l))}</p>
{formula_html(l)}
{'<h2>Step by step</h2>' + st + tip if n else ''}
{done}
<div class="act">{go}<a class="btn" href="https://www.youtube.com/@checkerzshop?sub_confirmation=1">Subscribe for a free fix every day</a></div>
{related}</article>
<div style="height:34px"></div>
{OFFER}
<p class="fine">{esc(FINE)}</p>'''
        write(f'academy/{k}/index.html', page(url, title, plain, body, f'/academy/img/{k}.jpg', 800, 450, '', '/academy/', 'Excel Academy', head))
        urls.append(url)

live = [c for c in COURSES if any(l['course'] == c['id'] for l in LESSONS)]
body = f'''<p class="crumb"><a href="../">Excel Academy</a></p><h1>All {len(LESSONS)} free Excel lessons</h1>
<p class="lead">Every lesson on one page, with a short video and written steps for each.</p>
<div class="jump">{''.join(f'<a href="#{c["id"]}">{esc(c["title"])}</a>' for c in live)}</div>
''' + ''.join(f'<section><h2 id="{c["id"]}">{esc(c["title"])}</h2><ul class="list">' + ''.join(f'<li><a href="../{l["id"]}/">{esc(l["title"])}<small>{esc(l["topic"])}</small></a></li>' for l in LESSONS if l['course'] == c['id']) + '</ul></section>\n' for c in live) + '<div style="height:40px"></div>' + OFFER + f'<p class="fine">{esc(FINE)}</p>'
write('academy/all/index.html', page('/academy/all/', f'All {len(LESSONS)} free Excel lessons | Checkerz', 'Every free Checkerz Excel lesson in one list: totals, VAT, dates, charts, lookups, fixes and more. Each has a short video and written steps.', body, '/assets/og/academy.jpg', here='', home='/academy/', label='Excel Academy'))

# ---------- calculators ----------
CHEAD = '<link rel="stylesheet" href="/assets/calc.css">\n'
JOIN = f'''<aside class="cz-offer" aria-label="Free from Checkerz"><div><b>Want the next free tool?</b><p>Leave your email in the shop and we'll send new free tools and tax dates. It's optional, and you can stop at any time.</p><a href="{SIGNUP}">Join the list</a></div><div><b>Free: Pay Yourself &amp; Making Tax Digital Checker</b><p>Two quick answers in Excel: how to pay yourself, and whether Making Tax Digital affects you.</p><a href="{CHECKER}">Get it free</a></div></aside>'''
for c in CALCS:
    url = f'/calculators/{c["id"]}/'
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Free calculators', 'item': SITE + '/calculators/'}, {'@type': 'ListItem', 'position': 2, 'name': c['name'], 'item': SITE + url}]},
        {'@type': 'WebApplication', 'name': c['name'], 'description': c['text'], 'url': SITE + url, 'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Any', 'inLanguage': 'en-GB', 'isAccessibleForFree': True, 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'GBP'}, 'publisher': {'@type': 'Organization', 'name': 'Checkerz', 'url': SITE + '/'}}]}
    head = CHEAD + '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('<', '\\u003c') + '</script>\n<script src="/assets/calc.js" defer></script>\n'
    n = c['next']
    others = ''.join(f'<li><a href="../{x["id"]}/">{esc(x["name"])}<small>{esc(x["card"])}</small></a></li>' for x in CALCS if x is not c)
    body = f'''<div class="cx"><p class="crumb"><a href="../">Free calculators</a></p><h1>{c["h1"]}</h1>
<p class="lead">{c["lead"]}</p>
<div class="calc"><form data-calc="{c["calc"]}">{c["form"]}</form>
<div class="ans" aria-live="polite"><p class="k" id="k"></p><p class="big" id="big"></p><div id="pic"></div><ul id="rows"></ul><p class="k" id="note"></p></div></div>
<p class="fine" style="margin:0">Nothing you type leaves your device. <noscript>This calculator needs JavaScript switched on.</noscript></p>
<div class="next"><div><h2>{n[0]}</h2><p>{n[1]}</p></div><a class="btn go" href="{SHOP}/b/{n[2]}">{n[3]}</a></div>
<article class="les">{c["body"]}
<h2>Where the rules come from</h2><p>{" · ".join(f'<a href="{u}">{esc(t)}</a>' for t, u in c["src"])}. Checked on 2 January 2027.</p></article>
<h2>More free calculators</h2><ul class="list">{others}</ul></div>
<div style="height:34px"></div>
{JOIN}
<p class="fine">{c["fine"]}</p>'''
    write(f'calculators/{c["id"]}/index.html', page(url, c['title'], c['text'], body, here='/calculators/', home='/calculators/', label='Free calculators', head=head))
    urls.append(url)
body = f'''<div class="cx"><div style="height:30px"></div><h1>Free UK business calculators</h1>
<p class="lead">Quick answers for small businesses, landlords and employers. No sign-up, and nothing you type leaves your device.</p>
<div class="tiles">{''.join(f'<a href="{c["id"]}/"><h2>{esc(c["name"])}</h2><p>{esc(c["card"])}</p></a>' for c in CALCS)}</div></div>
<div style="height:40px"></div>{JOIN}<p class="fine">General information, not tax, legal or financial advice.</p>'''
write('calculators/index.html', page('/calculators/', 'Free UK Business Calculators: Holiday, Profit Margin, MTD | Checkerz', 'Free UK calculators for small businesses: holiday entitlement, profit margin and markup, and a Making Tax Digital threshold checker. No sign-up needed.', body, here='/calculators/', label='Free calculators', head=CHEAD))

# ---------- demo gallery ----------
PRODUCTS = [p for p in json.loads(read('data/products.json')) if p.get('from', '') <= TODAY and not (p.get('until') and p['until'] <= TODAY)]
groups = list(dict.fromkeys(p['group'] for p in PRODUCTS))
groups.sort(key=lambda g: g != 'Free')


def card(p):
    price = f'£{p["price"]:.2f}' if p['price'] else 'Free'
    pic = f'thumbs/{p["demo"]}.webp' if os.path.exists(f'demo/thumbs/{p["demo"]}.webp') else f'{p["demo"]}/1.webp'
    return f'<div class="card"><a href="{p["demo"]}/"><img src="{pic}" alt="" width="640" height="400" loading="lazy"><h3>{esc(p["name"])}</h3><p>{esc(p["text"])}</p></a><div class="buy"><a href="{p["demo"]}/" aria-label="Try the {esc(p["name"])} demo">Try the demo</a><a href="https://shop.checkerz.co.uk/b/{p["payhip"]}" aria-label="{esc(p["name"])}: {price} in the shop">{price}</a></div></div>'


slug = lambda g: re.sub(r'[^a-z]+', '-', g.lower())
body = f'''<div style="height:30px"></div><h1>Look inside before you buy</h1>
<p class="lead">Flick through a finished example of each Checkerz workbook. The people and figures are made up, and there's nothing to download.</p>
<div class="jump">{''.join(f'<a href="#{slug(g)}">{esc(g)}</a>' for g in groups)}</div>
''' + ''.join(f'<section><h2 id="{slug(g)}">{esc(g)}</h2><div class="cards">{"".join(card(p) for p in PRODUCTS if p["group"] == g)}</div></section>\n' for g in groups) + '<div style="height:40px"></div>' + OFFER + '<p class="fine">Paid workbooks are on sale from 1 January 2027. One-off price, no subscription.</p>'
write('demo/index.html', page('/demo/', 'Live demos: look inside every Checkerz workbook', 'Flick through finished examples of Checkerz Excel workbooks for sole traders, landlords, directors, employers, charities and executors.', body, '/assets/og/demo.jpg', here='/demo/', label='Live demos', head='<meta name="robots" content="noimageindex">\n'))
urls += [f'/demo/{p["demo"]}/' for p in PRODUCTS]

# ---------- fix of the day ----------
F = json.loads(read('data/fixes.json'))
BY = {l['id']: l for l in LESSONS}
order = [i for i in F['rotation'] if i in BY and i in NOTES]
fixes = {i: {'t': heading(BY[i]), 'a': code(NOTES[i][0]), 'yt': BY[i]['yt'], 'n': BY[i]['title'], 'f': BY[i].get('formula', ''), 's': [code(s) for s in NOTES[i][1]], 'tip': code(NOTES[i][2])} for i in order + [v for v in F['pinned'].values() if v in BY and v in NOTES]}
first = BY[order[0]]
st, tip = steps_html(order[0])
data = json.dumps({'start': F['start'], 'order': order, 'pinned': F['pinned'], 'fixes': fixes}, ensure_ascii=False).replace('<', '\\u003c')
body = f'''<p class="crumb" id="day">Free Excel fix of the day</p>
<article class="les"><h1 id="t">{esc(heading(first))}</h1><p class="lead" id="a">{code(NOTES[order[0]][0])}</p>
{player(first, '/academy/img/')}
<div id="fw"{'' if first.get('formula') else ' hidden'}><h2>The formula</h2><div class="fx"><code>{esc(first.get('formula', ''))}</code><button type="button" id="copy">Copy</button></div></div>
<h2>Step by step</h2><div id="s">{st}</div><div id="tip">{tip}</div>
<div class="act"><a class="btn go" href="/follow/">Follow for a new fix every day</a><a class="btn" id="prev" href="#">See yesterday's fix</a><a class="btn" href="/academy/">All free lessons</a></div></article>
{OFFER}
<p class="fine">{esc(FINE)}</p>
<script type="application/json" id="fixes">{data}</script>
<script>
{{
const D = JSON.parse(document.getElementById('fixes').textContent), $ = (i) => document.getElementById(i);
const pad = (n) => String(n).padStart(2, '0'), key = (d) => d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate());
const back = new URLSearchParams(location.search).get('day') === 'yesterday' ? 1 : 0;
const n = new Date(), day = new Date(n.getFullYear(), n.getMonth(), n.getDate() - back);
const [y, m, d] = D.start.split('-').map(Number);
const gap = Math.round((Date.UTC(day.getFullYear(), day.getMonth(), day.getDate()) - Date.UTC(y, m - 1, d)) / 864e5);
const pin = D.pinned[key(day)], id = pin && D.fixes[pin] ? pin : D.order[((gap % D.order.length) + D.order.length) % D.order.length], f = D.fixes[id];
$('day').textContent = (back ? "Yesterday's" : "Today's") + ' free Excel fix · ' + day.toLocaleDateString('en-GB', {{ weekday: 'long', day: 'numeric', month: 'long' }});
$('t').textContent = f.t; $('a').innerHTML = f.a;
const p = document.querySelector('.play'); p.dataset.yt = f.yt; p.dataset.id = id; p.dataset.title = f.n;
p.querySelector('button').setAttribute('aria-label', 'Play the video: ' + f.n); p.querySelector('img').src = '/academy/img/' + id + '.jpg';
$('fw').hidden = !f.f; document.querySelector('.fx code').textContent = f.f;
$('s').innerHTML = '<ol class="steps">' + f.s.map((x) => '<li>' + x + '</li>').join('') + '</ol>';
$('tip').innerHTML = '<p class="tip"><b>Tip:</b> ' + f.tip + '</p>';
$('prev').href = back ? '/fix/' : '/fix/?day=yesterday'; $('prev').textContent = back ? "See today's fix" : "See yesterday's fix";
}}
</script>'''
write('fix/index.html', page('/fix/', 'Excel fix of the day: one free fix, every day | Checkerz', 'One free Excel fix every day, with a one-minute video and plain-English steps.', body, '/assets/og/fix.jpg', here='/fix/', label='Fix of the day'))

# ---------- error page, sitemap, robots ----------
body = f'''<div style="height:50px"></div><h1>That page isn't here</h1><p class="lead">The link may be old, or there's a small typing slip in the address. Try one of these instead.</p>
<div class="act"><a class="btn go" href="/academy/">Free Excel lessons</a><a class="btn" href="/fix/">Fix of the day</a><a class="btn" href="/">Money Pulse</a><a class="btn" href="/demo/">Live demos</a><a class="btn" href="{SHOP}">Shop</a></div>{OFFER}'''
write('404.html', page('/404.html', 'Page not found | Checkerz', 'That page is not here. Try the free Excel lessons, Money Pulse or the shop.', body, noindex=True))
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{SITE}{u}</loc></url>\n' for u in dict.fromkeys(urls)) + '</urlset>\n')
write('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')


# ---------- shared parts in the hand-made pages ----------
def put(s, name, inner, where):
    """Fill the cz:<name> markers, adding them the first time."""
    a, b = f'<!--cz:{name}-->', f'<!--/cz:{name}-->'
    if a in s:
        return re.sub(re.escape(a) + '.*?' + re.escape(b), lambda m: a + inner + b, s, count=1, flags=re.S)
    return where(s, a + inner + b)


def before(tag, last=False):
    def f(s, x):
        i = s.rfind(tag) if last else s.find(tag)
        if i < 0:
            sys.exit(f'Could not find {tag}')
        return s[:i] + x + '\n' + s[i:]
    return f


def after(tag):
    def f(s, x):
        i = s.find(tag)
        if i < 0:
            sys.exit(f'Could not find {tag}')
        return s[:i + len(tag)] + '\n' + x + s[i + len(tag):]
    return f


hand = [('index.html', '/', '/assets/og/money-pulse.jpg', before('<footer class="band">')),
        ('academy/index.html', '/academy/', '/assets/og/academy.jpg', before('<p class="soc">')),
        ('academy/sage-dashboard/index.html', '/academy/sage-dashboard/', '/assets/og/academy.jpg', None),
        ('this-or-that/index.html', '/this-or-that/', '/assets/og/this-or-that.jpg', before('<p class="fine"'))]
hand += [(f'demo/{p["demo"]}/index.html', f'/demo/{p["demo"]}/', '/assets/og/demo.jpg', None) for p in json.loads(read('data/products.json'))]
for path, url, image, offer in hand:
    s = read(path)
    title = html.unescape(re.search(r'<title>(.*?)</title>', s, re.S).group(1))
    text = html.unescape(re.search(r'<meta name="description" content="(.*?)">', s, re.S).group(1))
    s = put(s, 'head', previews(title, text, url, image), before('</head>'))
    s = put(s, 'menu', menu('/demo/' if url.startswith('/demo/') else url), after('<body>'))
    if offer:
        s = put(s, 'offer', OFFER, offer)
    write(path, s)
print(f'{len(LESSONS)} lessons, {len(PRODUCTS)} demos, {len(order)} fixes.')
late = [l['id'] for l in LESSONS if l['id'] not in VIDEOS]
if late:
    print('No video details yet for:', ', '.join(late), '(add upload time and seconds to data/videos.json)')
if missing:
    print('No written steps yet for:', ', '.join(missing), '(add a line to data/lesson-notes.txt)')
