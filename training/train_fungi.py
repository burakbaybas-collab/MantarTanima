"""
Mantar fotoğraflarıyla önceden eğitilmiş bir modeli (Danish Fungi 2020, 1.604 tür) temel alarak
kendi türlerimiz için ince ayar yapar ve Android için TFLite olarak dışa aktarır.

Temel model: BVRA/tf_efficientnet_b0.in1k_ft_df20_224 (Hugging Face, lisans CC-BY-NC-4.0)
  Picek ve ark., "Danish Fungi 2020" / "FungiTastic" (arXiv:2408.13632)

Kullanım:
    python training/train_fungi.py --hours 3.5

Çıktılar (yalnızca mevcut modelden daha iyiyse uygulamaya kopyalanır, workflow karar verir):
  training/out/model.tflite, training/out/labels.txt, training/rapor_fungi.md
  training/out/accuracy.txt (genel doğruluk, 0..1)
"""
import argparse
import csv
import os
import random
import tempfile
import time

import numpy as np
import timm
import torch
import torch.nn.functional as F
import torch.nn as nn
from timm.data import resolve_data_config
from torch.utils.data import DataLoader, Sampler
from PIL import Image, ImageFile
from torchvision import datasets, transforms

class KaynakStiliniSil:
    """E-06: Fotoğrafın kaynağını ele veren izleri (boyut, JPEG sıkıştırması) rastgele bozar.
    E-03 ve E-05'te yeni türler yalnızca iNaturalist 'medium' (500 px) fotoğraflarla eğitildiği için
    model 'iNat görünümlü fotoğraf = yeni tür' kısayolunu öğrendi. Her fotoğraf rastgele bir boya
    küçültülüp rastgele kalitede yeniden sıkıştırılınca bu ipucu ortadan kalkar."""

    def __init__(self, p=0.8, kenar=(280, 640), kalite=(55, 95)):
        self.p, self.kenar, self.kalite = p, kenar, kalite

    def __call__(self, img):
        if random.random() > self.p:
            return img
        import io
        from PIL import Image
        hedef = random.randint(*self.kenar)
        if max(img.size) > hedef:
            img = img.copy()
            img.thumbnail((hedef, hedef), random.choice([Image.BILINEAR, Image.BICUBIC, Image.LANCZOS]))
        b = io.BytesIO()
        img.save(b, "JPEG", quality=random.randint(*self.kalite))
        b.seek(0)
        return Image.open(b).convert("RGB")


# Yarım inmiş / bozuk birkaç fotoğraf yüzünden eğitim durmasın
ImageFile.LOAD_TRUNCATED_IMAGES = True


def safe_loader(path):
    try:
        with open(path, "rb") as f:
            return Image.open(f).convert("RGB")
    except Exception:
        return Image.new("RGB", (320, 320), (127, 127, 127))

BASE_MODEL = "hf-hub:BVRA/tf_efficientnet_b0.in1k_ft_df20_224"
IMG = 224
SEED = 42
MIN_PHOTOS = 40


def load_synonyms():
    """training/esanlam.tsv: aynı türün iki adı (eski -> kalan). Eski adın fotoğrafları kalan sınıfa katılır."""
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "esanlam.tsv")
    m = {}
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            for r in csv.reader(f, delimiter="\t"):
                if len(r) >= 2 and r[0] != "eski" and r[0].strip():
                    m[r[0].strip()] = r[1].strip()
    return m


SYNONYMS = load_synonyms()


def link(src, dst):
    """Sembolik bağ; Windows'ta yetki yoksa sabit bağ, o da olmazsa kopya."""
    try:
        os.symlink(src, dst)
    except OSError:
        try:
            os.link(src, dst)
        except OSError:
            import shutil
            shutil.copyfile(src, dst)


def load_exclusions(path):
    """Veri temizliğinde işaretlenen fotoğraflar: kaynak,tür,dosya satırları (training/haric.csv)."""
    out = set()
    if path and os.path.exists(path):
        import csv as _csv
        with open(path, encoding="utf-8") as f:
            for r in _csv.reader(f):
                if len(r) >= 3 and not r[0].startswith("#") and r[0] != "kaynak":
                    out.add(({"inat": "inat", "ft": "df20", "own": "own", "gbif": "gbif"}.get(r[0], r[0]), r[1], r[2]))
    return out


def cross_class_duplicates(data_dir, only=None):
    """Aynı iNaturalist fotoğrafı birden çok tür klasöründe varsa (ör. 'complex' takson) adını döndürür."""
    seen, dup = {}, set()
    if data_dir and os.path.isdir(data_dir):
        for c in os.listdir(data_dir):
            d = os.path.join(data_dir, c)
            if not os.path.isdir(d) or (only is not None and c not in only):
                continue
            for f in os.listdir(d):
                if f in seen and seen[f] != c:
                    dup.add(f)
                seen.setdefault(f, c)
    return dup


_FT_OBS = None


def ft_observations(path="training/ft_gozlem.csv.gz"):
    """FungiTastic dosya adı -> gözlem kimliği (training/ft_gozlem.py üretir). Yoksa boş."""
    global _FT_OBS
    if _FT_OBS is None:
        _FT_OBS = {}
        if os.path.exists(path):
            import gzip
            with gzip.open(path, "rt", encoding="utf-8") as fh:
                for r in csv.DictReader(fh):
                    if r.get("gozlem"):
                        _FT_OBS[r["dosya"]] = r["gozlem"]
            print(f"FungiTastic gözlem eşlemesi: {len(_FT_OBS)} fotoğraf", flush=True)
    return _FT_OBS


def observation_map(c, data_dir, gbif_dir):
    """Dosya adı -> gözlem kimliği (iNaturalist, GBIF kaydı, kültür gözlemi). Bilinmiyorsa dosyanın kendisi."""
    photo_obs = {}
    for root, fname in ((data_dir, "_kaynaklar.csv"), (gbif_dir, "_kaynaklar_kultur.csv")):
        f = os.path.join(root, c, fname) if root else None
        if f and os.path.exists(f):
            try:
                with open(f, encoding="utf-8") as fh:
                    for r in csv.DictReader(fh):
                        photo_obs[str(r.get("photo_id"))] = r.get("observation", "")
            except Exception:  # noqa: BLE001
                pass

    def obs_of(name):
        base = os.path.splitext(name)[0]
        if base.startswith("inat_"):
            return photo_obs.get(base[5:]) or name
        if base.startswith("gbif_kultur_"):
            return photo_obs.get(base[12:]) or name
        if base.startswith("gbif_gbif_"):
            return "gbif:" + base[10:].rsplit("_", 1)[0]
        if name.startswith("df20_"):
            # FungiTastic/DF20: aynı gözlemin fotoğrafları da aynı tarafta kalmalı (önceden gruplanmıyordu)
            fn = name[5:]
            fn = fn[3:] if fn.startswith("ft_") else fn
            obs = ft_observations().get(fn)
            if obs:
                return "ft:" + obs
        return name
    return obs_of


FT_SHARE = 0.7  # --ft-share ile değiştirilir
EU_ONLY = set()  # --europe-only-gbif: bu türlerde yalnızca Avrupa/Türkiye GBIF kayıtları
EUROPE = set("""AD AL AT BA BE BG BY CH CY CZ DE DK EE ES FI FO FR GB GG GI GR HR HU IE IM IS IT JE LI LT LU LV MC MD ME MK MT NL NO PL PT RO RS RU SE SI SJ SK SM TR UA VA XK""".split())


def gbif_countries(folder):
    m = {}
    try:
        with open(os.path.join(folder, "_kaynaklar.csv"), encoding="utf-8") as f:
            for row in csv.reader(f):
                if len(row) >= 6 and row[0].endswith(".jpg"):
                    m[row[0]] = row[5]
    except FileNotFoundError:
        pass
    return m


def merge_sources(species_ids, data_dir, own_dir, tmp, val_frac=0.15, limit=None, df20_dir=None, exclude=None,
                  gbif_dir=None):
    """Her türü ayrı ayrı eğitim/doğrulama olarak böler (train.py ile aynı bölme)."""
    rng = random.Random(SEED)
    classes, counts, skipped = [], {}, []
    exclude = exclude or set()
    dup_inat = cross_class_duplicates(data_dir, set(species_ids))
    n_excl = n_dup = 0
    # Eş anlamlılar: eski adın sınıfı kaldırılır, fotoğrafları kalan ada katılır
    merged_into = {}
    for old, new in SYNONYMS.items():
        if new in species_ids or old in species_ids:
            merged_into.setdefault(new, []).append(old)
    species_ids = sorted({SYNONYMS.get(c, c) for c in species_ids})
    if merged_into:
        print(f"Eş anlamlı birleştirme: {sum(len(v) for v in merged_into.values())} ad -> {len(merged_into)} tür", flush=True)
    for c in sorted(species_ids):
        by_src = {"inat": [], "df20": [], "own": [], "gbif": []}
        for (src_root, prefix), folder in [(sp, fo) for fo in [c] + merged_into.get(c, [])
                                           for sp in ((data_dir, "inat"), (df20_dir, "df20"), (own_dir, "own"), (gbif_dir, "gbif"))]:
            src = os.path.join(src_root, folder) if src_root else None
            if not src or not os.path.isdir(src):
                continue
            cmap = gbif_countries(src) if prefix == "gbif" and folder in EU_ONLY else None
            for f in sorted(os.listdir(src)):
                if f.lower().endswith((".jpg", ".jpeg", ".png")):
                    if cmap is not None and not f.startswith("kultur_") and cmap.get(f, "") not in EUROPE:
                        n_excl += 1
                        continue
                    if (prefix, folder, f) in exclude:
                        n_excl += 1
                        continue
                    if prefix == "inat" and f in dup_inat:
                        n_dup += 1
                        continue
                    by_src[prefix].append((os.path.abspath(os.path.join(src, f)), f"{prefix}_{f}"))
        total = sum(len(v) for v in by_src.values())
        if total < MIN_PHOTOS:
            skipped.append(f"{c} ({total})")
            continue
        classes.append(c)
        # Öncelik: kendi fotoğraflarınız > uzman doğrulamalı (FungiTastic/DF20) > iNaturalist
        for v in by_src.values():
            rng.shuffle(v)
        # GBIF (Observation.org, Mushroom Observer...) iNaturalist ile aynı havuzda: gözlemci fotoğrafları
        inat = by_src["inat"] + by_src["gbif"]
        rng.shuffle(inat)
        own, ft = by_src["own"], by_src["df20"]
        if limit:
            # Kaynak dengesi: uzman (FungiTastic) fotoğrafları en fazla FT_SHARE oranında.
            # iNaturalist azsa uzman payı yine bu oranı aşmaz (tür başına en az 150 foto için tamamlanır);
            # böylece model fotoğraf tarzını değil mantarı öğrenir (E-03 "mıknatıs" dersi).
            room = max(0, limit - len(own))
            n_ft = min(len(ft), int(room * FT_SHARE))
            n_in = min(len(inat), room - n_ft)
            if n_in < room - n_ft:  # iNaturalist yetmedi: oran korunur
                n_ft = min(n_ft, int(n_in * FT_SHARE / max(1e-6, 1 - FT_SHARE)))
                if n_in + n_ft < 150:
                    n_ft = min(len(ft), max(n_ft, 150 - n_in))
            files = own + ft[:n_ft] + inat[:n_in]
        else:
            files = own + ft + inat
        rng.shuffle(files)
        # Gözlem bazlı ayrım: aynı mantarın (aynı gözlemin) fotoğrafları hep aynı tarafta kalır;
        # yoksa doğrulama fotoğrafının "kardeşi" eğitimde olur ve doğruluk şişkin çıkar.
        obs_of = observation_map(c, data_dir, gbif_dir)
        groups = {}
        for item in files:
            groups.setdefault(obs_of(item[1]), []).append(item)
        keys = list(groups)
        rng.shuffle(keys)
        n_val = max(1, int(len(files) * val_frac))
        val_names, got = set(), 0
        for k in keys:
            if got >= n_val:
                break
            for _, name in groups[k]:
                val_names.add(name)
            got += len(groups[k])
        for path, name in files:
            split = "val" if name in val_names else "train"
            dst = os.path.join(tmp, split, c)
            os.makedirs(dst, exist_ok=True)
            link(path, os.path.join(dst, name))
        counts[c] = len(files)
    print(f"Veri temizliği: {n_excl} işaretli fotoğraf ve {n_dup} türler arası kopya çıkarıldı", flush=True)
    return classes, counts, skipped


class PerClassSampler(Sampler):
    """Her epoch'ta her türden en çok n fotoğraf (her seferinde farklı rastgele seçim).
    Epoch'lar kısalır; birkaç epoch boyunca model türün tüm fotoğraflarını yine de görür."""

    def __init__(self, targets, n, seed=0):
        self.by_class = {}
        for i, t in enumerate(targets):
            self.by_class.setdefault(t, []).append(i)
        self.n, self.seed, self.epoch = n, seed, 0
        self.length = sum(min(n, len(v)) for v in self.by_class.values())

    def set_epoch(self, e):
        self.epoch = e

    def __iter__(self):
        rnd = random.Random(self.seed * 1000 + self.epoch)
        idx = []
        for v in self.by_class.values():
            idx += v if len(v) <= self.n else rnd.sample(v, self.n)
        rnd.shuffle(idx)
        return iter(idx)

    def __len__(self):
        return self.length


class ExportWrapper(nn.Module):
    """Uygulamanın verdiği girdiyi (NHWC, 0..1) modele uygun hale getirir, olasılık döndürür."""

    def __init__(self, model, mean, std):
        super().__init__()
        self.model = model
        self.register_buffer("mean", torch.tensor(mean).view(1, 3, 1, 1))
        self.register_buffer("std", torch.tensor(std).view(1, 3, 1, 1))

    def forward(self, x):
        x = x.permute(0, 3, 1, 2)
        x = (x - self.mean) / self.std
        return torch.softmax(self.model(x), dim=-1)


DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")


def evaluate(model, loader, n_classes, keep_logits=False):
    model.eval()
    ys, ps, ls = [], [], []
    with torch.no_grad():
        for x, y in loader:
            with torch.autocast(DEVICE.type, enabled=DEVICE.type == "cuda"):
                out = model(x.to(DEVICE, non_blocking=True))
            ps.append(out.argmax(1).cpu().numpy())
            ys.append(y.numpy())
            if keep_logits:
                ls.append(out.float().cpu().half())
    y, p = np.concatenate(ys), np.concatenate(ps)
    if keep_logits:
        return float((y == p).mean()), y, p, torch.cat(ls)
    return float((y == p).mean()), y, p


def fit_temperature(logits, y):
    """Sıcaklık kalibrasyonu: doğrulama setinde negatif log-olabilirliği en aza indiren T.
    Gösterilen olasılık (softmax(logit / T)) gerçek isabetle örtüşsün diye. Sıralama değişmez."""
    yt = torch.as_tensor(y, dtype=torch.long)
    best_t, best_nll = 1.0, float("inf")
    for t in [x / 100 for x in range(30, 301, 2)]:
        nll = 0.0
        for i in range(0, len(yt), 4096):
            lg = logits[i:i + 4096].float().to(DEVICE) / t
            nll += float(F.cross_entropy(lg, yt[i:i + 4096].to(DEVICE), reduction="sum"))
        if nll < best_nll:
            best_t, best_nll = t, nll
    # Güvenilirlik özeti: gösterilen ortalama güven ile gerçek isabet
    conf_before = float(torch.softmax(logits.float(), 1).max(1).values.mean())
    conf_after = float(torch.softmax(logits.float() / best_t, 1).max(1).values.mean())
    return best_t, conf_before, conf_after


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--species", default="app/src/main/assets/species.tsv")
    ap.add_argument("--only", default="", help="Yalnızca bu dosyadaki türler (satır başına kimlik)")
    ap.add_argument("--ft-share", type=float, default=0.7, help="Tür başına en fazla FungiTastic payı")
    ap.add_argument("--style-aug", action="store_true", help="Kaynak stilini silen boyut/JPEG artırması (E-06)")
    ap.add_argument("--europe-only-gbif", default="", help="Bu dosyadaki türlerde yalnızca Avrupa/Türkiye GBIF fotoğrafları")
    ap.add_argument("--data", default="training/data")
    ap.add_argument("--own", default="training/own")
    ap.add_argument("--df20", default="training/data_df20")
    ap.add_argument("--gbif", default="training/data_gbif", help="GBIF fotoğrafları (fetch_gbif.py)")
    ap.add_argument("--exclude", default="training/haric.csv", help="Veri temizliğinde çıkarılacak fotoğraflar")
    ap.add_argument("--out", default="training/out")
    ap.add_argument("--report", default="training/rapor_fungi.md")
    ap.add_argument("--hours", type=float, default=3.5, help="İnce ayar için en fazla süre")
    ap.add_argument("--head-epochs", type=int, default=1)
    ap.add_argument("--max-epochs", type=int, default=4)
    ap.add_argument("--limit-per-class", type=int, default=None, help="Hızlı deneme için")
    ap.add_argument("--ckpt", default="training/out/ckpt.pt", help="Aşamalar arası devir dosyası")
    ap.add_argument("--resume", action="store_true", help="Önceki aşamanın kaldığı yerden devam et")
    ap.add_argument("--final", action="store_true", help="Son aşama: eğitimi bitir ve modeli dışa aktar")
    ap.add_argument("--patience", type=int, default=3, help="Bu kadar epoch iyileşme olmazsa dur")
    ap.add_argument("--model", default=BASE_MODEL, help="timm / Hugging Face temel model adı")
    ap.add_argument("--img", type=int, default=224, help="Girdi çözünürlüğü (piksel)")
    ap.add_argument("--batch", type=int, default=48)
    ap.add_argument("--per-epoch", type=int, default=0, help="Her epoch'ta tür başına en çok bu kadar fotoğraf (0 = hepsi)")
    ap.add_argument("--bench", type=int, default=0, help="Hız denemesi: bu kadar adım eğit, hızı ve tahmini süreyi yaz, çık")
    ap.add_argument("--lr", type=float, default=1.5e-4, help="Tam ince ayar öğrenme hızı")
    ap.add_argument("--calibrate-only", action="store_true", help="Eğitme; --init modelinin sıcaklığını ölç")
    ap.add_argument("--init", default="", help="Eğitilmiş bir modelden (best_model.pt) başla, ör. çözünürlük artırırken")
    ap.add_argument("--init-ek", default="", help="--init modelinde olmayan türlerin son katman satırlarını bu modelden al (ör. daha önce öğrenilmiş türler geri eklenirken)")
    ap.add_argument("--danger-penalty", type=float, default=0.0,
                    help="Zehirli/ölümcül fotoğrafta yenebilir türlere verilen toplam olasılığa ek ceza (0 = kapalı)")
    ap.add_argument("--danger-boost", default="", help="Ağırlığı 3 katına çıkarılacak zehirli türler (virgülle)")
    ap.add_argument("--class-boost", default="", help="Tür ağırlığı çarpanları, ör. agaricus_arvensis:2,agaricus_campestris:1.5")
    ap.add_argument("--no-export", action="store_true",
                    help="TFLite dışa aktarmayı atla (GPU sunucusunda; dışa aktarma export_model.py ile yapılır)")
    args = ap.parse_args()

    torch.manual_seed(SEED)
    ncpu = len(os.sched_getaffinity(0)) if hasattr(os, 'sched_getaffinity') else (os.cpu_count() or 4)
    torch.set_num_threads(min(ncpu, 16))
    start = time.time()

    with open(args.species, encoding="utf-8") as f:
        species_ids = [row["id"] for row in csv.DictReader(f, delimiter="\t")]
    if args.only:
        keep = {l.strip() for l in open(args.only, encoding="utf-8") if l.strip()}
        species_ids = [s for s in species_ids if s in keep]
        print(f"Tür listesi: {args.only} ({len(species_ids)} tür)", flush=True)
    global FT_SHARE, EU_ONLY
    FT_SHARE = args.ft_share
    if args.europe_only_gbif:
        EU_ONLY = {l.strip() for l in open(args.europe_only_gbif, encoding="utf-8") if l.strip()}
        print(f"GBIF yalnızca Avrupa: {len(EU_ONLY)} tür", flush=True)
    print(f"FungiTastic payı tavanı: %{FT_SHARE * 100:.0f}", flush=True)
    use_df20 = os.path.isdir(args.df20)
    if args.resume and os.path.exists(args.ckpt):
        # Devam ederken önceki aşamayla aynı tür listesi ve aynı veri kaynakları kullanılır;
        # aksi halde eğitim/doğrulama bölmesi değişir ve sonuçlar karşılaştırılamaz.
        pre = torch.load(args.ckpt, map_location="cpu", weights_only=False)
        species_ids = pre["classes"]
        use_df20 = use_df20 and pre.get("used_df20", False)
        print(f"Devam modu: {len(species_ids)} tür, DF20 {'açık' if use_df20 else 'kapalı'}", flush=True)
        del pre
    tmp = tempfile.mkdtemp()
    classes, counts, skipped = merge_sources(
        species_ids, args.data, args.own if os.path.isdir(args.own) else None, tmp,
        limit=args.limit_per_class, df20_dir=args.df20 if use_df20 else None,
        exclude=load_exclusions(args.exclude),
        gbif_dir=args.gbif if os.path.isdir(args.gbif) else None)
    print(f"{len(classes)} tür, {sum(counts.values())} fotoğraf; atlanan: {skipped}", flush=True)

    IMG = args.img
    print(f"Cihaz: {DEVICE}, model: {args.model}, çözünürlük: {IMG}", flush=True)
    model = timm.create_model(args.model, pretrained=True)
    cfg = resolve_data_config({}, model=model)
    mean, std = list(cfg["mean"]), list(cfg["std"])
    print("Temel model normalizasyonu:", mean, std, flush=True)
    model.reset_classifier(len(classes))
    if args.init and os.path.exists(args.init):
        init = torch.load(args.init, map_location="cpu", weights_only=False)
        sd, old_classes = init["state_dict"], init["classes"]
        if old_classes == classes:
            model.load_state_dict(sd)
        else:
            # Tür listesi değişti (ör. yeni türler eklendi): gövde aynen, son katmanda eski türlerin
            # satırları yeni yerlerine taşınır; yeni türler rastgele başlar.
            head = model.get_classifier()
            hk = [k for k in sd if sd[k].ndim >= 1 and sd[k].shape[0] == len(old_classes)]
            body = {k: v for k, v in sd.items() if k not in hk}
            missing, unexpected = model.load_state_dict(body, strict=False)
            idx_old = {c: i for i, c in enumerate(old_classes)}
            with torch.no_grad():
                for name, prm in head.named_parameters():
                    full = [k for k in hk if k.endswith(name)]
                    if not full:
                        continue
                    src = sd[full[0]]
                    for j, c in enumerate(classes):
                        if c in idx_old:
                            prm[j].copy_(src[idx_old[c]])
            kept = sum(c in idx_old for c in classes)
            print(f"Tür listesi farklı: {kept}/{len(classes)} türün son katmanı eski modelden aktarıldı", flush=True)
            if args.init_ek and os.path.exists(args.init_ek):
                ek = torch.load(args.init_ek, map_location="cpu", weights_only=False)
                esd, ecl = ek["state_dict"], ek["classes"]
                ehk = [k for k in esd if esd[k].ndim >= 1 and esd[k].shape[0] == len(ecl)]
                eidx = {c: i for i, c in enumerate(ecl)}
                n_ek = 0
                with torch.no_grad():
                    for name, prm in head.named_parameters():
                        full = [k for k in ehk if k.endswith(name)]
                        if not full or esd[full[0]].shape[1:] != prm.shape[1:]:
                            continue
                        for j, c in enumerate(classes):
                            if c not in idx_old and c in eidx:
                                prm[j].copy_(esd[full[0]][eidx[c]])
                                n_ek += name.endswith("weight")
                print(f"Ek model ({args.init_ek}): {n_ek} yeni türün son katmanı oradan alındı", flush=True)
        print(f"Başlangıç ağırlıkları: {args.init} (önceki doğruluk %{init.get('accuracy', 0) * 100:.1f})", flush=True)
    model.to(DEVICE)

    norm = transforms.Normalize(mean, std)
    train_tf = transforms.Compose(([KaynakStiliniSil()] if args.style_aug else []) + [
        transforms.RandomResizedCrop(IMG, scale=(0.45, 1.0)),
        transforms.RandomHorizontalFlip(),
        transforms.RandomRotation(15),
        transforms.ColorJitter(0.25, 0.25, 0.2, 0.03),
        transforms.ToTensor(), norm,
    ])
    if args.style_aug:
        print("Kaynak stili silme (boyut + JPEG) açık", flush=True)
    # Uygulama fotoğrafı kırpmadan 224x224'e küçültür; doğrulama da aynısını yapar
    val_tf = transforms.Compose([transforms.Resize((IMG, IMG)), transforms.ToTensor(), norm])

    train_ds = datasets.ImageFolder(os.path.join(tmp, "train"), transform=train_tf, loader=safe_loader)
    val_ds = datasets.ImageFolder(os.path.join(tmp, "val"), transform=val_tf, loader=safe_loader)
    assert train_ds.classes == classes == val_ds.classes
    # Birden fazla GPU varsa: DataParallel (yığın her GPU'ya bölünür), yığın ve veri işçisi sayısı GPU sayısıyla çarpılır
    NGPU = torch.cuda.device_count() if DEVICE.type == "cuda" else 0
    net = nn.DataParallel(model) if NGPU > 1 else model
    if NGPU > 1:
        args.batch *= NGPU
        print(f"{NGPU} GPU kullanılıyor (DataParallel), yığın: {args.batch}", flush=True)
    workers = max(1, min(ncpu - 1, 16))
    pin = DEVICE.type == "cuda"
    sampler = PerClassSampler(train_ds.targets, args.per_epoch, SEED) if args.per_epoch > 0 else None
    train_dl = DataLoader(train_ds, batch_size=args.batch, shuffle=sampler is None, sampler=sampler,
                          num_workers=workers, persistent_workers=True, pin_memory=pin, drop_last=True,
                          prefetch_factor=4)
    print(f"Epoch başına {len(train_dl) * args.batch} fotoğraf ({len(train_dl)} adım), işçi: {workers}", flush=True)
    val_dl = DataLoader(val_ds, batch_size=args.batch * 2, shuffle=False, num_workers=workers,
                        persistent_workers=True, pin_memory=pin)
    if args.calibrate_only:
        acc, y_true, _, logits = evaluate(model, val_dl, len(classes), keep_logits=True)
        t, cb, ca = fit_temperature(logits, y_true)
        os.makedirs(args.out, exist_ok=True)
        with open(os.path.join(args.out, "temperature.txt"), "w") as f:
            f.write(f"{t:.2f}\n")
        print(f"Kalibrasyon: doğruluk %{acc * 100:.1f}, ortalama güven %{cb * 100:.1f} -> T={t:.2f} ile %{ca * 100:.1f}", flush=True)
        return
    scaler = torch.amp.GradScaler(DEVICE.type, enabled=DEVICE.type == "cuda")

    total = sum(counts.values())
    weights = torch.tensor([total / (len(classes) * counts[c]) for c in classes], dtype=torch.float32)
    for sid in filter(None, args.danger_boost.split(",")):
        if sid in classes:
            weights[classes.index(sid)] *= 3.0
            print(f"Tehlike ağırlığı x3: {sid}", flush=True)
    for item in filter(None, args.class_boost.split(",")):
        sid, _, fac = item.partition(":")
        if sid in classes:
            weights[classes.index(sid)] *= float(fac or 2)
            print(f"Tür ağırlığı x{fac}: {sid}", flush=True)
    ce = nn.CrossEntropyLoss(weight=weights.to(DEVICE), label_smoothing=0.1)
    with open(args.species, encoding="utf-8") as f:
        edib = {r["id"]: (r.get("edibility") or "") for r in csv.DictReader(f, delimiter="\t")}
    tox_m = torch.tensor([edib.get(c) in ("POISONOUS", "DEADLY") for c in classes], dtype=torch.float32, device=DEVICE)
    edi_m = torch.tensor([edib.get(c) in ("EDIBLE", "EDIBLE_WITH_CAUTION") for c in classes], dtype=torch.float32, device=DEVICE)
    if args.danger_penalty > 0:
        print(f"Tehlike cezası {args.danger_penalty}: {int(tox_m.sum())} zehirli, {int(edi_m.sum())} yenebilir tür", flush=True)

    def loss_fn(logits, y):
        loss = ce(logits, y)
        if args.danger_penalty > 0:
            pe = (torch.softmax(logits.float(), 1) * edi_m).sum(1).clamp(max=1 - 1e-4)
            t = tox_m[y]
            loss = loss + args.danger_penalty * (t * -torch.log1p(-pe)).sum() / t.sum().clamp(min=1)
        return loss

    def make_opt(phase):
        head = phase == "head"
        for name, p in model.named_parameters():
            p.requires_grad = (not head) or name.startswith("classifier")
        o = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad],
                              lr=1e-3 if head else args.lr, weight_decay=1e-4)
        n_epochs = args.head_epochs if head else args.max_epochs - args.head_epochs
        return o, torch.optim.lr_scheduler.CosineAnnealingLR(o, T_max=max(1, len(train_dl) * n_epochs))

    start_epoch, best_acc, best_state, since_best, done = 0, -1.0, None, 0, False
    opt = sched = None
    phase = None
    if args.resume and os.path.exists(args.ckpt):
        ck = torch.load(args.ckpt, map_location="cpu", weights_only=False)
        assert ck["classes"] == classes, "Tür listesi aşamalar arasında değişmiş"
        model.load_state_dict(ck["model"])
        model.to(DEVICE)
        start_epoch, best_acc, best_state = ck["epoch"], ck["best_acc"], ck["best_state"]
        since_best, done, phase = ck["since_best"], ck["done"], ck["phase"]
        opt, sched = make_opt(phase)
        opt.load_state_dict(ck["opt"])
        sched.load_state_dict(ck["sched"])
        print(f"Devam: epoch {start_epoch}, en iyi doğrulama %{best_acc * 100:.1f}", flush=True)

    def save_ckpt(next_epoch):
        os.makedirs(os.path.dirname(args.ckpt), exist_ok=True)
        torch.save({"classes": classes, "used_df20": use_df20, "model": model.state_dict(), "epoch": next_epoch,
                    "best_acc": best_acc, "best_state": best_state, "since_best": since_best,
                    "done": done, "phase": phase, "opt": opt.state_dict(), "sched": sched.state_dict()},
                   args.ckpt)

    budget = args.hours * 3600
    epoch = start_epoch
    while not done and epoch < args.max_epochs:
        want = "head" if epoch < args.head_epochs and not args.bench else "full"
        if want != phase:
            phase = want
            opt, sched = make_opt(phase)
        model.train()
        if sampler is not None:
            sampler.set_epoch(epoch)
        t0, seen, run_loss = time.time(), 0, 0.0
        for step, (x, y) in enumerate(train_dl, 1):
            x, y = x.to(DEVICE, non_blocking=True), y.to(DEVICE, non_blocking=True)
            opt.zero_grad(set_to_none=True)
            with torch.autocast(DEVICE.type, enabled=DEVICE.type == "cuda"):
                loss = loss_fn(net(x), y)
            scaler.scale(loss).backward()
            scaler.step(opt)
            scaler.update()
            sched.step()
            seen += len(y)
            run_loss += loss.item() * len(y)
            if step in (1, 10, 50) or step % 200 == 0 or step == args.bench:
                el = time.time() - t0
                speed = seen / el
                left = (len(train_dl) - step) * args.batch / speed
                print(f"  adım {step}/{len(train_dl)}  {speed:.0f} foto/sn  bu epoch kalan ~{left / 60:.0f} dk", flush=True)
            if args.bench and step >= args.bench:
                el = time.time() - t0
                speed = seen / el
                ep_min = len(train_dl) * args.batch / speed / 60
                total_h = (ep_min * (args.max_epochs - args.head_epochs) + ep_min * 0.5 * args.head_epochs) / 60
                print(f"\nHIZ DENEMESİ: {speed:.0f} foto/sn (tam eğitim aşaması)", flush=True)
                print(f"Bir epoch ~{ep_min:.0f} dk; {args.max_epochs} epoch'luk eğitim ~{total_h:.1f} saat.", flush=True)
                return
        acc, _, _ = evaluate(net, val_dl, len(classes))
        dt = time.time() - t0
        print(f"Epoch {epoch + 1}/{args.max_epochs} ({'sınıflandırıcı' if phase == 'head' else 'tam ince ayar'}): "
              f"kayıp {run_loss / seen:.3f}, doğrulama %{acc * 100:.1f}, {dt / 60:.1f} dk", flush=True)
        if acc > best_acc:
            best_acc, best_state, since_best = acc, {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}, 0
        else:
            since_best += 1
            if phase == "full" and since_best >= args.patience:
                print("Doğruluk artmıyor; eğitim tamamlandı.", flush=True)
                done = True
        epoch += 1
        save_ckpt(epoch)
        if time.time() - start + dt * 1.15 > budget:
            print("Bu aşamanın süresi doldu.", flush=True)
            break
    if epoch >= args.max_epochs:
        done = True
    if opt is not None:
        save_ckpt(epoch)

    if not args.final:
        print(f"Aşama bitti (epoch {epoch}, en iyi %{best_acc * 100:.1f}); devir dosyası kaydedildi.", flush=True)
        return

    model.load_state_dict(best_state)
    acc, y_true, y_pred, val_logits = evaluate(model, val_dl, len(classes), keep_logits=True)
    temp, conf_b, conf_a = fit_temperature(val_logits, y_true)
    del val_logits

    lines = [
        "# Model doğrulama raporu (mantar modeli temelli)", "",
        f"Temel model: `{args.model.replace('hf-hub:', '')}` (Danish Fungi 2020, CC-BY-NC-4.0), {IMG} piksel  ",
        f"Genel doğruluk (tek fotoğraf): **%{acc * 100:.1f}**  ",
        f"Doğrulama fotoğrafı: {len(y_true)}, tür sayısı: {len(classes)}  ",
        f"Toplam fotoğraf (eğitim + doğrulama): {sum(counts.values())}", "",
        "| Tür | Fotoğraf (toplam) | Doğruluk | En çok karıştığı tür |", "|---|---|---|---|",
    ]
    for i, c in enumerate(classes):
        mask = y_true == i
        cacc = float((y_pred[mask] == i).mean()) if mask.any() else 0.0
        wrong = y_pred[mask][y_pred[mask] != i]
        confused = classes[np.bincount(wrong).argmax()] if len(wrong) else "–"
        lines.append(f"| {c} | {counts[c]} | %{cacc * 100:.0f} | {confused} |")
    if skipped:
        lines += ["", "Az fotoğraf nedeniyle modele alınmayan türler: " + ", ".join(skipped)]
    with open(args.report, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    import json
    os.makedirs(args.out, exist_ok=True)
    per_class = {c: float((y_pred[y_true == i] == i).mean()) for i, c in enumerate(classes) if (y_true == i).any()}
    with open(os.path.join(args.out, "per_class.json"), "w") as f:
        json.dump({"overall": acc, "per_class": per_class}, f)
    print("\n".join(lines[:6]), flush=True)

    # En iyi model ağırlıkları (dışa aktarma ayrı makinede de yapılabilsin diye)
    os.makedirs(args.out, exist_ok=True)
    torch.save({"state_dict": {k: v.cpu() for k, v in model.state_dict().items()}, "classes": classes,
                "model": args.model, "img": IMG, "mean": mean, "std": std, "accuracy": acc},
               os.path.join(args.out, "best_model.pt"))
    with open(os.path.join(args.out, "labels.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(classes) + "\n")
    with open(os.path.join(args.out, "accuracy.txt"), "w") as f:
        f.write(f"{acc:.4f}\n")
    with open(os.path.join(args.out, "temperature.txt"), "w") as f:
        f.write(f"{temp:.2f}\n")
    print(f"Sıcaklık kalibrasyonu: T={temp:.2f} (ortalama güven %{conf_b * 100:.1f} -> %{conf_a * 100:.1f}, doğruluk %{acc * 100:.1f})", flush=True)
    if args.no_export:
        print("Dışa aktarma atlandı (best_model.pt kaydedildi).", flush=True)
        return
    model.cpu()

    # --- TFLite'a dışa aktar ---
    os.makedirs(args.out, exist_ok=True)
    wrapper = ExportWrapper(model.eval(), mean, std).eval()
    sample = (torch.rand(1, IMG, IMG, 3),)
    import litert_torch as converter_lib  # eski adı: ai_edge_torch
    try:
        import tensorflow as tf
        edge = converter_lib.convert(
            wrapper, sample, _ai_edge_converter_flags={"optimizations": [tf.lite.Optimize.DEFAULT]})
        print("TFLite: ağırlıklar 8-bit sıkıştırıldı", flush=True)
    except Exception as e:  # sıkıştırma desteklenmezse tam hassasiyetle aktar
        print("Sıkıştırmasız aktarım:", e, flush=True)
        edge = converter_lib.convert(wrapper, sample)
    path = os.path.join(args.out, "model.tflite")
    edge.export(path)

    # Dışa aktarılan model PyTorch ile aynı sonucu veriyor mu? (doğrulama örneklerinden 200 tanesi)
    agree, checked = 0, 0
    raw_tf = transforms.Compose([transforms.Resize((IMG, IMG)), transforms.ToTensor()])
    for i in range(0, len(val_ds), max(1, len(val_ds) // 200)):
        img_path, _ = val_ds.samples[i]
        x = raw_tf(datasets.folder.default_loader(img_path)).permute(1, 2, 0).unsqueeze(0)
        with torch.no_grad():
            ref = wrapper(x).argmax(1).item()
        out = np.asarray(edge(x)).reshape(-1)
        agree += int(out.argmax() == ref)
        checked += 1
    print(f"TFLite/PyTorch uyumu: {agree}/{checked}", flush=True)
    if agree < 0.97 * checked:
        raise SystemExit("Dışa aktarılan model PyTorch modeliyle uyuşmuyor; uygulamaya eklenmeyecek.")

    with open(os.path.join(args.out, "labels.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(classes) + "\n")
    with open(os.path.join(args.out, "accuracy.txt"), "w") as f:
        f.write(f"{acc:.4f}\n")
    with open(os.path.join(args.out, "temperature.txt"), "w") as f:
        f.write(f"{temp:.2f}\n")
    print(f"Sıcaklık kalibrasyonu: T={temp:.2f} (ortalama güven %{conf_b * 100:.1f} -> %{conf_a * 100:.1f}, doğruluk %{acc * 100:.1f})", flush=True)
    print(f"Model: {os.path.getsize(path) / 1e6:.1f} MB, toplam süre {(time.time() - start) / 60:.0f} dk", flush=True)


if __name__ == "__main__":
    main()
