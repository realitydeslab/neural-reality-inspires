#!/usr/bin/env python3
"""Tell IndexNow search engines (Bing, Yandex, Seznam, Naver, ...) about every URL in the live sitemap.

Usage (after publishing): python3 tools/indexnow.py [https://neural.reality.design]
Python stdlib only. The key file <KEY>.txt sits at the site root.
"""
import json
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from urllib.parse import urlparse

KEY = "3270cca7e9ed6df965bbdca2cbdec689"
site = (sys.argv[1] if len(sys.argv) > 1 else "https://neural.reality.design").rstrip("/")
host = urlparse(site).netloc
ua = {"User-Agent": "indexnow-submit/1.0"}
with urllib.request.urlopen(urllib.request.Request(site + "/sitemap.xml", headers=ua), timeout=30) as r:
    urls = [e.text.strip() for e in ET.fromstring(r.read()).iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
body = json.dumps({"host": host, "key": KEY, "keyLocation": f"https://{host}/{KEY}.txt", "urlList": urls}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, method="POST",
                             headers={**ua, "Content-Type": "application/json; charset=utf-8"})
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        status = r.status
except urllib.error.HTTPError as e:
    status = e.code
print(f"IndexNow: HTTP {status}, {len(urls)} URL(s) sent")
sys.exit(0 if status in (200, 202) else 1)
