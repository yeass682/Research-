import sys,json,re,io,contextlib
sys.path.insert(0,'/tmp/claude-0/s/476234644542/scratchpad/gen/v238')
import core,g1
S='/tmp/claude-0/s/476234644542/scratchpad/'
O=json.load(open(S+'v238/opt.json'));K=json.load(open(S+'v225/kbb.json'));B=json.load(open(S+'v238/base_pw.json'))
R={}
for r in B: R.setdefault(r[0],[]).append((r[1],r[2],r[3],r[4]))
key={}
for e,L in core.ROWS.items():
    for r in L:
        v=r[0].split('|');
        for k in {x[0] for x in g1.MAP}:
            if k.split('|')[-2:]==v[-2:] : R.setdefault(k,[]).append((e,r[1],r[2],r[3]))
def nm(s): return re.sub('[^a-z0-9]','',s.lower())
sl={}
for k,s,_,_ in g1.MAP:
    for x in s: sl[x]=k
NK={}
for k in R: NK[(nm(k.split('|')[1]),nm(k.split('|')[2]))]=k
n=0
for pg in sorted(O):
    v=O[pg];s,y=pg.rsplit('/',1);y=int(y);mk,mo=s.split('/')
    k=sl.get(s) or NK.get((nm(mk),nm(mo)))
    if not k:
        c=[q for (a,b),q in NK.items() if a==nm(mk) and (b.startswith(nm(mo)) or nm(mo).startswith(b))]
        k=c[0]+'?' if c else None
    if not k: continue
    have=[r for r in R.get(k.rstrip('?'),[]) if r[1]<=y<=r[2]]
    miss=[h for h in sorted({v['lo'],v['hi']}) if not any(abs(r[3]-h)<=max(2,.012*h) for r in have)]
    if miss:
        n+=1;print(pg,'=>',k.split('|',1)[1],'MISS',miss,'| range %d-%d'%(v['lo'],v['hi']),'; '.join(v['eng']),'| have',' '.join('%s:%d'%(r[0].split(':')[1],r[3]) for r in have))
print(n)
