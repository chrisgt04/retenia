#!/usr/bin/env python3
"""Avisa a Bing (y a los buscadores de IndexNow: Bing/Copilot/ChatGPT search, Yandex, Seznam…) de todas las URLs del sitemap.

Uso, después de publicar: python3 scripts/indexnow.py   (o con URLs: python3 scripts/indexnow.py https://retenia.mx/x ...)
La llave vive en /<llave>.txt en la raíz del sitio (IndexNow la verifica ahí).
"""
import json, re, sys, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEY = '5946d969391f140677000afb1c488a6e'
HOST = 'retenia.mx'

urls = sys.argv[1:] or re.findall(r'<loc>([^<]+)</loc>', (ROOT / 'sitemap.xml').read_text())
body = {'host': HOST, 'key': KEY, 'keyLocation': f'https://{HOST}/{KEY}.txt', 'urlList': urls}
req = urllib.request.Request('https://api.indexnow.org/indexnow', data=json.dumps(body).encode(), headers={'Content-Type': 'application/json; charset=utf-8'})
try:
    r = urllib.request.urlopen(req); print('IndexNow:', r.status, len(urls), 'URLs')
except urllib.error.HTTPError as e:
    print('IndexNow error', e.code, e.read().decode()[:200])
