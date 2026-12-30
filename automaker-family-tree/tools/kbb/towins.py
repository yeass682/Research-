# v241: turn the tow rows into one compact script for the page, after checking the conventional rows already on it
import json,sys,re,subprocess,io,contextlib
V='/tmp/claude-0/s/476234644542/scratchpad/v241/'
sys.argv=['x'];_buf=io.StringIO()
with contextlib.redirect_stdout(_buf): exec(open(V+'tow241.py').read())
assert 'different 0' in _buf.getvalue() and 'missing here 0' in _buf.getvalue()
OLD=json.load(open(V+'tow_old.json'))
bad=0
g_=lambda t:(re.search(r'GCWR ([\d,]+)',t) or ['',''])[1]
tot=0
for y,mm,e,l,t,cb,d,w,h,fn in CV:
    for m in mm.split('/'):
        if '2011'==y and mm=='F-250/F-350' and m=='F-350': continue
        o=OLD['ford|Ford|'+m+' Super Duty'].get(y);tot+=1
        if not any(r['w']==w and r['d']==d and r['c']==cb and g_(r['t'])==g_(t) for r in o[0]['r']): bad+=1;print('CV not on page',y,m,t,cb,d,w,fn)
print('conventional rows not on the page',bad,'of',tot)
ST=[];IX={}
def s(x):
    if x not in IX: IX[x]=len(ST);ST.append(x)
    return IX[x]
MD={2005:'2005',2011:'2011',2013:'2013',2014:'2014',2015:'2015',2016:'2016'}
SD="Ford's Super Duty towing guide: maximum trailer weight by engine, axle ratio, cab, bed and drive, with each row's gross combined weight rating (GCWR). The conventional figures are the same with weight-carrying and weight-distributing hitches, measured to SAE J2807. Where a row has a gooseneck limit, it stands next to the fifth-wheel limit."
def bn(k,y):
    m=k.split('|')[2]
    if m=='Bronco': return "Ford's 1995 Bronco sales brochure: maximum trailer weight and gross combined weight rating (GCWR) by engine and transmission."
    if y>2020:
        x=''
        if m=='F-350 Super Duty': x=" For single-rear-wheel trucks the first printed limit is shown, and the small print gives the limits with other tires."
        return SD+x
    g="Ford's %d RV & Trailer Towing Guide: maximum trailer weight by engine, axle ratio, body and drive, with each row's gross combined weight rating (GCWR)."%y
    if 'Chassis Cab' in m: return g+(" The figures assume a body of about 875 to 1,000 lb behind the cab." if y>=2015 else " The figures assume a body of 1,000 lb behind the cab.")+" No hitch is fitted at the factory."
    if m in('E-Series','Expedition'): return g+' The higher limits need a weight-distributing hitch.'
    return g
def nm(k,y):
    if 'Bronco' in k:return 'Ford 1995 Bronco brochure'
    return 'Ford %d Super Duty Towing Guide'%y if y>2020 else 'Ford %d RV & Trailer Towing Guide'%y
D=[]
for (k,y),L in sorted(OUT.items(),key=lambda x:(x[0][0],int(x[0][1]))):
    y=int(y);u=BR if 'Bronco' in k else U.get(str(y))
    old=OLD.get(k,{}).get(str(y))
    if not L: continue
    assert u,(k,y)
    rows=[[s(r[0]),s(r[1]),s(r[2]),s(r[3]),s(r[4]),s(r[5]),r[6],s(r[7] or ''),r[8] or 0] for r in L]
    assert len({tuple(r) for r in rows})>=len(rows)-0 or print('dupes',k,y,len(rows)-len({tuple(r) for r in rows}))
    rows=[list(x) for x in dict.fromkeys(tuple(r) for r in rows)]
    add={(2011,'F-250 Super Duty'):" Ford prints the F-250 figure for single-rear-wheel fifth-wheel towing and says the F-350's is within 200 lb.",(2011,'F-350 Super Duty'):" For single-rear-wheel fifth-wheel towing Ford prints only the F-250 figure and says the F-350's is within 200 lb."}.get((y,k.split('|')[2]),'')
    D.append([k,y,1 if old else 0,nm(k,y),u,add if old else bn(k,y),rows])
    print(k.split('|')[2],y,'ADD to' if old else 'new',len(rows),sorted({r[7] for r in L}),old and [b['sn'] for b in old])
js=json.dumps({'s':ST,'d':D},ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
open(V+'tow.js','w').write("""<script id="v241-tow">
/* v241: tow charts from Ford's 2005, 2011 and 2013 to 2016 RV & Trailer Towing Guides, the 2023 to 2026 Super Duty guides and the 1995 Bronco brochure. Rows point into a shared word list to keep the page small. */
(function(){const P=%s,T=window.TOW_CONFIGS=window.TOW_CONFIGS||{};
P.d.forEach(([k,y,add,sn,u,bn,R])=>{const r=R.map(a=>({e:[P.s[a[0]]],l:P.s[a[1]],t:P.s[a[2]],c:P.s[a[3]],b:P.s[a[4]],d:P.s[a[5]],x:a[8],w:a[6],n:'',h:P.s[a[7]]})),t=T[k]=T[k]||{};
 if(add){const b=t[y][0];b.r.forEach(q=>{q.h=q.h||'Conventional';});b.r=b.r.concat(r);b.bn=(b.bn||'').replace('Super Duty conventional chart','Super Duty conventional and fifth-wheel charts')+bn;}
 else t[y]=[{s:'research',sn,sw:'',u,ok:'yes',inf:'',bn,r}];});
})();
</script>
"""%js)
print('blocks',len(D),'rows',sum(len(d[6]) for d in D),'KB',len(js)//1024)
