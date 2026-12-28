#!/usr/bin/env python3
"""Tells Bing and other search engines which pages exist, using IndexNow (free, no account)."""
import json, os, re, sys, urllib.error, urllib.request

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
KEY = '0780eff0417a7e764c15178117cf0b56'   # not a secret: the same text is in a file on the site, to show the site is ours
urls = re.findall(r'<loc>(.*?)</loc>', open('sitemap.xml', encoding='utf8').read())
site = urls[0].rstrip('/')
body = json.dumps({'host': site.split('//')[1], 'key': KEY, 'keyLocation': f'{site}/{KEY}.txt', 'urlList': urls}).encode()
req = urllib.request.Request('https://api.indexnow.org/indexnow', data=body, headers={'Content-Type': 'application/json; charset=utf-8'})
try:
    with urllib.request.urlopen(req, timeout=60) as r:
        print(f'Sent {len(urls)} pages. Answer: {r.status}')
except urllib.error.HTTPError as e:
    sys.exit(f'Not accepted. Answer: {e.code} {e.read()[:300]}')
