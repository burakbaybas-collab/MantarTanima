import numpy as np, glob, collections, subprocess, sys
def load(d):
    P=[];Y=[];O=[]
    for f in sorted(glob.glob(f'{d}/**/*.npz', recursive=True)):
        z=np.load(f); P.append(z['P']); Y+=list(z['Y']); O+=list(z['O'])
    return np.concatenate(P), np.array(Y), np.array(O)
lab_new=[l.strip() for l in open('lab_new.txt') if l.strip()]
lab_old=[l.strip() for l in open('lab_old.txt') if l.strip()]
Pn,Yn,On=load('new'); Po,Yo,Oo=load('old')
print('new',Pn.shape,'old',Po.shape, 'Y dtype', Yn.dtype, Yn[:3])
# Y: index or id?
def ids(Y,lab): return [lab[int(y)] if np.issubdtype(Y.dtype,np.integer) else str(y) for y in Y]
In=ids(Yn,lab_new); Io=ids(Yo,lab_old)
on={int(o):i for i,o in enumerate(On)}; oo={int(o):i for i,o in enumerate(Oo)}
common=[o for o in on if o in oo]
print('ortak gözlem',len(common))
an=bn=0; per=collections.defaultdict(lambda:[0,0,0]); wrongto=collections.Counter()
newset=set(lab_new)-set(lab_old)
for o in common:
    i,j=on[o],oo[o]; t=In[i]
    pn=lab_new[int(Pn[i][0].argmax())]; po=lab_old[int(Po[j][0].argmax())]
    an+=pn==t; bn+=po==t; per[t][0]+=1; per[t][1]+=pn==t; per[t][2]+=po==t
    if pn!=t: wrongto[pn]+=1
print(f'tek foto ortak: yeni %{100*an/len(common):.1f} eski %{100*bn/len(common):.1f}')
print('yeni modelin yanlışlarında en sık tahminler:', wrongto.most_common(25))
print('yanlışların yeni türe gitme oranı', sum(v for k,v in wrongto.items() if k in newset)/max(1,sum(wrongto.values())))
d=sorted(per.items(), key=lambda kv: (kv[1][1]-kv[1][2]))
print('en çok gerileyen:', [(k,v) for k,v in d[:25]])
# genus-level
g=lambda s:s.split('_')[0]
gn=sum(g(lab_new[int(Pn[on[o]][0].argmax())])==g(In[on[o]]) for o in common)
go=sum(g(lab_old[int(Po[oo[o]][0].argmax())])==g(In[on[o]]) for o in common)
print(f'cins düzeyi: yeni %{100*gn/len(common):.1f} eski %{100*go/len(common):.1f}')
# label order sanity: does new model predict shifted index? check argmax index offset
off=collections.Counter()
for o in common[:500]:
    i=on[o]; t=lab_new.index(In[i]); off[int(Pn[i][0].argmax())-t]+=1
print('indeks farkı dağılımı', off.most_common(8))
fp=collections.Counter(); tp=collections.Counter(); tot=collections.Counter()
for o in on:
    i=on[o]; t=In[i]; p=lab_new[int(Pn[i][0].argmax())]
    if t in newset: tot[t]+=1; tp[t]+=p==t
    if p in newset and p!=t: fp[p]+=1
print('YENI_TUR_ANALIZ')
for s in sorted(newset, key=lambda s:-fp[s]):
    print(f'{s}\tyanlış_çekme={fp[s]}\ttest_doğru={tp[s]}/{tot[s]}')
