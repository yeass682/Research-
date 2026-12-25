"""Muscle Car Club engine tables: year, engine, horsepower, torque -> torque fills and second sources"""
import json,re,collections
S='/tmp/claude-0/s/476234644542/scratchpad/v239/'
IX=json.load(open(S+'other/ix.json'))
G='gm|Chevrolet|';PO='gm|Pontiac|';OL='gm|Oldsmobile|';BU='gm|Buick|';F='ford|Ford|';M='ford|Mercury|';P='stellantis|Plymouth|';D='stellantis|Dodge|';C='stellantis|Chrysler|';A='stellantis|AMC|'
MAP={'pontiac-firebird':[PO+'Firebird'],'pontiac-firebird-1982-2002':[PO+'Firebird'],'plymouth-duster':[P+'Duster'],'ford-mustang':[F+'Mustang'],'chevrolet-camaro':[G+'Camaro'],'mercury-cougar':[M+'Cougar'],'pontiac-grand-prix':[PO+'Grand Prix'],
'chevrolet-nova':[G+'Chevy II / Nova'],'dodge-charger':[D+'Charger'],'oldsmobile-442':[OL+'4-4-2',OL+'Cutlass',OL+'Cutlass Supreme'],'chevelle-chevrolet':[G+'Chevelle'],'chevrolet-el-camino':[G+'El Camino'],'chevrolet-monte-carlo':[G+'Monte Carlo'],
'chevrolet-impala-ss':[G+'Impala'],'buick-gs':[BU+'Gran Sport',BU+'Skylark'],'buick-skylark':[BU+'Skylark'],'buick-riviera':[BU+'Riviera'],'buick-wildcat':[BU+'Wildcat'],'oldsmobile-toronado':[OL+'Toronado'],'pontiac-gto':[PO+'GTO'],
'second-generation-pontiac-le-mans':[PO+'Tempest / LeMans'],'pontiac-catalina-22':[PO+'Catalina'],'dodge-challenger':[D+'Challenger'],'dodge-dart':[D+'Dart (classic A-body)',D+'Demon'],'dodge-coronet':[D+'Coronet',D+'Coronet R/T',D+'Super Bee'],
'plymouth-barracuda':[P+'Barracuda'],'plymouth-road-runner':[P+'Road Runner'],'plymouth-gtx':[P+'GTX'],'chrysler-300':[C+'300 letter series'],'ford-fairlanetorino':[F+'Fairlane',F+'Torino'],'ford-galaxie':[F+'Galaxie'],
'ford-thunderbird':[F+'Thunderbird'],'ford-thunderbird-1977-2005':[F+'Thunderbird'],'mecury-cometcyclone':[M+'Comet',M+'Cyclone'],'amc-amx':[A+'AMX']}
Y=re.compile(r'^(19[4-9]\d|20[0-2]\d)(?:\s*[–-]\s*((?:19|20)?\d\d))?$')
def tab(u):
    t=re.sub(r'[\u00a0\u200b]',' ',open(S+'other/'+IX[u],encoding='utf8').read()).replace('*','').replace('\\','')
    L=[x.strip(' |') for l in t.split('\n') for x in l.split(' | ')];L=[x for x in L if x and not re.fullmatch(r'[-| ]+',x)];out=[]
    for i,l in enumerate(L):
        m=Y.match(l)
        if not m or i+3>=len(L): continue
        e,h,q=L[i+1:i+4]
        if not re.search(r'cid|cu|liter|L\b|ci\b',e,re.I) or not re.match(r'^[\d/ ,–-]+ ?(?:\(?\w*\)? ?)?(?:horsepower|hp|bhp)',h,re.I): continue
        a=int(m[1]);b=a if not m[2] else int(m[2]) if len(m[2])==4 else a//100*100+int(m[2])
        d=re.search(r'(?<!\d)(\d{3})(?!\d)',e);lit=re.search(r'(\d\.\d)',e)
        H=[int(x) for x in re.findall(r'\d{2,3}',h)];Q=[int(x) for x in re.findall(r'\d{2,3}',q)] if re.search(r'lb|ft',q,re.I) else []
        out.append(dict(a=a,b=b,e=e,d=int(d[1]) if d else 0,l=float(lit[1]) if lit else 0,H=H,Q=Q,raw=(l,e,h,q)))
    # year-by-year pages: a heading with the year, then "Engines: 350 V8 145 bhp @ 4000 rpm, 255 lb-ft @ 2400 rpm."
    t2='\n'.join(l.strip() for l in t.split('\n'))
    HD=[(m.start(),int(m[1]) ) for m in re.finditer(r'(?:^|\n)#{0,4} ?(19[5-9]\d) [A-Z][^\n]{3,60}(?=\n)',t2)]
    for m in re.finditer(r'(?<!\d)(\d{3}) ?(?:cid |CID )?((?:V8|V6|I6)[^.;@\n]{0,40}?)(\d{2,3}) ?bhp(?: ?@ ?[\d,]+ ?(?:rpm)?)?, ?(\d{3}) ?lb-ft',t2):
        y=[h for p,h in HD if p<m.start()]
        if y: out.append(dict(a=y[-1],b=y[-1],e=m[1]+' '+m[2],d=int(m[1]),l=0,H=[int(m[3])],Q=[int(m[4])],raw=(y[-1],m[0])))
    return out
def cid(r):
    s=r['t']+' ';q=[int(x) for x in re.findall(r'(?<![\d,$.])(\d{3})(?= ?(?:cu|cid|CID|V8|V-8|V6|six|Six|HO|H\.O|Hi|Turbo|Windsor|Cleveland|Cobra|two|four|SD|E/C|Super|small|big|HEMI|Hemi|Magnum|wedge|Boss|Police|Rocket|inline|Slant|Olds|TNT|Ram))',s)]
    return [x for x in q if 130<=x<=500 and x!=r['hp']]
def brl(s):
    s=s.lower()
    n=set()
    if re.search(r'1 ?bbl|one-barrel|1-?barrel',s): n.add(1)
    if re.search(r'2 ?bbl|2v\b|two-barrel|2-?barrel',s): n.add(2)
    if re.search(r'4 ?bbl|4v\b|four-barrel|4-?barrel',s): n.add(4)
    return n
if __name__=='__main__':
    R=json.load(open(S+'pw1.json'))['rows'];BY=collections.defaultdict(list)
    for r in R:
        if r['hp']: BY[r['k']].append(r)
    fill=collections.defaultdict(set);same={};bad=collections.defaultdict(set);n=0
    for u in IX:
        s=u.rstrip('/').split('/')[-1]
        if 'musclecarclub' not in u or s not in MAP: continue
        for k in MAP[s]:
            if k not in BY: print('NOVEH',k)
        T=tab(u);n+=len(T);print(s,len(T))
        for k in MAP[s]:
            for r in BY[k]:
                for x in T:
                    if not(x['a']<=r['a']<=x['b']) : continue
                    if r['hp'] not in x['H']: continue
                    c=cid(r);dl=[float(z) for z in re.findall(r'(\d\.\d)L',r['t']+' '+(r['n'] if not c else ''))]
                    okd=(x['d'] in c) if c and x['d'] else any(abs(z/61.02-x['l'])<.06 for z in c) if c and x['l'] else any(abs(z-(x['l'] or x['d']/61.02))<.06 for z in dl)
                    if not okd: continue
                    b1,b2=brl(r['t']),brl(x['e'])
                    if b1 and b2 and not b1&b2: continue
                    if len(x['Q'])==len(x['H']): q=x['Q'][x['H'].index(r['hp'])]
                    elif len(x['Q'])==1: q=x['Q'][0]
                    else: continue
                    key=(r['e'],k,r['a'],r['hp'])
                    if not r['tq']: fill[key].add((q,u))
                    elif q==r['tq']: same[(r['e'],k,r['a'],r['b'],r['hp'],r['tq'])]=('u'+u,r['a'])
                    else: bad[key+(r['tq'],r['s'][:60])].add(q)
    T=[]
    for k,v in fill.items():
        qs={q for q,_ in v}
        if len(qs)==1: T.append([*k,min(qs),'u'+min(u for _,u in v),'Muscle Car Club'])
        else: print('MANY',k,qs)
    print(n,'table rows; fills',len(T),'same',len(same),'differ',len(bad))
    for k,v in list(bad.items()): print('  D',k,v)
    json.dump([[*k,sorted(v)] for k,v in bad.items()],open(S+'mcc_bad.json','w'))
    json.dump(T,open(S+'mcc_fill.json','w'));json.dump([[list(k),[u,[y],'Muscle Car Club']] for k,(u,y) in same.items()],open(S+'mcc_same.json','w'))
