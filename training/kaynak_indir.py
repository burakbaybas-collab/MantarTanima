"""Kullanıcının önerdiği web kaynaklarını (robots.txt'e uyarak, saniyede ~1 istek) indirip metne çevirir.
- Pacific Northwest Key Council anahtarları (svims.ca/council)
- MykoWeb Kaliforniya anahtarları ve uygulamadaki türlerin tür sayfaları (mykoweb.com/CAF)
- MycoKey cins tanımları (mycokey.com/MycoKeySolidState)
Çıktı: kaynak_web/<site>/*.txt ve kaynak_web/liste.tsv (dosya, url)"""
import csv, os, re, subprocess, sys, time, urllib.robotparser
from urllib.parse import urljoin, urlparse
import requests
from bs4 import BeautifulSoup

UA = "FungiLensBot/1.0 (mushroom identification app, source reading; github.com/burakbaybas-collab/MantarTanima)"
S = requests.Session()
S.headers["User-Agent"] = UA
OUT = "kaynak_web"
ROB = {}
_last = [0.0]
LISTE = []


def izinli(url):
    h = urlparse(url)
    base = f"{h.scheme}://{h.netloc}"
    if base not in ROB:
        rp = urllib.robotparser.RobotFileParser()
        try:
            r = S.get(base + "/robots.txt", timeout=30)
            rp.parse(r.text.splitlines() if r.status_code == 200 else [])
        except requests.RequestException:
            rp.parse([])
        ROB[base] = rp
    return ROB[base].can_fetch(UA, url)


def al(url):
    if not izinli(url):
        print("robots.txt izin vermiyor:", url, flush=True)
        return None
    w = 1.2 - (time.time() - _last[0])
    if w > 0:
        time.sleep(w)
    for i in range(3):
        try:
            r = S.get(url, timeout=60)
            _last[0] = time.time()
            if r.status_code == 200:
                return r
            print(r.status_code, url, flush=True)
            return None
        except requests.RequestException as e:
            print("hata", e, url, flush=True)
            time.sleep(5 * (i + 1))
    return None


def kaydet(site, ad, url, r):
    d = os.path.join(OUT, site)
    os.makedirs(d, exist_ok=True)
    ad = re.sub(r"[^A-Za-z0-9_.-]+", "_", ad)[:120]
    ct = r.headers.get("content-type", "")
    p = os.path.join(d, ad + ".txt")
    if url.lower().endswith(".pdf") or "pdf" in ct:
        tmp = os.path.join(d, ad + ".pdf")
        open(tmp, "wb").write(r.content)
        subprocess.run(["pdftotext", "-layout", tmp, p])
        os.remove(tmp)
    else:
        soup = BeautifulSoup(r.content, "html.parser")
        for x in soup(["script", "style"]):
            x.decompose()
        open(p, "w", encoding="utf-8").write(soup.get_text("\n"))
    LISTE.append((p, url))


def linkler(r, url, kosul):
    soup = BeautifulSoup(r.content, "html.parser")
    out = []
    for a in soup.find_all("a", href=True):
        u = urljoin(url, a["href"]).split("#")[0]
        if kosul(u) and u not in out:
            out.append(u)
    return out


def pnw():
    url = "https://www.svims.ca/council/keys.htm"
    r = al(url)
    if not r:
        return
    kaydet("pnw", "keys", url, r)
    for u in linkler(r, url, lambda u: "svims.ca/council/" in u and re.search(r"\.(htm|html|pdf)$", u, re.I) and "photo" not in u.lower()):
        rr = al(u)
        if rr:
            kaydet("pnw", os.path.basename(urlparse(u).path), u, rr)


def mykoweb(adlar):
    url = "https://mykoweb.com/CAF/keys/index.html"
    r = al(url)
    if r:
        kaydet("mykoweb", "keys_index", url, r)
        for u in linkler(r, url, lambda u: "mykoweb.com/CAF/keys/" in u and re.search(r"\.(htm|html|pdf)$", u, re.I)):
            rr = al(u)
            if rr:
                kaydet("mykoweb", "key_" + os.path.basename(urlparse(u).path), u, rr)
    # tür sayfaları: yalnızca uygulamadaki/E-11 türleri (dosya adı tür adıyla eşleşen)
    for idx in ("https://mykoweb.com/CAF/species_index.html", "https://mykoweb.com/CAF/species/index.html"):
        r = al(idx)
        if not r:
            continue
        for u in linkler(r, idx, lambda u: "mykoweb.com/CAF/species/" in u and u.lower().endswith(".html")):
            stem = os.path.basename(urlparse(u).path)[:-5].lower()
            if stem in adlar:
                rr = al(u)
                if rr:
                    kaydet("mykoweb", "sp_" + stem, u, rr)
        break


def mycokey():
    url = "https://www.mycokey.com/MycoKeySolidState/GenusList.html"
    r = al(url)
    if not r:
        return
    harf = linkler(r, url, lambda u: "MycoKeySolidState" in u and u.lower().endswith(".html") and u != url)
    gor = set()
    for h in harf:
        rh = al(h)
        if not rh:
            continue
        for u in linkler(rh, h, lambda u: "MycoKeySolidState" in u and u.lower().endswith(".html")):
            if u in gor or u in harf or u == url:
                continue
            gor.add(u)
            rr = al(u)
            if rr:
                kaydet("mycokey", os.path.basename(urlparse(u).path)[:-5], u, rr)


if __name__ == "__main__":
    sp = list(csv.DictReader(open("app/src/main/assets/species.tsv", encoding="utf-8"), delimiter="\t"))
    adlar = {r["taxon"].lower().replace(" ", "_") for r in sp} | {r["id"] for r in sp}
    hangi = sys.argv[1:] or ["pnw", "mykoweb", "mycokey"]
    if "pnw" in hangi:
        pnw()
    if "mykoweb" in hangi:
        mykoweb(adlar)
    if "mycokey" in hangi:
        mycokey()
    with open(os.path.join(OUT, "liste.tsv"), "a", encoding="utf-8") as f:
        for p, u in LISTE:
            f.write(f"{p}\t{u}\n")
    print(len(LISTE), "sayfa kaydedildi")
