#!/usr/bin/env python3
"""Weekly health check. Looks for broken links, old news, and prices that don't match data/products.json.

python3 tools/check.py          checks the files only
python3 tools/check.py --web    also checks the shop pages and news links
"""
import concurrent.futures, datetime, glob, html, json, os, re, sys, urllib.error, urllib.parse, urllib.request

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SITE = 'https://checkerzshop.github.io'
problems, unsure = [], []
read = lambda p: open(p, encoding='utf8').read()
products, news = json.loads(read('data/products.json')), json.loads(read('data/news.json'))
pages = [p for p in glob.glob('**/*.html', recursive=True) if not p.startswith('watch/')]

for p in pages:
    text = re.sub(r'<script(?![^>]*\bsrc=)[^>]*>.*?</script>', '', read(p), flags=re.S)
    for link in re.findall(r'\b(?:href|src)="([^"]+)"', text):
        link = html.unescape(link)
        if link.startswith(SITE):
            link = link[len(SITE):] or '/'
        if re.match(r'(https?:|//|mailto:|#|data:|javascript:)', link) or '${' in link:
            continue
        path = urllib.parse.unquote(link.split('#')[0].split('?')[0])
        target = path.lstrip('/') if path.startswith('/') else os.path.normpath(os.path.join(os.path.dirname(p), path))
        if not os.path.exists(os.path.join(target, 'index.html') if (target == '' or os.path.isdir(target)) else target):
            problems.append(f'{p}: broken link to {link}')

for u in re.findall(r'<loc>(.*?)</loc>', read('sitemap.xml')):
    if not os.path.exists(u[len(SITE) + 1:] + 'index.html'):
        problems.append(f'sitemap.xml lists a missing page: {u}')

for p in products:
    s = html.unescape(read(f'demo/{p["demo"]}/index.html'))
    if f'payhip.com/b/{p["payhip"]}' not in s:
        problems.append(f'demo/{p["demo"]}: shop link is not {p["payhip"]}')
    if p['price'] and f'£{p["price"]:.2f}' not in s:
        problems.append(f'demo/{p["demo"]}: price is not £{p["price"]:.2f}')

age = (datetime.date.today() - datetime.date.fromisoformat(news['updated'])).days
if age > 9:
    problems.append(f'Money Pulse news is {age} days old')
if len(news['items']) != 6:
    problems.append(f'Money Pulse has {len(news["items"])} headlines, not 6')

if '--web' in sys.argv:
    def get(url):
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; CheckerzLinkCheck/1.0; +https://checkerzshop.github.io/)'})
        try:
            with urllib.request.urlopen(req, timeout=25) as r:
                return r.status, r.read(3_000_000).decode('utf8', 'replace')
        except urllib.error.HTTPError as e:
            return e.code, ''
        except Exception as e:
            return 0, str(e)

    jobs = {f'https://payhip.com/b/{p["payhip"]}': p for p in products}
    jobs.update({n['url']: None for n in news['items']})
    jobs['https://payhip.com/Checkerz'] = 'shop'
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        for (url, p), (status, text) in zip(jobs.items(), pool.map(get, jobs)):
            if status in (404, 410):
                problems.append(f'Page is gone: {url}')
            elif status != 200:
                unsure.append(f'{url} (answer {status})')
            elif isinstance(p, dict) and p['price'] and f'{p["price"]:.2f}' not in text:
                problems.append(f'Shop price is not £{p["price"]:.2f}: {url}')
            elif p == 'shop' and 'content-section-oWVRMJO4WA' not in text:
                problems.append('The email sign-up section has moved on the shop page. Update SIGNUP in tools/build.py')

for u in unsure:
    print('Could not check:', u)
for x in problems:
    print('PROBLEM:', x)
print('All good.' if not problems else f'{len(problems)} to fix.')
sys.exit(bool(problems))
