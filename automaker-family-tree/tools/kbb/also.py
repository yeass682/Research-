"""second sources: another site's saved page that prints the same figure for the same vehicle, engine size and model year"""
import json,re,collections,sys
S='/tmp/claude-0/s/476234644542/scratchpad/'
sys.path.insert(0,S+'gen/v229');import find,fact
D=json.loads(open(S+'v229/pw1.json').read());D=json.loads(D) if isinstance(D,str) else D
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
ENGA=[('ford:',['Ford_Modular_engine','Ford_EcoBoost_engine','Ford_Power_Stroke_engine','Ford_Cyclone_engine']),('stellantis:',['Chrysler_Pentastar_engine','Chrysler_Hemi_engine','Cummins_B_Series_engine']),('gm:',['General_Motors_LS-based_small-block_engine','General_Motors_Gemini_small-block_engine','GM_High_Feature_engine','GM_Ecotec_engine','Northstar_engine_series','Buick_V6_engine']),('toyota:',['Toyota_UR_engine','Toyota_GR_engine','Toyota_UZ_engine','Toyota_AR_engine','Toyota_ZR_engine','Toyota_AZ_engine']),('nissan:',['Nissan_VQ_engine','Nissan_VK_engine','Nissan_QR_engine']),('honda:',['Honda_J_engine','Honda_K_engine','Honda_R_engine','Honda_L_engine']),('hyundai:',['Hyundai_Lambda_engine','Hyundai_Theta_engine']),('bmw:',['BMW_N52','BMW_N54','BMW_N55','BMW_S55','BMW_B58','BMW_S58','BMW_B48']),('mercedes:',['Mercedes-Benz_M276_engine','Mercedes-Benz_M274_engine','Mercedes-Benz_M272_engine'])]
def name_in(k,l):
    m=k.split('|')[2];q=m.lower();low=l.lower()
    q=re.sub(r' (1500|2500|3500)(hd)?$| super duty$| chassis cab$','',q)
    if len(q)<2 or re.fullmatch(r'\d{1,3}',q): return False
    if re.search(r'(?<![\w-])'+re.escape(q)+r'(?![\w-])',low): return True
    return False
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
        else: C.setdefault(K,['w'+o['u'].split('/wiki/')[1]])
    json.dump([[list(k),v] for k,v in C.items()],open(S+'v229/also_const.json','w'),ensure_ascii=False)
    print(len(R),c,'conflicts',len(CONF));json.dump(OUT,open(S+'v229/also.json','w'))
    import random;random.seed(3)
    W=[(i,o) for i,o in OUT.items() if o['w']=='Wikipedia'];X=[(i,o) for i,o in OUT.items() if o['w']=='KBB']
    for i,o in random.sample(W,min(70,len(W))): r=R[i];print(r['k'],r['a'],r['b'],r['hp'],r['tq'],r['t'][:50],'<<',o['l'][:330])
    for i,o in random.sample(X,min(10,len(X))): r=R[i];print(r['k'],r['a'],r['b'],r['hp'],r['tq'],r['t'][:50],host(r['s']),'<<',o['u'],o['y'])
    json.dump(CONF,open(S+'v229/conf.json','w'))
