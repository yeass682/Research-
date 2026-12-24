# deep(): adds trims, equipment, towing, missing ratings and "sources differ" notes to vehicles the atlas already had
import json,re
import core,auto as A
from auto import *
PWX={}
BEF=json.load(open('/tmp/claude-0/s/476234644542/scratchpad/v232/kbb_before.json'));NEWKD={k:v for k,v in KD.items() if k not in BEF}
PWX_ALL=json.load(open('/tmp/claude-0/s/476234644542/scratchpad/v232/pw.json'))
for r in json.load(open('/tmp/claude-0/s/476234644542/scratchpad/v232/pw.json')): PWX.setdefault(r[0],[]).append(r)
ENM,OLDDIFF=json.load(open('/tmp/claude-0/s/476234644542/scratchpad/v232/en.json'))[:2];OLDDIFF=set(OLDDIFF)
OLDX={'ford/bronco-sport/2021':['Base','Big Bend','Outer Banks'],'ford/edge/2011':['SE','SEL','Limited'],'ford/fusion/2006':['SE','SEL'],
'chevrolet/trailblazer/2006':['LS','LS (extended)','LT','LT (extended)'],'chevrolet/impala/2006':['LS','LT'],'chevrolet/impala/2000':['Base'],'chevrolet/equinox/2018':['L','LS','LT','Premier'],
'gmc/acadia/2017':['SL','SLE-1','SLE-2','SLT-1'],'gmc/acadia/2020':['SL','SLE','SLT'],'jeep/cherokee/2017':['Sport','Latitude','75th Anniversary','Limited'],'jeep/compass/2017':['Sport','Latitude','High Altitude Edition'],
'jeep/cherokee/1996':['Country','Sport'],'jeep/cherokee/1999':['Sport','Classic','Limited'],'lincoln/nautilus/2019':['Base','Select','Reserve'],'mitsubishi/outlander/2019':['ES','SE','LE','SEL'],'hyundai/tucson/2019':['SE','Value'],
'kia/sorento/2021':['LX','S'],'subaru/outback/2015':['2.5i','2.5i Premium','2.5i Limited'],'volvo/xc60/2022':['B5 Momentum','B5 R-Design','B5 Inscription'],'volkswagen/touareg/2011':['VR6','VR6 Lux','VR6 Executive'],
'honda/accord/2018':['LX','Sport','EX','EX-L','Touring'],'honda/accord/1998':['DX'],'honda/civic/2012':['Natural Gas'],'honda/civic/2016':['LX','EX'],'honda/cr-v/2017':['LX'],'toyota/camry/2007':['CE','LE','SE','XLE'],
'chevrolet/traverse/2018':['L','LS','LT','Premier','High Country'],'dodge/grand-caravan/2008':['SXT']}
LOG=[];LINK=[];SEENDEEP=[];OVER=[]
def lab(e):
    """'4-Cyl, EcoBoost, Turbo, 2.0 Liter' -> '2.0L EcoBoost turbo four'"""
    if not e: return ''
    d=re.search(r'(\d\.\d)',e);d=d[1]+'L ' if d else ''
    n='four' if '4-Cyl' in e else 'three' if '3-Cyl' in e else 'five' if '5-Cyl' in e else 'V6' if 'V6' in e else 'V8' if 'V8' in e else 'V10' if 'V10' in e else 'boxer six' if 'H6' in e else 'six' if '6-Cyl' in e else ''
    q=[]
    if re.search('EcoBoost',e): q.append('EcoBoost')
    if re.search('Diesel|Dsl',e): q.append('turbo-diesel')
    elif re.search(r'T(win|T)\b.*?T(ur|r)b|, TT\b|Twin',e): q.append('twin-turbo')
    elif re.search(r'Turbo|Trb|\d\.\d ?T\b',e): q.append('turbo')
    if re.search('S(u)?pr?c?h?a?r?ge?d|Sprchgd|Supercharged|Sprchg',e): q.append('supercharged')
    if re.search('Hybrid',e): q.append('hybrid')
    if 'eAssist' in e: q.append('eAssist')
    if 'NGV' in e: q.append('natural-gas')
    s=(d+' '.join(q+[n])).strip()
    return s if n else ('electric motor' if 'lectric' in e else s)
def deep(key,slugs,new=(),eras=(),skip=None,strip=None,skipy=(),drop=(),force={},wag=True,notow=(),trimsub=None,old={},cap=7800,towcat=None):
    if isinstance(slugs,str): slugs=[slugs]
    core.cur=dict(key=key,kbb=slugs[0],wiki=None);SEENDEEP.append(key)
    m=key.split('|')[2];strip=strip or [m];R=PWX.get(key,[]);assert R,key
    P={};pages=set();NEWR={};DF={};LISTED={}
    for sl in slugs:
        for k,v in NEWKD.items():
            s,y=k.rsplit('/',1);y=int(y)
            if s!=sl or y in skipy: continue
            pages.add(y)
            for c in v['cols']:
                hp,tq=num(c['hp']),num(c['tq'])
                if hp and not tq and any(num(q['hp'])==hp and num(q['tq']) for q in v['cols']): continue
                if not hp or (skip and re.search(skip,'%s h%d y%d'%(c['e'],hp,y))): continue
                if v.get('old'):
                    tl=OLDX.get(k) or old.get(y,[])
                    names=list(tl)
                    if not tl:
                        for t in v['names']:
                            if not t or t=='See Details' or re.match(r'^(Sport Utility|Sedan|Coupe|Hatchback|Minivan|Convertible|Wagon|Pickup|Van|Short Bed|Long Bed|Pick|Liftback) ?\w*$',t) or re.search(r' (Long|Short) Bed$',t): continue
                            t=clean(t,strip)
                            if not wag: t=re.sub(r' (Wagon|Convertible)$','',t)
                            if trimsub: t=trimsub(t)
                            if t and t!=m and t not in drop and t!='Base': LISTED.setdefault(y,[]).append((t,sl))
                else: names=[clean(c['t'] or '',strip)] if c['t'] else []
                names=[n for n in names if n not in drop]
                if not wag: names=[re.sub(r' (Wagon|Convertible)$','',t) for t in names]
                if trimsub: names=[trimsub(t) for t in names]
                L=lab(c['e'])
                # rating check
                rs=[r for r in R if r[2]<=y<=r[3]]
                same=[r for r in rs if r[4]==hp]
                if len({r[1] for r in same})>1:
                    d_=re.search(r'\d\.\d',c['e'] or '');dz=bool(re.search('Diesel|Dsl',c['e'] or ''))
                    s2=[r for r in same if d_ and d_[0] in (r[6] or '')+' '+ENM.get(r[1],'')]
                    pk={'gm:l8b':'eAssist' in (c['e'] or ''),'gm:l83':'eAssist' not in (c['e'] or ''),'gm:l84':'DFM' in (c['e'] or ''),'gm:l82':'DFM' not in (c['e'] or ''),'stellantis:ram57etorque':'eTorque' in (c['e'] or ''),'stellantis:hemi57':'eTorque' not in (c['e'] or ''),'gm:gen4':False,'gm:atlas42':False}
                    s3=[r for r in s2 if pk.get(r[1],True)]
                    if s3 and len({r[1] for r in s2})>1: s2=s3
                    if len({r[1] for r in s2})==1: same=s2
                    elif s2: LOG.append('AMB %s %d %d %s %s'%(key,y,hp,c['e'],sorted({r[1] for r in s2})));same=s2
                    else: LOG.append('AMB0 %s %d %d %s %s'%(key,y,hp,c['e'],sorted({r[1] for r in same})))
                eid=None
                if same:
                    eid=same[0][1]
                    if tq and all(r[5] and abs(r[5]-tq)>2 for r in same) and 'ybrid' not in c['e']: DF.setdefault((eid,same[0][2],hp),{}).setdefault((hp,tq),set()).add(y)
                else:
                    n=[q for q in new if re.search(q[2],'%s h%d'%(c['e'],hp)) and (len(q)<4 or q[3][0]<=y<=q[3][1])]
                    d=re.search(r'\d\.\d',c['e'] or '')
                    HY=re.compile(r':(ths|hy|ehev|vep4phev|t8)')
                    cand=[r for r in rs if bool(HY.search(r[1]))==('ybrid' in (c['e'] or '')) and (abs(r[4]-hp)<=.055*hp) and (d and d[0] in (r[6] or '')+' '+ENM.get(r[1],''))]
                    if (y,hp) in force: cand=[r for r in rs if r[1]==force[(y,hp)]]
                    if cand:
                        r=min(cand,key=lambda r:abs(r[4]-hp));eid=r[1];DF.setdefault((r[1],r[2],r[4]),{}).setdefault((hp,tq),set()).add(y)
                    elif n:
                        eid=n[0][0];L=n[0][1] or L;NEWR.setdefault((eid,L,hp,tq),{}).setdefault(y,([],sl))[0].extend(names)
                    else: LOG.append('MISS %s %d %d/%d %s'%(key,y,hp,tq,c['e']))
                if eid and hp:
                    for t in names or []: LINK.append((key,y,eid,hp,t,sl))
                if L:
                    for t in names or []: P.setdefault(y,[]).append((eid or '',L,hp,tq,t,num(c['tow']),sl))
                    if not names: P.setdefault(y,[]).append((eid or '',L,hp,tq,None,num(c['tow']),sl))
    ys=sorted(pages)
    def era(y):
        for a,b in eras:
            if a<=y<=b: return a,b
        return y,y
    for (eid,lb,hp,tq),d in NEWR.items():
        out=[]
        for y in sorted(d):
            a,b=era(y);i=ys.index(y);prv=[p for p in ys[:i] if p>=a];nx=[p for p in ys[i+1:] if p<=b]
            y1=y if prv else a
            y2=(nx[0]-1 if nx[0] in d else y) if nx else b
            if (a,b)==(y,y) and ys[i+1:] and ys[i+1] in d and ys[i+1]-y<=6: y2=ys[i+1]-1
            ts=list(dict.fromkeys(d[y][0]))
            # never run over an existing row for the same engine
            for r in R:
                if r[1]==eid:
                    if r[2]>y and r[2]<=y2: y2=r[2]-1
                    if r[3]<y and r[3]>=y1: y1=r[3]+1
            if out and out[-1][2]==ts and out[-1][1]==y1-1: out[-1][1]=y2;out[-1][3].append(y)
            else: out.append([y1,y2,ts,[y],d[y][1]])
        for y1,y2,ts,pg,sl in out: row(eid,y1,y2,hp,tq,' / '.join(ts) if ts else m,lb,pg,slug=sl)
    for (eid,y1,h),q in DF.items():
        k='%s|%s|%d|%d'%(eid,m,y1,h)
        if any(o.startswith(eid+'|') and m.startswith(o.split('|')[1]) and o.endswith('|%d|%d'%(y1,h)) for o in OLDDIFF): continue
        a=[r for r in R if r[1]==eid and r[2]==y1 and r[4]==h][0]
        if all(abs(hh-h)<2 and (not a[5] or not tt or abs(tt-a[5])<=6) for hh,tt in q): continue
        gas=' That looks like the gas engine alone, without the electric motor.' if (re.search(r':(ths|vq35hev|g16h|i8hev)',eid) and max(hh for hh,_ in q)<h*.98) else ''
        DIFF[k]="The figure shown is %d hp%s. KBB's spec tables print %s."%(h,' / %d lb-ft'%a[5] if a[5] else '','; '.join('%d hp%s for %s'%(hh,' / %d lb-ft'%tt if tt else '',rng(yy)) for (hh,tt),yy in q.items()))+gas
    # towing
    T={}
    def towtext(R_,cap):
        g={}
        for r in R_:
            if r[5]: g.setdefault(r[5],[]).append(r)
        parts=[];tt_={}
        for t,rs in g.items():
            for r in rs: tt_.setdefault(r[4],set()).add(t)
        if any(len(q)>1 for q in tt_.values()): return '{:,} to {:,} lb depending on cab, bed, drive and trim'.format(min(g),max(g))
        for t,rs in sorted(g.items(),reverse=True):
            labs={r[1] for r in rs};other={r[1] for tt,q in g.items() if tt!=t for r in q}
            if len(g)==1 and len(rs)==len(R_): parts.append('{:,} lb'.format(t))
            elif not labs&other: parts.append('{:,} lb with the {}'.format(t,' or '.join(sorted(labs))))
            else:
                tn=list(dict.fromkeys(r[4] for r in rs if r[4]));on=[r[4] or '' for tt,q in g.items() if tt!=t for r in q]
                tok=[k for k in ('4Motion','4MOTION','SH-AWD','AWD') if len(tn)>3 and all(k in n for n in tn) and not any(k in n for n in on)]
                if tok: parts.append('{:,} lb for the {} trims'.format(t,tok[0]));continue
                if len(tn)>5: tn=list(dict.fromkeys(re.sub(r'(?<=.) (w/.*|\(.*)$','',n) for n in tn))
                parts.append('{:,} lb for the {}'.format(t,', '.join(tn[:8])) if tn else '{:,} lb'.format(t))
        return '; '.join(parts)
    for y in sorted(P):
        if notow is True or y in notow: continue
        if any(r[5] and r[5]>cap for r in P[y]): OVER.append((key,y,sorted({r[5] for r in P[y]})));continue
        sl_=[q for q in dict.fromkeys(r[6] for r in P[y]) if any(r[5] for r in P[y] if r[6]==q)]
        for q in sl_:
            tx=towtext([r for r in P[y] if r[6]==q],cap)
            if len(sl_)>1:
                nm=re.sub(r'^.*?((?:1500|2500|3500|e150|e250|e350|p?\d+)?-?(?:hd-)?(?:cargo|passenger|crew-cab|van)?)$',r'\1',q).strip('-').replace('-',' ')
                if nm: tx=nm.capitalize().replace('E1','E-1')+': '+tx
            T[(y,q)]=(tx,q)
    out=[]
    for (y,q_) in sorted(T):
        tx,sl=T[(y,q_)]
        p_=[o for o in out if o[2]==tx and o[3].rsplit('/',1)[0]==sl.rsplit('/',1)[0] and era(o[1])==era(y)!=(y,y)]
        if p_: p_[-1][1]=y;continue
        out.append([y,y,tx,sl])
    for q in out: NOTES.setdefault(key,[]).append([q[0],q[1],'Towing: '+q[2]+' (KBB spec table).',core._key(kurl(q[0],q[3]))])
    first={}
    for y in sorted(P):
        for r in P[y]:
            if r[4]: first.setdefault(r[4],[]).append((y,r))
    for y in sorted(LISTED):
        for t,sl in LISTED[y]:
            if t not in first or first[t][0][1][2]==0: first.setdefault(t,[]).append((y,('','',0,0,t,0,sl)))
    if first: A.AT[key]=first;A.ASTRIP[key]=(strip,slugs,wag,trimsub)
