# One-off checker used for v180: compares Ford 2011-13 F-150 chart cells (pdftotext -bbox output) with batch 19. Paths at the top point at the session scratchpad; edit P before reuse.
import re,sys,csv,html
from collections import defaultdict
P='/tmp/claude-0/-home-user-Research-/4f000660-2808-5bba-92ad-a40b342fd3f2/scratchpad/pdf180/'
COLS=[('Regular Cab',126,'2WD'),('Regular Cab',145,'2WD'),('Regular Cab',126,'4WD'),('Regular Cab',145,'4WD'),
('SuperCab',145,'2WD'),('SuperCab',163,'2WD'),('SuperCab',133,'4WD'),('SuperCab',145,'4WD'),('SuperCab',163,'4WD'),
('SuperCrew',145,'2WD'),('SuperCrew',157,'2WD'),('SuperCrew',145,'4WD'),('SuperCrew',157,'4WD')]
def words(f):
    out=[]
    for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>',open(P+f).read()):
        out.append((float(m[1]),float(m[2]),float(m[3]),float(m[4]),html.unescape(m[5])))
    return out
res={}
for yr,f in [('2011','b2011.html'),('2012','b2012.html'),('2013','b2013.html')]:
    W=words(f)
    wb=[w for w in W if w[4]=='Wb']
    # header row: the y with 13 Wb
    ys=defaultdict(list)
    for w in wb: ys[round(w[1])].append(w)
    hy=[y for y,l in ys.items() if len(l)==13][0]
    hdr=sorted(ys[hy])
    nums=sorted([w for w in W if abs(w[1]-hdr[0][1])<1 and w[4].endswith('"')])
    centers=[(n[0]+h[2])/2 for n,h in zip(nums,hdr)]
    left=nums[0][0]-3
    # end of table: footnote line starting "(1)"
    foot=min(w[1] for w in W if w[4]=='(1)' and w[1]>hy)
    lines=defaultdict(list)
    for w in W:
        if hy+5<w[1]<foot-1: lines[round(w[1]*2)/2].append(w)
    eng=None;ax=None;g=None
    rows=[]
    for y in sorted(lines):
        l=sorted(lines[y])
        lw=[w for w in l if w[2]<left]
        vals=[w for w in l if w[0]>=left-1]
        txt=' '.join(w[4] for w in lw)
        m=re.match(r'^(\d\.\dL [\w-]+ V\d)\s*(.*)',txt)
        rest=txt
        if m: eng=m[1]; rest=m[2]
        else:
            m=re.match(r'^(\d\.\dL [\w-]+)\s+(V\d)\s*(.*)',txt)
            if m: eng=m[1]+' '+m[2]; rest=m[3]
        toks=rest.split()
        gc=None
        for t in toks:
            if re.match(r'^\d\.\d\d$',t): ax=t
            elif re.match(r'^\d\d,\d{3}',t): gc=t
        if gc: g=gc
        for v in vals:
            t=v[4]
            if t in('–','-'): continue
            c=(v[0]+v[2])/2
            i=min(range(13),key=lambda k:abs(centers[k]-c))
            rows.append((yr,eng,ax,g if gc else ('?'+str(g)),i,t,round(y)))
    res[yr]=rows
    for r in rows: print(r[0],r[1],r[2],r[3],COLS[r[4]],r[5])
from collections import Counter
chart=defaultdict(Counter); cg={}
for yr,rows in res.items():
    for (y,eng,ax,g,i,t,yy) in rows:
        cab,wb,dr=COLS[i]
        for part in t.split('/'):
            if not part: continue
            v=int(re.sub(r'\(.*','',part).replace(',',''))
            k=(y,eng[:4],cab,wb,dr,ax)
            chart[k][v]+=1
            if not g.startswith('?'): cg[(k,v)]=int(re.sub(r'\(.*','',g).replace(',',''))
data=defaultdict(Counter); dg={}
for x in csv.DictReader(open(sys.argv[1])):
    if 'F-150' not in x['site_key']: continue
    k=(x['model_year'],x['engine'][:4],x['cab'],int(x['bed'][:3]),x['drive'],x['axle'])
    v=int(x['towing_lb']); data[k][v]+=1
    m=re.search(r'GCWR (\d+)',x['notes']); dg[(k,v)]=int(m[1]) if m else None
bad=0
for k in sorted(set(chart)|set(data)):
    if chart[k]!=data[k]: bad+=1; print('VALUE',k,'chart',dict(chart[k]),'data',dict(data[k]))
for kv,g in cg.items():
    if kv in dg and dg[kv]!=g: bad+=1; print('GCWR',kv,g,dg[kv])
print('keys',len(set(chart)|set(data)),'chart cells',sum(sum(c.values()) for c in chart.values()),'data rows',sum(sum(c.values()) for c in data.values()),'mismatches',bad)
FN={'2011':{'2':'HD','3':'MTT','4':'LIM','5':'RAP'},'2012':{'2':'HD','3':'MTT','4':'LIM','5':'RAP'},'2013':{'3':'HD','4':'MTT','5':'LIM','6':'RAP'}}
def pk(s):
    o=set()
    if 'Heavy-Duty' in s: o.add('HD')
    if 'Max Trailer' in s: o.add('MTT')
    if 'Limited' in s or 'Harley' in s: o.add('LIM')
    if 'Raptor' in s: o.add('RAP')
    return frozenset(o)
cp=defaultdict(Counter)
for yr,rows in res.items():
    for (y,eng,ax,g,i,t,yy) in rows:
        cab,wb,dr=COLS[i]
        gf=set(re.findall(r'\((\d)\)',g))
        for part in t.split('/'):
            if not part: continue
            v=int(re.sub(r'\(.*','',part).replace(',',''))
            f=gf|set(re.findall(r'\((\d)\)',part))
            cp[(y,cab,wb,dr,ax,v)][frozenset(FN[y][n] for n in f if n in FN[y])]+=1
dp=defaultdict(Counter)
for x in csv.DictReader(open(sys.argv[1])):
    if 'F-150' not in x['site_key']: continue
    dp[(x['model_year'],x['cab'],int(x['bed'][:3]),x['drive'],x['axle'],int(x['towing_lb']))][pk(x['trim_or_package'])]+=1
n=0
for k in sorted(set(cp)|set(dp)):
    if cp[k]!=dp[k]: n+=1; print('PKG',k,dict(cp[k]),dict(dp[k]))
print('package mismatches',n)
