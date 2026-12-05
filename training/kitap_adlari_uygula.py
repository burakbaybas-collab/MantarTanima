"""Türkçe adları Sesli vd. (2020) Türkiye Mantarları Listesi'ne göre uygular.
Ana ad = kitaptaki ad; eski ad farklıysa diğer adlara taşınır."""
import re, sys
SP='app/src/main/assets/species.tsv'; KT='training/tr_adlari_kitap.tsv'
# bu oturumda kitaptan eklenen geçici adlar (eski ad sayılmaz)
GECICI={'Kavuklu Kızıl Mantarı','Kestane Mantarı','Küt Kızıl Mantarı','Tavşanpufu Mantarı','Yaz Meteliği Mantarı',
        'Narin Paraşütmantarı','Nazlı Kukulcuk Mantarı','Dalgalı Başdöndüren Mantarı'}
def norm(s):
    s=s.replace('İ','i').replace('I','ı').lower()
    s=re.sub(r'(mantarları|mantarı|mantari|mantar)','',s)
    return re.sub(r'[^a-zçğıöşü]','',s)
kit={}
for l in open(KT,encoding='utf-8').read().splitlines()[1:]:
    if l.strip(): i,a,_=l.split('\t'); kit[i]=a
L=open(SP,encoding='utf-8').read().split('\n'); h=L[0].split('\t')
ti,oi=h.index('turkish_name'),h.index('other_names'); out=[L[0]]; n=0; seen=set()
for l in L[1:]:
    f=l.split('\t')
    if f and f[0] in kit:
        seen.add(f[0]); yeni=kit[f[0]]; eski=f[ti]
        diger=[x.strip() for x in f[oi].split(',') if x.strip()]
        if eski and eski not in GECICI and norm(eski)!=norm(yeni) and all(norm(eski)!=norm(d) for d in diger):
            diger.insert(0,eski)
        diger=[d for d in diger if norm(d)!=norm(yeni)]
        if f[ti]!=yeni or f[oi]!=', '.join(diger): n+=1
        f[ti]=yeni; f[oi]=', '.join(diger)
    out.append('\t'.join(f))
# istisnalar (kitap adı yerine yerleşik ad)
import os
EX='training/tr_adlari_istisna.tsv'
if os.path.exists(EX):
    ex={}
    for l in open(EX,encoding='utf-8').read().splitlines()[1:]:
        if l.strip(): i,a,d,_=l.split('\t'); ex[i]=(a,d)
    for k,l in enumerate(out):
        f=l.split('\t')
        if f and f[0] in ex: f[ti],f[oi]=ex[f[0]]; out[k]='\t'.join(f)
open(SP,'w',encoding='utf-8').write('\n'.join(out))
eksik=set(kit)-seen
print('güncellenen:',n,'| bulunamayan id:',sorted(eksik))
