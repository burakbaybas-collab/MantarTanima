"""FungiLens modelini kendi bilgisayarında (Windows, NVIDIA GPU) eğit.

Ne yapar:
  1. GitHub'dan güncel eğitim kodunu, tür listesini ve temizlik listesini (haric.csv) indirir.
  2. temizlik.py'nin indirdiği paketleri (C:\\FungiLens\\veri) klasörlere açar
     ve yeniden indirilen 7 türün yamasını uygular.
  3. Büyük fotoğrafları bir kez 448 piksele küçültür (eğitim hızlanır).
  4. Eğitimi başlatır (384 piksel, RTX 5060 ile ~12-18 saat). Kapanırsa yeniden çalıştırın:
     kaldığı yerden devam eder.
  5. Sonuç: C:\\FungiLens\\egitim\\out_E05\\best_model.pt ve rapor_fungi.md

Çalıştırma (C:\\FungiLens\\sunucu klasöründe):
    venv\\Scripts\\python egit_pc.py --deneme     (yaklaşık 20 dk hız denemesi)
    venv\\Scripts\\python egit_pc.py              (tam eğitim)
"""
import io
import os
import shutil
import subprocess
import sys
import tarfile
import time
import zipfile
from pathlib import Path

import requests

REPO = "burakbaybas-collab/MantarTanima"
ROOT = Path(os.environ.get("FUNGILENS_KOK", r"C:\FungiLens"))
VERI = ROOT / "veri"
WORK = ROOT / "egitim"
CODE = WORK / "kod"
DATA = WORK / "data"
DATA_FT = WORK / "data_ft"
DATA_GBIF = WORK / "data_gbif"
EGITIM = "E-14"
OUT = WORK / "out_E08"
TURLER = "training/turler_E14.txt"     # E-14: E-13b listesi + 103 bitki patojeni mantar (patojen.tsv; uygulamada ayrı bölüm). Önceki not, E-13b: E-13b: E-13 listesinden eski türleri bozan 5 kardeş çıkarıldı (M. fuliginosa, H. carolinense, P. inyoensis, M. elegans, M. korfii). Önceki not, E-13: E-13: E-12 listesi + 164 yeni tür (e13_ids.txt, ≥250 fotoğraf; 14ü E-12 listesinde vardı ama fotoğrafı yetmemişti). Önceki not, E-12: E-12: E-11c listesi + ikinci aşama 244 tür (e11c_ikinci_asama.txt), toplam ~2.438. Önceki not, E-11c: E-11c: E-11 yeni türlerinin seçilmiş ilk yarısı (292): eski türlerle karışmayan ve kendi doğruluğu >=%55 olanlar + zehirliler; kalan 244 tür e11c_ikinci_asama.txt. Önceki not, E-11: E-10c (1.918) + 536 küresel yeni tür (e11_ids.txt içinden iNaturalist fotoğrafı >=150 olanlar; 16 az fotoğraflı tür e11_az_foto.txt). Önceki not, E-10c: E-10 listesinden 12 bitki/liken patojeni çıkarıldı
TEHLIKE_CEZA = 0.5                     # E-08c: zehirli fotoğrafta yenebilir türlere verilen olasılığa ceza
TUR_AGIRLIK = "agaricus_arvensis:2"   # E-11e: arvensis doğruluğu %40, en çok crocodilinus ile karışıyor
TEHLIKE_TURLER = "clitocybe_fragrans,entoloma_sericeum,inocybe_curvipes,paxillus_cuprinus,inocybe_insinuata,scleroderma_bovista"  # regresyonda yenebilir sanılan zehirliler (E-09c: + Inocybe curvipes; E-10: + Paxillus cuprinus -> Suillus viscidus %64; E-10b: + Inocybe insinuata -> Hygrophorus piceae %84, Scleroderma bovista -> Bovista aestivalis %61)
INIT = ("pc-egitim", "best_model.pt")   # E-12: E-11e modelinden; 244 geri eklenen türün son katmanı E-11b modelinden (INIT_EK). Önceki not: E-11e: E-11d modelinden devam (A. crocodilinus temizliği + A. arvensis ağırlığı x2). E-11d: E-11c modelinden (2.194 tür, aynı liste) devam. E-11c: E-11b modelinden (2.438 tür) başlar; listeden çıkan türlerin son katman satırları atılır. Önceki not, E-11b: E-11 modelinden (2.438 tür, 2 tur, %75,3; yavaş sunucu yüzünden yarım kaldı) devam. Önceki not, E-11: E-10c modelinden sıcak başlangıç
INIT_EK = None  # E-13: yeni türlerin son katmanı sınıflandırıcı turunda öğrenilir. Önceki: E-11b (pc-egitim/best_model_2026-12-09T1530.pt)
HEAD_EPOCHS, LR = 1, 2e-5              # E-14: 1 sınıflandırıcı turu (yeni türlerin son katmanı) + 2e-5 ile ince ayar. Önceki not, E-13b: E-13b: E-13 modelinden kısa düzeltme. Önceki not, E-12/E-13: E-12: 1 sınıflandırıcı turu (aktarılan satırlar gövdeye uysun) + 2e-5 ile ince ayar. Önceki not, E-11e/d: E-11d: düşük oranla 2 ek ince ayar turu (eşiklere 0,1-0,3 puan kalmıştı). E-11c: sınıflandırıcı turu gerekmez (tüm türler E-11b'de öğrenildi); 2e-5 ile ince ayar. Önceki not, E-11b: sınıflandırıcı turu E-11'de yapıldı; 3e-5 ile ince ayar sürüyor
TUR_TABLOSU = "training/species_E11.tsv"  # E-10 tablosu + E-11 yeni türler
YENI = "training/yeni_ids_e05.txt"      # Avrupa sınırı yalnız E-05 türlerinde; E-11 küresel türleri bu listede yok (GBIF tüm dünyadan)
FT_SHARE = "0.4"                        # kaynak dengesi (protokol, E-04 değişiklik 1)
FOTOLAR = ROOT / "fotograflar"   # kendi fotoğraflarınız: fotograflar\Amanita virosa\*.jpg

MODEL = "hf-hub:BVRA/tf_efficientnet_b3.in1k_ft_df20_299"
IMG, BATCH, PER_SPECIES, PER_EPOCH, EPOCHS, HOURS = 384, 20, 1000, 400, 4, 4.5  # E-14: 1 sınıflandırıcı + 3 ince ayar turu, 4,5 saat sınırı (E-13 gibi). Önceki not, E-13b: E-13b: 2 ince ayar turu, 3 saat sınırı. Önceki not, E-13: E-13: 1 sınıflandırıcı + 3 ince ayar turu, 4,5 saat sınırı. Önceki not, E-12: E-12: 1 sınıflandırıcı + 3 ince ayar turu; bakiye ~7,5 USD olduğu için süre üst sınırı 4 saat. Önceki not, E-11e: E-11d: 2 tur. E-11c: 3 ince ayar turu. Önceki not, E-11b: 4 ince ayar turu (E-11 yalnız 1 sınıflandırıcı + 1 ince ayar turu yapabildi; ortak türlerde %84,7 -> %81,2)
DENEME = "--deneme" in sys.argv


class ConcatReader(io.RawIOBase):
    def __init__(self, paths):
        self.paths, self.f = list(paths), None

    def readable(self):
        return True

    def readinto(self, b):
        while True:
            if self.f is None:
                if not self.paths:
                    return 0
                self.f = open(self.paths.pop(0), "rb")
            n = self.f.readinto(b)
            if n:
                return n
            self.f.close()
            self.f = None


BASES = {"data": DATA, "data_ft": DATA_FT, "data_gbif": DATA_GBIF}


def extract(fileobj, label):
    """Paketi açar: data/... -> DATA, data_ft/... -> DATA_FT, data_gbif/... -> DATA_GBIF."""
    n, t0 = 0, time.time()
    with tarfile.open(fileobj=fileobj, mode="r|") as tf:
        for m in tf:
            if not m.isfile():
                continue
            parts = m.name.replace("\\", "/").split("/")
            if len(parts) < 3 or parts[0] not in BASES or ".." in parts:
                continue
            base = BASES[parts[0]]
            dst = base.joinpath(*parts[1:])
            dst.parent.mkdir(parents=True, exist_ok=True)
            with tf.extractfile(m) as src, open(dst, "wb") as out:
                shutil.copyfileobj(src, out)
            n += 1
            if n % 5000 == 0:
                print(f"\r  {label}: {n} dosya ({n / (time.time() - t0):.0f}/sn)   ", end="", flush=True)
    print(f"\r  {label}: {n} dosya açıldı                    ", flush=True)


def download(a, dst, tries=6):
    """Sürüm dosyasını indirir; bağlantı koparsa bekleyip yeniden dener (boyut tutana kadar)."""
    for i in range(tries):
        if dst.exists() and dst.stat().st_size == a["size"]:
            return
        try:
            with requests.get(a["browser_download_url"], stream=True, timeout=600) as resp:
                resp.raise_for_status()
                with open(dst, "wb") as f:
                    for chunk in resp.iter_content(1 << 20):
                        f.write(chunk)
        except requests.RequestException as e:
            print(f"  indirme kesildi ({a['name']}, deneme {i + 1}): {e}", flush=True)
            time.sleep(20 * (i + 1))
    if not (dst.exists() and dst.stat().st_size == a["size"]):
        raise SystemExit(f"İndirilemedi: {a['name']}")


def step_code():
    print("== 1) Güncel eğitim kodu indiriliyor ==", flush=True)
    r = requests.get(f"https://github.com/{REPO}/archive/refs/heads/main.zip", timeout=120)
    r.raise_for_status()
    if CODE.exists():
        shutil.rmtree(CODE)
    with zipfile.ZipFile(io.BytesIO(r.content)) as z:
        for info in z.infolist():
            name = info.filename.split("/", 1)[-1]
            if not (name.startswith("training/") or name == "app/src/main/assets/species.tsv"):
                continue
            if name.startswith(("training/data", "training/own/")) and not name.startswith("training/own/"):
                continue
            dst = CODE / name
            if info.is_dir():
                dst.mkdir(parents=True, exist_ok=True)
            else:
                dst.parent.mkdir(parents=True, exist_ok=True)
                dst.write_bytes(z.read(info))
    print("  tamam", flush=True)


def step_data():
    marker = WORK / ".veri_acildi"
    if marker.exists():
        print("== 2) Veri zaten açılmış, atlanıyor ==", flush=True)
    else:
        print("== 2) Eğitim paketleri açılıyor (20-40 dk sürebilir) ==", flush=True)
        for d in (DATA, DATA_FT):
            if d.exists():
                shutil.rmtree(d)
        inat = sorted(VERI.glob("veri-inat-*.tar"), key=lambda p: int(p.stem.split("-")[2]))
        ft = sorted(VERI.glob("veri-ft.tar.part-*"))
        if len(inat) < 12 or not ft:
            raise SystemExit("C:\\FungiLens\\veri içinde paketler eksik; önce temizlik.py'yi çalıştırın.")
        for p in inat:
            with open(p, "rb") as f:
                extract(f, p.name)
        extract(io.BufferedReader(ConcatReader(ft), 1 << 20), "FungiTastic")
        marker.write_text("ok")

    yama_marker = WORK / ".yama_uygulandi"
    r = requests.get(f"https://api.github.com/repos/{REPO}/releases/tags/egitim-verisi", timeout=60)
    r.raise_for_status()
    yama = [a for a in r.json()["assets"] if a["name"].startswith("veri-yama")]
    stamp = ",".join(f'{a["name"]}:{a["updated_at"]}' for a in yama)
    if yama and (not yama_marker.exists() or yama_marker.read_text() != stamp):
        print("  Yama paketi uygulanıyor (yeniden indirilen türler)", flush=True)
        done = set(yama_marker.read_text().split(",")) if yama_marker.exists() else set()
        for a in yama:
            if f'{a["name"]}:{a["updated_at"]}' in done:
                continue  # daha önce uygulanmış paket
            dst = VERI / a["name"]  # büyük yamalar belleğe değil diske indirilir
            download(a, dst)
            with tarfile.open(dst) as tf:
                species = {m.name.split("/")[1] for m in tf.getmembers() if m.name.startswith("data/") and m.name.count("/") >= 2}
            for s in species:
                shutil.rmtree(DATA / s, ignore_errors=True)
                print(f"    {s} yenilendi", flush=True)
            with open(dst, "rb") as f:
                extract(f, a["name"])
            dst.unlink()
        yama_marker.write_text(stamp)

    # GBIF fotoğrafları (gbif-data.yml ile hazırlanır); paket değişince yeniden indirilir
    gbif = [a for a in r.json()["assets"] if a["name"].startswith("gbif-veri-")]
    g_stamp = ",".join(f'{a["name"]}:{a["updated_at"]}' for a in gbif)
    g_marker = WORK / ".gbif_acildi"
    if gbif and (not g_marker.exists() or g_marker.read_text() != g_stamp):
        print(f"  GBIF fotoğrafları indiriliyor ({len(gbif)} paket)", flush=True)
        shutil.rmtree(DATA_GBIF, ignore_errors=True)
        for a in gbif:
            dst = VERI / a["name"]
            download(a, dst)
            with open(dst, "rb") as f:
                extract(f, a["name"])
        g_marker.write_text(g_stamp)


def step_shrink():
    marker = WORK / ".kucultuldu"
    if marker.exists():
        return
    print("== Büyük fotoğraflar küçültülüyor (bir kez, 20-60 dk) ==", flush=True)
    dirs = [str(d) for d in (DATA, DATA_FT, DATA_GBIF) if d.exists()]
    rc = subprocess.call([sys.executable, "training/shrink_images.py", *dirs], cwd=CODE)
    if rc == 0:
        marker.write_text("ok")


def step_own():
    """C:\\FungiLens\\fotograflar altındaki tür klasörlerini eğitime ekler (en yüksek öncelikli kaynak)."""
    FOTOLAR.mkdir(parents=True, exist_ok=True)
    import csv
    with open(CODE / "app/src/main/assets/species.tsv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    by_name = {}
    for r in rows:
        by_name[r["id"].lower()] = r["id"]
        by_name[r["taxon"].lower()] = r["id"]
        by_name[r["taxon"].lower().replace(" ", "_")] = r["id"]
    own = CODE / "training" / "own"
    added, unknown = 0, []
    for d in sorted(p for p in FOTOLAR.iterdir() if p.is_dir()):
        sid = by_name.get(d.name.strip().lower())
        if not sid:
            unknown.append(d.name)
            continue
        dst = own / sid
        dst.mkdir(parents=True, exist_ok=True)
        for f in d.iterdir():
            if f.suffix.lower() in (".jpg", ".jpeg", ".png"):
                shutil.copyfile(f, dst / f"pc_{f.name}")
                added += 1
    print(f"== Kendi fotoğraflarınız: {added} fotoğraf eklendi ==", flush=True)
    if unknown:
        print(f"  Tanınmayan klasör adları (Latince adı kontrol edin): {unknown}", flush=True)


def check_species_table():
    """Tür listesindeki her tür eğitim tablosunda olmalı; yoksa sessizce düşer (E-13'ün ilk denemesinde 137 tür böyle kayboldu)."""
    tablo = {l.split("\t")[0] for l in open(CODE / TUR_TABLOSU, encoding="utf-8") if l.strip()}
    eksik = [l.strip() for l in open(CODE / TURLER, encoding="utf-8") if l.strip() and l.strip() not in tablo]
    if eksik:
        raise SystemExit(f"{TUR_TABLOSU} içinde olmayan {len(eksik)} tür var (ör. {eksik[:5]}); önce tabloya ekleyin.")


def step_train():
    print("== 3) Eğitim başlıyor ==", flush=True)
    check_species_table()
    print(f"Eğitim {EGITIM}: {TURLER}, FungiTastic tavanı %{float(FT_SHARE) * 100:.0f}, kaynak stili silme açık, çıktı {OUT}", flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, PYTHONUTF8="1", HF_HUB_DISABLE_SYMLINKS_WARNING="1")
    ckpt = OUT / "ckpt.pt"
    hours = HOURS
    if os.environ.get("EGITIM_BITIS"):  # RunPod: eğitim bu saatten (epoch saniye) önce bitsin
        hours = max(0.5, (float(os.environ["EGITIM_BITIS"]) - time.time()) / 3600)
        print(f"  Süre sınırı: {hours:.1f} saat", flush=True)
    cmd = [
        sys.executable, "training/train_fungi.py",
        "--species", TUR_TABLOSU, "--only", TURLER, "--ft-share", FT_SHARE, "--europe-only-gbif", YENI, "--style-aug",
        "--data", str(DATA), "--df20", str(DATA_FT), "--own", "training/own", "--gbif", str(DATA_GBIF),
        "--exclude", "training/haric.csv",
        "--model", MODEL, "--img", str(IMG), "--batch", str(BATCH),
        "--limit-per-class", str(PER_SPECIES), "--head-epochs", str(HEAD_EPOCHS), "--lr", str(LR), "--danger-penalty", str(TEHLIKE_CEZA), "--danger-boost", TEHLIKE_TURLER, "--class-boost", TUR_AGIRLIK,
        "--max-epochs", str(EPOCHS), "--patience", "3", "--hours", f"{hours:.2f}", "--per-epoch", str(PER_EPOCH),
        "--out", str(OUT), "--report", str(OUT / "rapor_fungi.md"), "--ckpt", str(ckpt),
        "--final", "--no-export",
    ]
    if INIT and not ckpt.exists():
        init = OUT / "init.pt"
        rel = requests.get(f"https://api.github.com/repos/{REPO}/releases/tags/{INIT[0]}", timeout=60).json()
        a = next(x for x in rel["assets"] if x["name"] == INIT[1])
        download(a, init)
        cmd += ["--init", str(init)]
        print(f"  Başlangıç modeli: {INIT[0]}/{INIT[1]}", flush=True)
        if INIT_EK:
            ek = OUT / "init_ek.pt"
            rel = requests.get(f"https://api.github.com/repos/{REPO}/releases/tags/{INIT_EK[0]}", timeout=60).json()
            download(next(x for x in rel["assets"] if x["name"] == INIT_EK[1]), ek)
            cmd += ["--init-ek", str(ek)]
            print(f"  Ek başlangıç modeli: {INIT_EK[0]}/{INIT_EK[1]}", flush=True)
    if DENEME:
        cmd += ["--bench", "400"]
        print("  HIZ DENEMESİ: 400 adım eğitilip tahmini süre yazılacak", flush=True)
    elif ckpt.exists():
        cmd.append("--resume")
        print("  Önceki eğitimin kaldığı yerden devam ediliyor", flush=True)
    rc = subprocess.call(cmd, cwd=CODE, env=env)
    if rc != 0:
        raise SystemExit(f"Eğitim hata ile bitti (kod {rc}). Ekranın fotoğrafını gönderin.")
    if DENEME:
        print("\nDeneme bitti. Ekranın fotoğrafını gönderin; tam eğitim için --deneme olmadan çalıştırın.", flush=True)
        return
    print(f"\nBitti. Model: {OUT / 'best_model.pt'}", flush=True)
    print(f"Rapor: {OUT / 'rapor_fungi.md'}", flush=True)


if __name__ == "__main__":
    t0 = time.time()
    step_code()
    step_data()
    step_shrink()
    step_own()
    step_train()
    print(f"Toplam süre: {(time.time() - t0) / 3600:.1f} saat")
