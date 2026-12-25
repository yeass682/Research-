"""second sources: another site's saved page that prints the same figure for the same vehicle, engine size and model year"""
import json,re,collections,sys
S='/tmp/claude-0/s/476234644542/scratchpad/'
sys.path.insert(0,S+'gen/v237');import find,fact
D=json.loads(open(S+'v237/pw1.json').read());D=json.loads(D) if isinstance(D,str) else D
K=json.load(open(S+'v225/kbb.json'));R=D['rows']
host=lambda u:'kbb' if 'kbb.com/' in u else 'wiki' if 'wikipedia' in u else (u.split('/')[2] if u.startswith('http') else '')
num=lambda x:int((re.match(r'[\d,]+',x or '') or ['0'])[0].replace(',','') or 0)
def disp(s):
    q={round(float(x),1) for x in re.findall(r'(?<![\d.])(\d{1,2}\.\d)\d?(?=[ -]?(?:L\b|[Ll]it))',s)}
    q|={round(int(x)/61.024,1) for x in re.findall(r'(?<!\d)(\d{3}) (?:cu ?in|cid|CID)',s)}
    return q
SL=collections.defaultdict(set);WA=collections.defaultdict(set)
for r in R:
    if host(r['s'])=='kbb':
        m=re.search(r'kbb\.com/([^/]+/[^/]+)/\d{4}',r['s'])
        if m: SL[r['k']].add(m[1])
    if host(r['s'])=='wiki': WA[r['k']].add(r['s'].split('#')[0])
for k,us in D['ti'].items():
    for u in us:
        m=re.search(r'kbb\.com/([^/]+/[^/]+)/\d{4}',u)
        if m: SL[k].add(m[1])
        if 'wikipedia' in u: WA[k].add(u.split('#')[0])
MAP={'ford|Ford|F-150': ['ford/f150-supercrew-cab', 'ford/f150-super-cab'], 'gm|Chevrolet|Silverado 1500': ['chevrolet/silverado-1500-crew-cab', 'chevrolet/silverado-1500-extended-cab'], 'stellantis|Ram|1500': ['ram/1500-crew-cab'], 'stellantis|Dodge|Ram 1500': ['dodge/ram-1500-quad-cab', 'dodge/ram-1500-club-cab'], 'gm|GMC|Sierra 1500': ['gmc/sierra-1500-crew-cab', 'gmc/sierra-1500-extended-cab'], 'stellantis|Jeep|Grand Cherokee': ['jeep/grand-cherokee'], 'stellantis|Jeep|Wrangler': ['jeep/wrangler'], 'stellantis|Dodge|Durango': ['dodge/durango'], 'ford|Ford|Ranger': ['ford/ranger-super-cab', 'ford/ranger-supercrew'], 'toyota|Toyota|Tacoma': ['toyota/tacoma-xtracab', 'toyota/tacoma-double-cab'], 'toyota|Toyota|4Runner': ['toyota/4runner'], 'toyota|Toyota|Tundra': ['toyota/tundra-access-cab', 'toyota/tundra-crewmax'], 'gm|Chevrolet|Suburban': ['chevrolet/suburban-1500', 'chevrolet/suburban'], 'gm|Chevrolet|Tahoe': ['chevrolet/tahoe'], 'gm|GMC|Yukon': ['gmc/yukon'], 'gm|Cadillac|Escalade': ['cadillac/escalade'], 'stellantis|Dodge|Dakota': ['dodge/dakota-club-cab', 'dodge/dakota-quad-cab', 'dodge/dakota-crew-cab'], 'ford|Ford|F-350 Super Duty': ['ford/f350-super-duty-crew-cab'], 'ford|Ford|F-250 Super Duty': ['ford/f250-super-duty-crew-cab'], 'gm|Chevrolet|Colorado': ['chevrolet/colorado-crew-cab'], 'gm|GMC|Canyon': ['gmc/canyon-crew-cab'], 'toyota|Toyota|Sequoia': ['toyota/sequoia'], 'ford|Ford|Expedition': ['ford/expedition'], 'nissan|Nissan|Frontier': ['nissan/frontier-crew-cab'], 'nissan|Nissan|Titan': ['nissan/titan-crew-cab'], 'gm|Chevrolet|Corvette': ['chevrolet/corvette'], 'ford|Ford|Mustang': ['ford/mustang'], 'gm|Chevrolet|Camaro': ['chevrolet/camaro'], 'stellantis|Dodge|Challenger': ['dodge/challenger'], 'stellantis|Dodge|Charger': ['dodge/charger']}
for k,v in MAP.items():
    for x in v:
        for q in SL: SL[q].discard(x)
    SL[k].update(v)
# a page name belongs to one vehicle only
own=collections.Counter(s for v in SL.values() for s in v)
KY=collections.defaultdict(dict)
for q,v in K.items():
    s,y=q.rsplit('/',1);KY[s][int(y)]=v
AR={}
def arts(k):
    if k not in AR:
        _,b,m=k.split('|');L=[u for u in WA[k] if find.files(u.split('/wiki/')[1])]
        if not L:
            for t in (b+'_'+m,m):
                t=t.replace(' ','_')
                if find.files(t) and (t!=m or b.lower() in (fact.T('https://en.wikipedia.org/wiki/'+t) or '')[:1500].lower()): L=['https://en.wikipedia.org/wiki/'+t];break
        AR[k]=L
    return AR[k]
W='https://en.wikipedia.org/wiki/'
# generation articles: vehicle, article, model years the whole article covers (None = years must be printed)
GEN={}
def G_(t,span,*ks):
    for k in ks: GEN.setdefault(k,[]).append((W+t,span))
f='ford|Ford|';FS=lambda *a:[f+x for x in a]
G_('Ford_F-Series_(tenth_generation)',(1997,2003),f+'F-150');G_('Ford_F-Series_(eleventh_generation)',(2004,2008),f+'F-150');G_('Ford_F-Series_(twelfth_generation)',(2009,2014),f+'F-150');G_('Ford_F-Series_(thirteenth_generation)',(2015,2020),f+'F-150');G_('Ford_F-Series_(fourteenth_generation)',(2021,2027),f+'F-150')
G_('Ford_Super_Duty',None,*FS('F-250 Super Duty','F-350 Super Duty','F-450 Super Duty','F-250','F-350','F-450 Chassis Cab','F-550 Chassis Cab'))
for t,k in [('Toyota_Tundra','toyota|Toyota|Tundra'),('Toyota_Tacoma','toyota|Toyota|Tacoma'),('Toyota_4Runner','toyota|Toyota|4Runner'),('Toyota_Sequoia','toyota|Toyota|Sequoia'),('Nissan_Titan','nissan|Nissan|Titan'),('Dodge_Dakota','stellantis|Dodge|Dakota'),('Jeep_Grand_Cherokee','stellantis|Jeep|Grand Cherokee'),('Ford_Expedition','ford|Ford|Expedition'),('Ford_Explorer','ford|Ford|Explorer'),('Ford_Excursion','ford|Ford|Excursion'),('Dodge_Durango','stellantis|Dodge|Durango'),('Chevrolet_Tahoe','gm|Chevrolet|Tahoe'),('Chevrolet_Tahoe','gm|GMC|Yukon'),('Cadillac_Escalade','gm|Cadillac|Escalade'),('Chevrolet_Avalanche','gm|Chevrolet|Avalanche'),('Chevrolet_Silverado','gm|Chevrolet|Silverado 1500'),('Chevrolet_Silverado','gm|GMC|Sierra 1500'),('Chevrolet_Silverado','gm|Chevrolet|Silverado 2500HD'),('Chevrolet_Silverado','gm|GMC|Sierra 2500HD'),('Chevrolet_Silverado','gm|Chevrolet|Silverado 3500HD'),('Chevrolet_Silverado','gm|GMC|Sierra 3500HD'),('Ram_pickup','stellantis|Ram|1500'),('Ram_pickup','stellantis|Dodge|Ram 1500'),('Ram_pickup','stellantis|Dodge|Ram 2500'),('Ram_pickup','stellantis|Dodge|Ram 3500'),('Ram_pickup','stellantis|Ram|2500'),('Ram_pickup','stellantis|Ram|3500')]: G_(t,None,k)
G_('Jeep_Wrangler_(JK)',(2007,2018),'stellantis|Jeep|Wrangler');G_('Jeep_Wrangler_(JL)',(2018,2027),'stellantis|Jeep|Wrangler');G_('Jeep_Gladiator_(JT)',(2020,2027),'stellantis|Jeep|Gladiator')
# engine-family articles: the line itself must also name the model
ENGA=[('ford:',['Ford_Modular_engine','Ford_EcoBoost_engine','Ford_Power_Stroke_engine','Ford_Cyclone_engine','Ford_straight-six_engine','Ford_Windsor_engine','Ford_335_engine','Ford_385_engine','Ford_Cologne_engine','Ford_Vulcan_engine']),('stellantis:',['Chrysler_Pentastar_engine','Chrysler_Hemi_engine','Cummins_B_Series_engine','Chrysler_PowerTech_engine','Chrysler_LA_engine','Chrysler_Slant-6_engine','AMC_straight-6_engine']),('gm:',['General_Motors_LS-based_small-block_engine','General_Motors_Gemini_small-block_engine','GM_High_Feature_engine','GM_Ecotec_engine','Northstar_engine_series','Buick_V6_engine','General_Motors_Atlas_engine','Chevrolet_90°_V6_engine','Detroit_Diesel_V8_engine','Chevrolet_big-block_engine','Chevrolet_Turbo-Thrift_engine']),('toyota:',['Toyota_UR_engine','Toyota_GR_engine','Toyota_UZ_engine','Toyota_AR_engine','Toyota_ZR_engine','Toyota_AZ_engine','Toyota_RZ_engine','Toyota_VZ_engine','Toyota_TR_engine','Toyota_R_engine','Toyota_Dynamic_Force_engine']),('nissan:',['Nissan_VQ_engine','Nissan_VK_engine','Nissan_QR_engine','Nissan_VG_engine','Nissan_KA_engine']),('honda:',['Honda_J_engine','Honda_K_engine','Honda_R_engine','Honda_L_engine']),('hyundai:',['Hyundai_Lambda_engine','Hyundai_Theta_engine']),('bmw:',['BMW_N52','BMW_N54','BMW_N55','BMW_S55','BMW_B58','BMW_S58','BMW_B48']),('mercedes:',['Mercedes-Benz_M276_engine','Mercedes-Benz_M274_engine','Mercedes-Benz_M272_engine'])]
def name_in(k,l):
    m=k.split('|')[2];q=m.lower();low=l.lower()
    q=re.sub(r' (1500|2500|3500)(hd)?$| super duty$| chassis cab$','',q)
    if len(q)<2 or re.fullmatch(r'\d{1,3}',q): return False
    if re.search(r'(?<![\w-])'+re.escape(q)+r'(?![\w-])',low): return True
    return False
# Chrysler's own 2018 powertrain sheet: vehicle -> (displacement, hp, lb-ft)
STLA18='https://s3.amazonaws.com/chryslermedia.iconicweb.com/mediasite/specs/2018_SafetyTech_Powertraint641i1orq14ps4jdtgubuok1bk.pdf'
q_='stellantis|'
S18={q_+'Ram|2500':[(6.7,350,660),(6.7,370,800),(6.4,410,429),(5.7,383,400)],q_+'Ram|3500':[(6.7,350,660),(6.7,370,800),(6.7,385,900),(6.4,410,429),(6.4,370,429),(5.7,383,400)],q_+'Ram|1500':[(5.7,395,410),(3.6,305,269),(3.0,240,420)],
q_+'Dodge|Durango':[(6.4,475,470),(5.7,360,390),(3.6,293,260),(3.6,295,260)],q_+'Jeep|Grand Cherokee':[(6.4,475,470),(6.2,707,645),(5.7,360,390),(3.6,295,260),(3.0,240,420)],
q_+'Dodge|Challenger':[(6.4,485,475),(6.2,808,717),(6.2,840,770),(6.2,707,650),(5.7,372,400),(5.7,375,410),(3.6,305,268)],q_+'Dodge|Charger':[(6.4,485,475),(6.2,707,650),(5.7,370,395),(3.6,292,260),(3.6,300,264)],
q_+'Chrysler|300':[(5.7,363,394),(3.6,292,260),(3.6,300,264)],q_+'Chrysler|Pacifica':[(3.6,287,262)],q_+'Dodge|Grand Caravan':[(3.6,283,260)],q_+'Dodge|Journey':[(3.6,283,260),(2.4,173,166)],q_+'Jeep|Wrangler':[(3.6,285,260),(2.0,270,295)],
q_+'Ram|ProMaster':[(3.6,280,260),(3.0,174,295)],q_+'Ram|ProMaster City':[(2.4,178,174)],q_+'Jeep|Cherokee':[(3.2,271,239),(2.4,184,171)],q_+'Jeep|Compass':[(2.4,180,175)],q_+'Jeep|Renegade':[(2.4,180,175),(1.4,160,184)],q_+'FIAT|500X':[(2.4,180,175),(1.4,160,184)],q_+'FIAT|500L':[(1.4,160,184)]}
CS={int(y):[tuple(x[:2]) for x in v] for y,v in json.load(open(S+'v237/cs.json')).items()}
CS.update({1953:[(150,223)],1954:[(150,223)],1955:[(195,260)],1956:[(225,270)]})  # read by hand from the saved pages
BNK='https://bennetts.co.uk/bikesocial/news-and-views/features/bikes/history-of-the-yamaha-yzf-r1';VDU='https://www.visordown.com/features/general/yamaha-r1-evolution-yamaha’s-iconic-flagship-sportsbike'
HANDS={('yamaha:r1i4',2007,180):(VDU,'Visordown'),('tata:lr25d',1986,85):(W+'Land_Rover_Defender','Wikipedia'),('tata:deftd5',1998,122):(W+'Land_Rover_Defender','Wikipedia'),('tata:deftd5',2003,122):(W+'Land_Rover_Defender','Wikipedia'),('tata:rover35',1987,134):(W+'Land_Rover_Defender','Wikipedia'),('ford:six240',1969,150):('https://econoline.org/engine.php','econoline.org'),('ford:six240',1965,150):(W+'Ford_straight-six_engine','Wikipedia')}
OUT={};CONF=[]
c=collections.Counter()
ROMAN=re.compile(r'(?<!\d)(1[89]\d\d|20\d\d)(?: ?[–-] ?(\d{4}|\d\d|present))?')
def spans(l):
    o=[]
    for m in ROMAN.finditer(l):
        a=int(m[1]);z=m[2];b=a if not z else 2027 if z=='present' else int(z) if len(z)==4 else a//100*100+int(z);o.append((a,b))
    return o
WL={}
def wl(u):
    if u not in WL:
        t=fact.T(u) or '';H=[];X=[]
        for l in t.split('\n'):
            l=re.sub(r'\s+',' ',l).strip()
            m=re.match(r'(#+) (.*)',l)
            if m: H=[x for x in H if x[0]<len(m[1])]+[(len(m[1]),m[2])]
            elif re.search(r'\d (?:hp|bhp|horsepower)',l):
                y=next((spans(x[1]) for x in reversed(H) if spans(x[1])),[])
                X.append((l,y,' > '.join(x[1] for x in H)))
        WL[u]=X
    return WL[u]
for r in R:
    h=host(r['s']);
    if not h: continue
    d=disp(r['t']+' '+r['n'].split(' ')[0]+' '+r['n']) if not disp(r['t']) else disp(r['t'])
    ev=r['f']=='e'
    if h!='kbb':
        hit=[];oth=[]
        for s in SL[r['k']]:
            if own[s]>1: continue
            for y,v in KY[s].items():
                if not(r['a']<=y<=min(r['b'],2027)): continue
                for col in v['cols']:
                    cd=disp(col['e']);hp=num(col['hp']);tq=num(col['tq'])
                    if not hp or not(d and cd and d&cd): continue
                    if hp==r['hp'] and (not r['tq'] or not tq or tq==r['tq']): hit.append((y,s))
                    else: oth.append((y,s,hp,tq))
        if hit:
            y,s=min(hit);ys=sorted({a for a,_ in hit if _==s});OUT[r['i']]=dict(u='https://www.kbb.com/%s/%d/specs/'%(s,y),w='KBB',y=ys);c['kbb']+=1;continue
        if oth: CONF.append((r['k'],r['e'],r['a'],r['b'],r['hp'],r['tq'],r['t'][:60],h,sorted(set((o[0],o[2],o[3]) for o in oth))[:6]))
    if r['i'] not in OUT and (r['e'],r['a'],r['hp']) in HANDS and host(HANDS[r['e'],r['a'],r['hp']][0])!=h:
        u_,w_=HANDS[r['e'],r['a'],r['hp']];assert host(u_)!=h;OUT[r['i']]=dict(u=u_,w=w_);c['hand']+=1;continue
    if r['i'] not in OUT and r['k'] in S18 and r['a']<=2018<=r['b'] and h!='s3.amazonaws.com':
        if any(x in d and hp==r['hp'] and (not r['tq'] or tq==r['tq']) for x,hp,tq in S18[r['k']]): OUT[r['i']]=dict(u=STLA18,w="Chrysler's 2018 powertrain sheet",y=[2018]);c['sheet']+=1;continue
    if r['i'] not in OUT and r['k']=='gm|Chevrolet|Corvette' and h!='corvettestory.com':
        yy=[y for y in range(r['a'],r['b']+1) if (r['hp'],r['tq']) in CS.get(y,[])]
        if yy: OUT[r['i']]=dict(u='https://corvettestory.com/specs/%d-Corvette-specs-options.php'%yy[0],w='CorvetteStory',y=yy);c['cs']+=1;continue
    if h!='wiki' and r['i'] not in OUT:
        fuel=lambda x:bool(re.search('iesel|Duramax|Cummins|Power ?Stroke',x))
        L=[(u,None,0) for u in arts(r['k'])]+[(u,sp,0) for u,sp in GEN.get(r['k'],[])]+[(W+t,None,1) for p,ts in ENGA if r['e'].startswith(p) for t in ts]
        seen=set()
        for u,fb,nm in L:
            if (u,nm) in seen: continue
            seen.add((u,nm));ok=0
            for l,hy,hd in wl(u):
                if len(l)>420 and not l.startswith('|'): continue
                if not re.search(r'(?<![\d.,])%d ?(?:hp|bhp|horsepower)'%r['hp'],l): continue
                if r['tq'] and not re.search(r'(?<![\d.])%s ?(?:lb|ft|pound)'%('%d'%r['tq'] if r['tq']<1000 else '(?:%d|%d,%03d)'%(r['tq'],r['tq']//1000,r['tq']%1000)),l): continue
                ld=disp(l)
                if not(d and (d&ld if ld else d&disp(hd))): continue
                if nm and not name_in(r['k'],l): continue
                if fuel(r['t']+r['n'])!=fuel(l+hd): continue
                sg=[g for g in re.split(r'\||<br>|;',l) if re.search(r'(?<![\d.,–-])%d ?(?:hp|bhp|horsepower)'%r['hp'],g)]
                if not sg: continue
                lab=[z for g in sg for z in spans(g) if z[1]>=1960]
                if r['tq']:
                    tg=[g for g in re.split(r'\||<br>|;',l) if re.search(r'(?<![\d.–-])%s ?(?:lb|ft|pound)'%('%d'%r['tq'] if r['tq']<1000 else '(?:%d|%d,%03d)'%(r['tq'],r['tq']//1000,r['tq']%1000)),g)]
                    if not tg: continue
                    tl=[z for g in tg for z in spans(g) if z[1]>=1960]
                    if tl and not any(a<=r['a'] and b>=min(r['b'],2026) for a,b in tl): continue
                SP=re.compile('Saleen|Roush|Foose|Shelby|Hennessey|Callaway|Lingenfelter|Tuscany|Harley')
                if set(SP.findall(r['t']))!=set(SP.findall(l)) and SP.search(r['t']): continue
                if r['k']=='gm|Saturn|Sky': continue
                sp=lab or [z for z in spans(l) if z[1]>=1960]
                sp=sp or ([fb] if fb else hy)
                if any(a<=r['a'] and b>=min(r['b'],2026) for a,b in sp): ok=l+' [section: '+hd+'] years %s'%sp
            if ok: OUT[r['i']]=dict(u=u,w='Wikipedia',l=ok[:380]);c['wiki']+=1;break
def yrs(L):
    L=sorted(set(L));return str(L[0]) if len(L)==1 else ' and '.join(map(str,L)) if len(L)==2 else ', '.join(map(str,L[:-1]))+' and '+str(L[-1])
if __name__=='__main__':
    byi={r['i']:r for r in R};C={}
    for i,o in OUT.items():
        r=byi[i];K=(r['e'],r['k'],r['a'],r['b'],r['hp'],r['tq'])
        if o['w']=='KBB': m=re.match(r'https://www.kbb.com/(.+)/(\d+)/specs/',o['u']);C.setdefault(K,['k'+m[1]+'@'+m[2],yrs(o['y'])])
        elif o['w']=='Wikipedia': C.setdefault(K,['w'+o['u'].split('/wiki/')[1]])
        else: C.setdefault(K,['u'+o['u'],yrs(o['y']) if o.get('y') else '',o['w']])
    for k_,v_ in json.load(open(S+'v237/odsame.json')): C.setdefault(tuple(k_),[v_[0],yrs(v_[1]),v_[2]])
    json.dump([[list(k),v] for k,v in C.items()],open(S+'v237/also_const.json','w'),ensure_ascii=False)
    print(len(R),c,'conflicts',len(CONF));json.dump(OUT,open(S+'v237/also.json','w'))
    import random;random.seed(3)
    W=[(i,o) for i,o in OUT.items() if 'l' in o];X=[(i,o) for i,o in OUT.items() if o['w']=='KBB']
    for i,o in random.sample(W,min(70,len(W))): r=R[i];print(r['k'],r['a'],r['b'],r['hp'],r['tq'],r['t'][:50],'<<',o['l'][:330])
    for i,o in random.sample(X,min(10,len(X))): r=R[i];print(r['k'],r['a'],r['b'],r['hp'],r['tq'],r['t'][:50],host(r['s']),'<<',o['u'],o['y'])
    json.dump(CONF,open(S+'v237/conf.json','w'))
