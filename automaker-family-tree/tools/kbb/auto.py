# auto(): builds rows, towing notes and trim equipment from the parsed KBB pages (v225/kbb.json)
import json,re
import core
from core import *
KD=json.load(open('/tmp/claude-0/s/476234644542/scratchpad/v225/kbb.json'))
FE=json.load(open('/tmp/claude-0/s/476234644542/scratchpad/v225/feat.json'))
CABS=r'(crew-cab|quad-cab|double-cab|extended-cab|xtracab|king-cab|access-cab|crewmax|supercrew|super-cab|cab-plus|spacecab|cargo|passenger|passenger-van|van)'
TAG={'chevrolet/express-1500-passenger':'1500 Passenger','chevrolet/express-1500-cargo':'1500 Cargo','chevrolet/express-2500-cargo':'2500 Cargo','chevrolet/express-2500-passenger':'2500 Passenger','chevrolet/express-3500-cargo':'3500 Cargo','gmc/savana-1500-cargo':'1500 Cargo','gmc/savana-2500-cargo':'2500 Cargo',
'ford/e150-cargo':'E-150 Cargo','ford/econoline-e150-cargo':'E-150 Cargo','ford/transit-150-van':'150 Van','ford/transit-250-van':'250 Van','ford/transit-350-passenger-van':'350 Passenger','mercedes-benz/sprinter-2500-cargo':'2500 Cargo','ram/promaster-1500-cargo':'1500 Cargo','ford/transit-connect-passenger':'Passenger'}
def _pre(sl):
    m=sl.split('/')[1];a=[m]
    q=m
    while re.search('-'+CABS+'$',q): q=re.sub('-'+CABS+'$','',q);a.append(q)
    return [re.compile('^'+re.escape(x).replace(r'\-','[ -]?')+r'(?= |$)',re.I) for x in a]
def fixname(t,sl):
    if not t or t=='See Details': return t
    o=t
    for r in _pre(sl):
        if r.match(t): t=r.sub('',t,1).strip();break
    t=re.sub(r'^(Crew Cab|Quad Cab|Double Cab|CrewMax) ','',t)
    t=re.sub(r' \((\d{4})\.5\)',r'',t)
    if sl in TAG:
        q=re.sub(r'( ?\bVan)?( \dD)?$','',t);q=re.sub(r' ?w/ ?(RWB|LWB|\d+" WB)','',q)
        t=(TAG[sl]+' '+q).strip()
    return t or 'Sport Utility'
SPLIT=json.load(open('/tmp/claude-0/s/476234644542/scratchpad/v232/newslugs.json'))
for _k,_v in KD.items():
    _s=_k.rsplit('/',1)[0]
    if _s not in SPLIT: continue
    _v['names']=[fixname(t,_s) for t in _v['names']]
    for c in _v['cols']:
        if c['t'] and c['t']!='ALL': c['t']=fixname(c['t'],_s)
def num(x):
    m=re.match(r'([\d,]+)',x or '');return int(m[1].replace(',','')) if m else 0
BODY=r'(Sport Utility Pickup|Sport Utility Pick|Pick|Sport Utility|SUV|Sedan|Coupe|Hatchback Coupe|Hatchback|Minivan|Minvan|Van|Pickup|Wagon|Convertible|Spyder Convertible)( \dD)?( \d( \d/\d)? ?ft)?$'
def clean(n,strip):
    n=n.strip();b=''
    n=re.sub(r'\s+',' ',n)
    for s in strip:
        if n.lower().startswith(s.lower()+' ') or n.lower()==s.lower(): n=n[len(s):].strip();break
    if re.search(r'Convertible( 2D)?$',n): b=' Convertible'
    elif re.search(r'(?<!Cross )Wagon( \dD)?$',n): b=' Wagon'
    n=re.sub(BODY,'',n).strip();n=re.sub(r'\bHatchback$','',n).strip()
    n=re.sub(r'\bExtended$','(extended)',n)
    if n=='' : return 'Base' if not b else ('Convertible' if 'Conv' in b else 'Wagon')
    return n+b
MISSED=[]
def auto(key,slugs,wiki,about,engines,eras,note=None,gens=None,ident=None,strip=None,old={},wag=True,tw=True,skipy=(),drop=(),x='',trimsub=None):
    if isinstance(slugs,str): slugs=[slugs]
    veh(key,slugs[0],wiki,about,note,gens,ident)
    m=key.split('|')[2]; strip=strip or [m]
    LST=[]
    P={}  # year -> list of (eid,etxt,hp,tq,trim,tow,slug)
    for sl in slugs:
        for k,v in KD.items():
            s,y=k.rsplit('/',1);y=int(y)
            if s!=sl or y in skipy: continue
            for c in v['cols']:
                hp,tq=num(c['hp']),num(c['tq'])
                if not hp: 
                    continue
                e=None
                for eid,lab,pat,*yr in engines:
                    if yr and not(yr[0]<=y<=yr[1]): continue
                    if re.search(pat,'%s h%d'%(c['e'],hp)): e=(eid,lab);break
                if not e: MISSED.append((key,y,c['e'],hp));continue
                if v.get('old'):
                    tl=old.get(y)
                    if tl is None: tl=v['names']
                    elif isinstance(tl,str): tl=[tl]
                    names=[('' if re.match(r'^(Sport Utility|Sedan|Coupe|Hatchback|Minivan|Convertible|Wagon|Pickup) ?\w*$',t) else t) if t!='See Details' else None for t in tl]
                    names=[clean(t,strip) for t in names if t is not None]
                    if y in old: #LISTED: names on the page whose engine it does not say
                        for t in v['names']:
                            if not t or t=='See Details' or re.match(r'^(Sport Utility|Sedan|Coupe|Hatchback|Minivan|Convertible|Wagon|Pickup|Van) ?\w*$',t): continue
                            t=clean(t,strip)
                            if not wag: t=re.sub(r' (Wagon|Convertible)$','',t)
                            if trimsub: t=trimsub(t)
                            if t and t not in names and t not in drop and t!='Base' and t!=m: LST.append((y,('','',0,0,t,0,sl)))
                else: names=[clean(c['t'] or '',strip)]
                for t in names:
                    if not wag: t=re.sub(r' (Wagon|Convertible)$','',t)
                    if trimsub: t=trimsub(t)
                    if t in drop: continue
                    P.setdefault(y,[]).append((e[0],e[1],hp,tq,t,num(c['tow']),sl))
    ys=sorted(P);assert ys,(key,'no pages')
    segs={}
    for y in ys:
        g={}
        for r in P[y]: g.setdefault((r[0],r[1],r[2],r[3]),[]).append(r)
        for k,rs in g.items():
            ts=list(dict.fromkeys(r[4] for r in rs))
            if len(ts)>1 and 'Base' in ts: ts=['Base']+[t for t in ts if t!='Base']
            segs.setdefault(k,{})[y]=(ts,rs[0][6])
    def era(y):
        for a,b in eras:
            if a<=y<=b: return a,b
        raise Exception((key,y,'no era'))
    allpages=ys
    for (eid,lab,hp,tq),d in segs.items():
        yy=sorted(d);out=[]
        for y in yy:
            a,b=era(y);i=allpages.index(y)
            prv=[p for p in allpages[:i] if p>=a];nx=[p for p in allpages[i+1:] if p<=b]
            y1=y if prv else a
            if nx: y2=nx[0]-1 if nx[0] in d else y
            else: y2=b
            ts,sl=d[y]
            if out and out[-1][2]==ts and out[-1][1]==y1-1: out[-1][1]=y2;out[-1][3].append(y)
            else: out.append([y1,y2,ts,[y],sl])
        for y1,y2,ts,pg,sl in out:
            row(eid,y1,y2,hp,tq,' / '.join(ts),lab,pg,slug=sl,x=x)
    # towing
    if tw:
        T={}
        for y in ys:
            g={}
            for r in P[y]:
                if r[5]: g.setdefault(r[5],[]).append(r)
            if not g: continue
            tot={r[1] for r in P[y]}
            parts=[]
            for t,rs in sorted(g.items(),reverse=True):
                labs={r[1] for r in rs}
                if len(g)==1 and len({r[4] for r in rs})==len({r[4] for r in P[y]}): parts.append('{:,} lb'.format(t));continue
                other={r[1] for tt,q in g.items() if tt!=t for r in q}
                if not labs&other: parts.append('{:,} lb with the {}'.format(t,' or '.join(sorted({short(l) for l in labs}))))
                else: parts.append('{:,} lb for the {}'.format(t,', '.join(dict.fromkeys(r[4] for r in rs))))
            T[y]=('; '.join(parts),P[y][0][6])
        prev=None
        for y in sorted(T):
            tx,sl=T[y]
            if prev and prev[2]==tx and era(prev[1])==era(y): prev[1]=y;continue
            prev=[y,y,tx,sl]
            NOTES.setdefault(key,[]).append(prev)
        for q in NOTES.get(key,[]):
            if len(q)==4 and not q[2].startswith('Towing'): 
                q[2]='Towing: '+q[2]+' (KBB spec table).';q[3]=core._key(kurl(q[0],q[3]))
    # trims
    first={}
    for y in ys:
        for r in P[y]: first.setdefault(r[4],[]).append((y,r))
    for y,r in LST:
        if r[4] not in first or first[r[4]][0][1][2]==0: first.setdefault(r[4],[]).append((y,r))
    AT[key]={t:v for t,v in first.items()};ASTRIP[key]=(strip,slugs,wag,trimsub)
    core.cur['P']=P
AT={};ASTRIP={}
def short(l): return re.sub(r'(,| four-cylinder|\().*$','',l).strip()
SKIPF={'Child Door Locks','Emergency & Security Services','Child Seat Anchors','Remote Keyless Entry','Cruise Control','Traction Control','Power Windows','Hands Free Phone','Satellite Radio','Side Airbags','Anti-Lock Brakes','Driver Airbag','Passenger Airbag','Stability Control','Air Conditioning','Integrated Garage Door Opener'}
LOW={'Leather Seats':'leather seats','Dual Power Front Seats':'two power front seats',"Power Driver's Seat":"power driver's seat",'Navigation System':'navigation','Heated Seats':'heated seats','Rear Entertainment System':'rear entertainment','Leather-Wrapped Steering Wheel':'leather-wrapped wheel','Leather Wrapped Steering Wheel':'leather-wrapped wheel'}
def fl(f): 
    if f in LOW: return LOW[f]
    w=f.split(' ');return ' '.join(a if a.isupper() or re.search(r'\d|[a-z][A-Z]',a) else a.lower() for a in w)
def finish_trims():
    """Factual trim text from the pages: engine by year, plus equipment from KBB's grid."""
    n=0
    for key,T in AT.items():
        strip,slugs,wag,ts=ASTRIP[key];m=key.split('|')[2]
        have={(t['t'].lower()):t for t in TRIMS.get(key,[])}
        for t,v in T.items():
            ysx=sorted({y for y,_ in v});sl=v[0][1][6]
            eq=equip(key,t,sl,ysx,strip,wag,ts)
            mt=[q for k,q in have.items() if k==t.lower() or k==re.sub(r' (Convertible|Wagon|Coupe)$','',t).lower()]
            if mt:
                q=mt[0]
                if eq and 'eq' not in q: q['eq'],q['es']=eq
                continue
            if all(r[2]==0 for _,r in v):
                yy=sorted({y for y,_ in v});TRIMS.setdefault(key,[]).append({'t':t,'y':[yy[0],yy[-1]],'d':"On KBB's %s trim list."%rng(yy),'s':core._key(kurl(yy[0],sl))});n+=1;continue
            v=[q for q in v if q[1][2]]
            # engine phrase
            by={}
            for y,r in v: by.setdefault((short(r[1]),r[2]),[]).append(y)
            ph='; '.join('%s (%d hp) in %s'%(e,h,rng(yy)) if len(by)>1 else '%s, %d hp'%(e,h) for (e,h),yy in by.items())
            if t in('Base','Convertible','Wagon'):
                tt={'Base':'Base','Convertible':'Convertible','Wagon':'Wagon'}[t]
                d=("The regular %s without a separate trim name. "%m if t=='Base' else "The %s without a separate trim name. "%t.lower())+ph[0].upper()+ph[1:]+'.'
            else: tt=t;d=ph[0].upper()+ph[1:]+'.'
            lo,hi=span(key,t,ysx)
            q={'t':tt,'y':[lo,hi],'d':d,'s':core._key(kurl(ysx[0],sl))}
            if eq: q['eq'],q['es']=eq
            TRIMS.setdefault(key,[]).append(q);n+=1
    return n
def span(key,t,ysx):
    lo,hi=ysx[0],ysx[-1]
    for eid,rs in ROWS.items():
        for r in rs:
            if r[0].split(':')[-1]==key.split('|',1)[1] and t in r[5].split(' · ')[0].split(' / '): lo=min(lo,r[1]);hi=max(hi,r[2])
    return lo,hi
def rng(yy):
    yy=sorted(set(yy));return ', '.join(map(str,yy[:-1]))+(' and ' if len(yy)>1 else '')+str(yy[-1])
def equip(key,t,sl,ysx,strip,wag,ts):
    for y in ysx[::-1]:
        k='%s/%d'%(sl,y);v=KD.get(k);f=FE.get(k)
        if not v or v.get('old') or not f: continue
        idx=[i for i,c in enumerate(v['cols']) if norm(clean(c['t'] or '',strip),wag,ts)==t]
        if not idx: continue
        i=idx[0];n=v['n'];std=[];opt=[];na=[]
        for name,vals in f.items():
            if name in SKIPF or len(vals)!=n: continue
            if vals[i]=='Standard' and (n==1 or any(q!='Standard' for q in vals)): std.append(fl(name))
            elif vals[i]=='Optional': opt.append(fl(name))
        if n==1: std=std[:7]
        if not std and not opt: continue
        s=''
        if std: s+=('Standard: ' if n==1 else 'Standard here but not on every trim: ')+', '.join(std[:7])+'.'
        if opt: s+=(' ' if s else '')+'Optional: '+', '.join(opt[:6])+'.'
        return s+' (KBB, %d)'%y,core._key(kurl(y,sl))
    return None
def norm(t,wag,ts):
    if not wag: t=re.sub(r' (Wagon|Convertible)$','',t)
    return ts(t) if ts else t
