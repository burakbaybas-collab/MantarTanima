"""mantarliyasam.com Türkiye mantarları kategorisindeki yazı başlıklarını toplar."""
import re, sys, time, html, requests
S = requests.Session(); S.headers["User-Agent"] = "Mozilla/5.0 (FungiLens tür karşılaştırması)"
base = "https://mantarliyasam.com/category/turkiye-mantarlari/"
n = int(sys.argv[1]) if len(sys.argv) > 1 else 75
seen, out = set(), []
for p in range(1, n + 1):
    url = base if p == 1 else f"{base}page/{p}/"
    for _ in range(3):
        try:
            r = S.get(url, timeout=40)
            if r.status_code in (200, 404):
                break
        except Exception:
            pass
        time.sleep(3)
    if r.status_code != 200:
        print("sayfa", p, r.status_code); break
    links = re.findall(r'<h[23][^>]*class="[^"]*(?:entry-title|post-title)[^"]*"[^>]*>\s*<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', r.text, re.S)
    if not links:
        links = re.findall(r'<a[^>]+href="(https://mantarliyasam\.com/[^"#?]+/)"[^>]*rel="bookmark"[^>]*>(.*?)</a>', r.text, re.S)
    for href, t in links:
        t = html.unescape(re.sub(r"<[^>]+>", "", t)).strip()
        if href in seen: continue
        seen.add(href); out.append((p, t, href))
    print("sayfa", p, len(links), flush=True)
    time.sleep(1)
with open("training/mly_turkiye.tsv", "w", encoding="utf-8") as f:
    f.write("sayfa\tbaslik\tlatince\tturkce\turl\n")
    for p, t, h in out:
        m = re.search(r"\(([A-Z][a-z]+ [a-z\-]+(?: [a-z\.]+ [a-z\-]+)?)\)", t)
        lat = m.group(1) if m else ""
        tr = t[:m.start()].strip(" -–") if m else t
        if not lat:
            m2 = re.search(r"([A-Z][a-z]+ [a-z\-]{3,})", t); lat = m2.group(1) if m2 else ""
        f.write(f"{p}\t{t}\t{lat}\t{tr}\t{h}\n")
print("toplam", len(out))
