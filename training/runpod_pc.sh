#!/usr/bin/env bash
# RunPod'da bilgisayardaki eğitimin (egit_pc.py) aynısını çalıştırır.
# runpod-pc.yml başlatır. Ortam: REPO, RUN_TAG, GH_TOKEN, RP_KEY, RUNPOD_POD_ID, DEADLINE, DENEME, ISLEM (egitim|temizlik)
# Sonuç dosyaları "$RUN_TAG" sürümüne yüklenir; iş bitince sunucu kendini kapatır.
LOG=/work/egitim.log
mkdir -p /work
exec > >(tee -a "$LOG") 2>&1
API="https://api.github.com/repos/$REPO"
AUTH="Authorization: Bearer $GH_TOKEN"
export FUNGILENS_KOK=/work/FungiLens PYTHONUTF8=1
export NCCL_P2P_DISABLE=1 NCCL_IB_DISABLE=1  # 2 GPU: bazı sunucularda P2P iletişimi takılıyor
nvidia-smi topo -m 2>/dev/null | head -5 || true
OUT=$FUNGILENS_KOK/egitim/out_E08

upload() {
  [ -f "$1" ] || return 0
  for i in 1 2 3 4 5 6 7 8; do
    curl -sS --retry 3 -X POST -H "$AUTH" -H "Content-Type: application/octet-stream" \
      --data-binary @"$1" "https://uploads.github.com/repos/$REPO/releases/$RELEASE_ID/assets?name=$2" >/dev/null && return 0
    echo "Yükleme denemesi $i başarısız: $2"; sleep $((i * 15))
  done
}
finish() {
  echo "=== Bitiş: $1 ($(date -u)) ==="
  for f in best_model.pt per_class.json rapor_fungi.md temperature.txt; do upload "$OUT/$f" "$f"; done
  echo "$1" > /work/durum.txt
  upload "$LOG" egitim.log
  upload /work/durum.txt "$1.txt"
  curl -sS -X DELETE -H "Authorization: Bearer $RP_KEY" "https://api.runpod.io/v2/pods/$RUNPOD_POD_ID" || true
  sleep 600
}

echo "=== Başlangıç: $(date -u), GPU: $(nvidia-smi --query-gpu=name,memory.total --format=csv,noheader) ==="
echo "CPU: $(nproc), disk: $(df -h /work | tail -1)"
RELEASE_ID=$(curl -sS -H "$AUTH" "$API/releases/tags/$RUN_TAG" | python -c "import sys,json; print(json.load(sys.stdin)['id'])")

python -c "import torch,sys; sys.exit(0 if torch.cuda.is_available() else 1)" || finish gpuyok
# Kapsayıcı başladı: iş akışının "sunucu başlamadı" denetimi bunu bekler (ilk ilerleme.log 10 dk sonra gelir)
date -u > /work/basladi.txt; upload /work/basladi.txt basladi.txt

( while true; do sleep 600
    tail -n 60 "$LOG" | tr '\r' '\n' | tail -n 40 > /work/ilerleme.log
    for ID in $(curl -sS -H "$AUTH" "$API/releases/$RELEASE_ID/assets" | python -c "import sys,json; print(' '.join(str(a['id']) for a in json.load(sys.stdin) if a['name']=='ilerleme.log'))"); do
      curl -sS -X DELETE -H "$AUTH" "$API/releases/assets/$ID" >/dev/null; done
    upload /work/ilerleme.log ilerleme.log
  done ) &

pip install -q timm requests pillow numpy || finish hata

# Ana paketleri (temizlik.py'nin bilgisayara indirdikleri) paralel indir
mkdir -p $FUNGILENS_KOK/veri && cd $FUNGILENS_KOK/veri
curl -sS -H "$AUTH" "$API/releases/tags/egitim-verisi" | python -c "
import sys,json
for a in json.load(sys.stdin)['assets']:
    n=a['name']
    if n.startswith(('veri-inat-', 'veri-ft.tar.part-', 'veri-yama', 'gbif-veri-')): print(a['url'], n, a['size'])" > liste.txt
echo "Paket sayısı (ana + yama + GBIF): $(wc -l < liste.txt)"
t0=$(date +%s)
# Yavaş internetli sunucu bekçisi (E-11 dersi: 157 GB bir sunucuda 3 saatte indi, eğitime 2 tur kaldı):
# 6 dakikada 10 GB'ın altında kaldıysa (< ~28 MB/sn; normal sunucuda ~30 GB iner) başka sunucu istenir.
( sleep 360; G=$(du -sm . | cut -f1); echo "İndirme hızı: 6 dakikada $G MB"
  if [ "$G" -lt 10000 ]; then echo "Sunucunun interneti yavaş, başka sunucu isteniyor"; touch /work/yavas; pkill -f "xargs -P 8"; pkill -f "retry-all-errors"; fi ) &
# Kopan bağlantılar kaldığı yerden sürdürülür; boyutu tutmayan paketler 6 tura kadar yeniden indirilir
for TUR in 1 2 3 4 5 6; do
  [ -f /work/yavas ] && break
  awk '{print $1, $2, $3}' liste.txt | while read -r U N S; do
    [ -f "$N" ] && [ "$(stat -c %s "$N")" = "$S" ] || echo "$U $N"; done > eksik.txt
  [ -s eksik.txt ] || break
  echo "İndirme turu $TUR: $(wc -l < eksik.txt) paket"
  cat eksik.txt | xargs -P 8 -n 2 sh -c 'curl -sSL --http1.1 --retry 8 --retry-all-errors --retry-delay 5 -C - -H "$0" -H "Accept: application/octet-stream" "$1" -o "$2" || echo "kesildi: $2"' "$AUTH" || true
  # xargs ile parametre sırası: $0=AUTH, $1=url, $2=ad
done
[ -f /work/yavas ] && finish gpuyok
[ -s eksik.txt ] && { echo "İndirilemeyen paketler:"; cat eksik.txt; finish hata; }
echo "İndirme bitti: $(( ($(date +%s) - t0) / 60 )) dk, $(du -sh . | cut -f1)"

cd /work
if [ "$ISLEM" = "temizlik" ] || [ "$ISLEM" = "mikroskop" ] || [ "$ISLEM" = "mikroskop2" ] || [ "$ISLEM" = "mantaryok" ] || [ "$ISLEM" = "mantarfiltre" ]; then
  # Veri temizliği: son modeli (pc-egitim/best_model.pt) bütün eğitim fotoğraflarından geçirir,
  # etiketiyle çelişen fotoğrafları listeler (temizlik_sonuc.csv.gz, ozet.txt, inceleme.html)
  mkdir -p /work/kod && cd /work/kod
  for f in temizlik.py mikroskop_tara.py mikroskop2.py mantar_yok_tara.py mantar_filtre.py mantaryok_etiket.csv haric.csv; do curl -sSL "https://raw.githubusercontent.com/$REPO/main/training/$f" -o $f || finish hata; done
  pip install -q timm pillow numpy requests open_clip_torch scikit-learn || finish hata
  mkdir -p $FUNGILENS_KOK/model_temizlik
  MID=$(curl -sS -H "$AUTH" "$API/releases/tags/pc-egitim" | python -c "import sys,json; print([a['url'] for a in json.load(sys.stdin)['assets'] if a['name']=='best_model.pt'][0])")
  curl -sSL -H "$AUTH" -H "Accept: application/octet-stream" "$MID" -o $FUNGILENS_KOK/model_temizlik/best_model.pt || finish hata
  export TEMIZLIK_IS=48
  BETIK=temizlik.py; [ "$ISLEM" = "mikroskop" ] && BETIK=mikroskop_tara.py
  [ "$ISLEM" = "mantaryok" ] && BETIK=mantar_yok_tara.py
  if [ "$ISLEM" = "mantarfiltre" ]; then
    BETIK=mantar_filtre.py; mkdir -p $FUNGILENS_KOK/temizlik
    CID=$(curl -sS -H "$AUTH" "$API/releases/tags/denetim" | python -c "import sys,json; print([a['url'] for a in json.load(sys.stdin)['assets'] if a['name']=='mantardegil_sonuc.csv.gz'][0])")
    curl -sSL -H "$AUTH" -H "Accept: application/octet-stream" "$CID" -o $FUNGILENS_KOK/temizlik/mantardegil_sonuc.csv.gz || finish hata
  fi
  if [ "$ISLEM" = "mikroskop2" ]; then
    BETIK=mikroskop2.py; mkdir -p $FUNGILENS_KOK/temizlik
    CID=$(curl -sS -H "$AUTH" "$API/releases/tags/denetim" | python -c "import sys,json; print([a['url'] for a in json.load(sys.stdin)['assets'] if a['name']=='mikroskop_sonuc.csv.gz'][0])")
    curl -sSL -H "$AUTH" -H "Accept: application/octet-stream" "$CID" -o $FUNGILENS_KOK/temizlik/mikroskop_sonuc.csv.gz || finish hata
  fi
  if python $BETIK; then
    for f in temizlik_sonuc.csv.gz ozet.txt inceleme.html mikroskop_sonuc.csv.gz mikroskop_ozet.txt mikroskop_inceleme.html mikroskop2_sonuc.csv.gz mikroskop2_ozet.txt mikroskop2_ornek.html mantardegil_sonuc.csv.gz mantardegil_ozet.txt mantardegil_inceleme.html mantarfiltre_sonuc.csv.gz mantarfiltre_ozet.txt mantarfiltre_kontrol.html; do upload "$FUNGILENS_KOK/temizlik/$f" "$f"; done
    finish basarili
  else finish hata; fi
  exit 0
fi
curl -sSL "https://raw.githubusercontent.com/$REPO/main/training/egit_pc.py" -o egit_pc.py || finish hata
# Eğitim, GitHub işinin süresi dolmadan bitsin (sonuçların yüklenmesi için 25 dk pay)
export EGITIM_BITIS=$(( DEADLINE - 30 * 60 ))  # sonuçların yüklenmesi için 30 dk pay
if [ "$DENEME" = "1" ]; then python egit_pc.py --deneme && finish basarili || finish hata
else
  # Hız bekçisi: sunucu yavaşsa (ör. disk/CPU darboğazı) eğitimi bırakıp başka sunucu istenir
  ( while sleep 120; do
      # Yalnız 400. adımdan sonraki hız satırları sayılır (adım 1/10/50 satırları ısınma nedeniyle yavaştır)
      # (E-10b dersi: yavaş sunucuda 8 satır birikmesi saatler sürüyordu; artık 3 satır yeter)
      tr '\r' '\n' < "$LOG" | grep -oE "adım [0-9]+/[0-9]+ +[0-9]+ foto/sn" | awk '{split($2,a,"/"); if (a[1]>=400) print $3}' > /work/hiz.txt
      # Çok yavaş sunucu (50 foto/sn altı) 200. adımda tek ölçümle bırakılır (E-11c dersi: 13 foto/sn'de 400. adıma ulaşmak 20 dk sürdü)
      C=$(tr '\r' '\n' < "$LOG" | grep -oE "adım [0-9]+/[0-9]+ +[0-9]+ foto/sn" | awk '{split($2,a,"/"); if (a[1]>=200) print $3}' | tail -n 1)
      if [ -n "$C" ] && [ "$C" -lt 50 ]; then echo "Sunucu çok yavaş ($C foto/sn), başka sunucu isteniyor"; pkill -f train_fungi.py; pkill -f egit_pc.py; finish gpuyok; fi
      N=$(wc -l < /work/hiz.txt); [ "$N" -ge 3 ] || continue
      H=$(tail -n 3 /work/hiz.txt | awk '{s+=$1} END {print int(s/NR)}')
      if [ "$H" -lt 150 ]; then echo "Sunucu yavaş ($H foto/sn), başka sunucu isteniyor"; pkill -f train_fungi.py; pkill -f egit_pc.py; finish gpuyok; fi
    done ) &
  python egit_pc.py && finish basarili || { grep -q "Sunucu yavaş\|Sunucu çok yavaş" "$LOG" && sleep 900; finish hata; }
fi
