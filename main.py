import time
import json
from collections import deque
from urllib.parse import urljoin, urlparse, urldefrag
import requests
from bs4 import BeautifulSoup

START_URL = "https://www.musashino-u.ac.jp/"
ALLOWED_DOMAIN = urlparse(START_URL).netloc

HEADERS = {"User-Agent": "Mozilla/5.0 (student project)"}
TIMEOUT = 10
SLEEP = 0.5
MAX_PAGES = 200

def normalize(url):
    """# 余分な部分を削除してURLを整える"""
    url, _ = urldefrag(url)
    p = urlparse(url)
    if p.scheme not in ("http", "https"):
        return ""
    return url

visited = set()
queue = deque([START_URL])
result = {}

while queue and len(visited) < MAX_PAGES:
    cur = queue.popleft()
    cur = normalize(cur)
    if not cur or cur in visited:
        continue

    try:
        res = requests.get(cur, headers=HEADERS, timeout=TIMEOUT)
    except Exception as e:
        print("エラー:", cur, type(e).__name__)
        visited.add(cur)
        continue

    if "text/html" not in res.headers.get("Content-Type", ""):
        visited.add(cur)
        continue

    res.encoding = res.apparent_encoding
    soup = BeautifulSoup(res.text, "html.parser")
    title = soup.title.string.strip() if soup.title and soup.title.string else ""
    result[cur] = title

    for a in soup.find_all("a", href=True):
        href = a["href"].strip()
        if href.startswith("mailto:") or href.startswith("tel:"):
            continue
        abs_url = urljoin(cur, href)
        abs_url = normalize(abs_url)
        if abs_url and urlparse(abs_url).netloc == ALLOWED_DOMAIN and abs_url not in visited:
            queue.append(abs_url)

    visited.add(cur)
    time.sleep(SLEEP)

print(json.dumps(result, ensure_ascii=False, indent=2))

with open("sitemap.json", "w", encoding="utf-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=2)