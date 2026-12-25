import json,re,importlib,collections
for m in ['g1','g2','g3']: importlib.import_module(m)
import auto,post;auto.finish_trims();post.clean()
import deep
C=json.load(open('../../v238/cand.json'));OUT=collections.defaultdict(list);why=collections.Counter();left=[]
nz=lambda s:re.sub(r'\s+',' ',s.lower().replace('’',"'")).strip()
DL=collections.defaultdict(lambda:collections.defaultdict(set))
for key,y,eid,hp,t,sl in deep.LINK: DL[key,nz(t)][eid,hp].add(y)
DISP=[];NEAR=[];NAME=[];SOLE=[]
HAND={('stellantis|Dodge|Power Wagon','Power Wagon (crew cab only)'):[('hemi57',383,2010,2010),('ram57hd',383,2011,2013),('hemi64hd',410,2014,2024),('hemi64hd',405,2025,2026)],('stellantis|Dodge|Power Wagon','Tradesman, SLT and Laramie Power Wagon'):[('hemi64hd',410,2014,2018)],('stellantis|Dodge|Power Wagon','Power Wagon (own trim level)'):[('hemi64hd',410,2019,2024),('hemi64hd',405,2025,2026)],('stellantis|Dodge|Power Wagon','Tradesman with Power Wagon Package'):[('hemi64hd',410,2019,2024),('hemi64hd',405,2025,2026)],('stellantis|Dodge|Power Wagon','75th Anniversary Edition'):[('hemi64hd',410,2021,2021)],
('stellantis|Dodge|Durango','Rallye'):[('pent',295,2014,2014)],('stellantis|Dodge|Durango','Express'):[('pent',290,2011,2011)],('stellantis|Dodge|Durango','Heat'):[('pent',290,2011,2011)],('stellantis|Dodge|Durango','Citadel'):[('pent',290,2011,2011),('hemi57',360,2011,2011)],
('stellantis|Dodge|Ram 1500','ST'):[('pt37',210,2009,2009),('pt47',310,2009,2009),('hemi57',390,2009,2009)],('stellantis|Dodge|Ram 1500','SLT'):[('pt47',310,2009,2009),('hemi57',390,2009,2009)],('stellantis|Dodge|Ram 1500','Laramie'):[('hemi57',390,2009,2009)],
('stellantis|Ram|1500','R/T'):[('hemi57',395,2013,2014)],('ford|Ford|F-150','Lobo'):[('coyote',400,2025,2026)],('stellantis|Dodge|Power Wagon','Power Wagon with Cummins diesel'):[('c67',430,2027,2027)],
('gm|Chevrolet|Suburban','Task Force Suburban'):[('sbc265',145,1955,1959),('sbc283',155,1955,1959)],('gm|Chevrolet|K5 Blazer','M1009 CUCV'):[('lh6',135,1983,1987)]}
D_='tata|Defender|Defender (classic)';V_='gm|Chevrolet|Corvette';E_='ford|Ford|E-Series'
HAND.update({(D_,'Ninety'):[('lr25d',65,1984,1990),('lr25d',85,1986,1990),('lr25p',80,1985,1990),('rover35',113,1985,1986),('rover35',134,1987,1990)],(D_,'One Ten'):[('lr225d',59,1983,1984),('lr25d',65,1984,1990),('lr25d',85,1986,1990),('lr25p',80,1985,1990),('rover35',113,1985,1986),('rover35',134,1987,1990)],
(D_,'90SV'):[('lrtdi',107,1992,1992)],(D_,'50th'):[('defrover40',190,1998,1998)],(D_,'Heritage'):[('deftd5',122,1998,1998)],(D_,'X-Tech'):[('deftd5',122,1999,2003)],(D_,'Tomb Raider'):[('deftd5',122,2000,2000)],(D_,'Black'):[('deftd5',121,2002,2002)],(D_,'G4 Edition'):[('deftd5',122,2003,2003)],(D_,'Limited Edition (LE)'):[('rover40efi',190,1997,1997)],
(V_,'RPO 579 Fuel Injection'):[('sbc283',250,1957,1959),('sbc283',283,1957,1957),('sbc283',290,1958,1959),('sbc283',275,1960,1961),('sbc283',315,1960,1961)],(V_,'LS5'):[('ls5c3',390,1970,1970),('ls5c3',365,1971,1971),('ls5c3',270,1972,1972)],(V_,'LS6'):[('ls6bb',425,1971,1971)],
(V_,'L82'):[('l82c3',250,1973,1974),('l82c3',205,1975,1975),('l82c3',210,1976,1977),('l82c3',220,1978,1978),('l82c3',225,1979,1979),('l82c3',230,1980,1980)],
**{(E_,t):[('six240',150,1969,1974)] for t in('Club Wagon (1969–74)','Club Wagon Deluxe','Club Wagon Chateau')}})
# reviewed by hand: the atlas rates one engine for these years and no other was sold with the trim
SOK=set('''SLK 230 Roadster 2D|CLK 320|Luxury|Premium|LT|LTZ|Sahara|Nightshade|SVX|X-Line|X-Pro|Series 10|Parklan Edition|RS|SE|MR|SSL|GSR|Arctic Edition|Rally Edition|Limited Edition|20th Anniversary Edition|Long wheelbase|Neiman Marcus Edition|Final 500|Thunder|Warner Bros. Edition|LS|SL|Special Edition|Base|GLS Wagon|FE Wagon|Touring Wagon|200h|200h Premium|400|470|M-Edition Convertible|10th Anniversary Convertible|Plymouth Scamp GT|GTO package on Ventura|Hardtop|F8 Spider|Handling Speciale|Enzo Ferrari|LaFerrari Aperta|DB9 LM|Performance|Landspeed Edition|Kryptos|RC|Volante Convertible|Roadster 2D|XE|GLE|GTS|Cabriolet 2D|Turbo Wagon|RC 390 Cup|Standard, Executive and Premium|ET5 Touring|LE|50th Anniversary'''.split('|'))
SKB={'mitsubishi|Mitsubishi|Montero Sport','subaru|Subaru|Legacy','nissan|Nissan|Sentra','stellantis|Chrysler|LeBaron','rivian|Rivian|R2','subaru|Subaru|Impreza','gm|Chevrolet|Monte Carlo','gm|GMC|Sierra 3500HD','stellantis|Plymouth|Neon','gm|Chevrolet|Trailblazer','hyundai|Hyundai|Accent'}
def disp(s): return set(re.findall(r'(?<![\d.])(\d\.\d)(?:L|-lit| lit)',s))
for c in C['out']:
    k,t,(a,b),d=c['k'],c['t'],c['y'],c['d'];R=c['rows'];got=[]
    def add(e,h,y1,y2,w):
        y1,y2=max(a,y1),min(b,y2)
        if y1<=y2 and not any(g[2]==e and g[3]==h and g[0]<=y1 and g[1]>=y2 for g in got): got.append([y1,y2,e,h]);why[w]+=1
    for (e,h),ys in DL.get((k,nz(t)),{}).items():
        if any(r[0]==e and r[3]==h for r in R): add(e,h,min(ys),max(ys),'kbb')
    hs=[int(x.replace(',','')) for x in re.findall(r'(?<![\d.–-])(\d[\d,]*)[ -](?:hp|horsepower)',d)]
    if not got and len(set(hs))==1 and not re.search(r'\b(instead of|than|up from|not|raised|from \d+ to|more|less|extra|adds|added)\b',d):
        for r in R:
            if r[3]==hs[0] and (not disp(d) or not disp(r[6]+r[5]) or disp(d)&disp(r[6]+r[5])): add(r[0],r[3],r[1],r[2],'hp')
    if not got:
        for h,ys in re.findall(r'\((\d{2,4}) hp\) in (\d{4}(?:(?:, | and | to |–|-)\d{4})*)',d):
            Y=[int(x) for x in re.findall(r'\d{4}',ys)]
            for r in R:
                if r[3]==int(h):
                    for y in Y: add(r[0],r[3],max(y,r[1]),min(y,r[2]),'hpyear')
    if not got and (k,t) in HAND:
        for e,h,y1,y2 in HAND[k,t]:
            assert any(r[0].endswith(':'+e) and r[3]==h for r in R),(k,t,e,h)
            for r in R:
                if r[0].endswith(':'+e) and r[3]==h: add(r[0],h,max(y1,r[1]),min(y2,r[2]),'hand')
    if not got and not re.search(r'\b(optional|option|or|replac|instead|not|than|available|both|choice|either|except|also|first|later|until)\b',d,re.I):
        D=disp(d)
        if len(D)==1:
            hit=[r for r in R if D&disp(r[6]+' '+r[5]) and (('iesel' in d)==('iesel' in r[6]+r[5])) and (('ybrid' in d)==('ybrid' in r[6]+r[5]))]
            if len({(r[0],r[3]) for r in hit})==1 and all(abs(int(x)-hit[0][3])<=.05*hit[0][3] for x in re.findall(r'(\d+) hp',d)) and 'NISMO' not in hit[0][5]:
                for r in hit: add(r[0],r[3],r[1],r[2],'disp')
                DISP.append((k,t,c['y'],d[:150],hit[0][0],hit[0][3],hit[0][5]))
    if not got:   # KBB's own figure is a few hp away from the row for the same engine
        for ph in re.split(r';',d):
            m=re.search(r'(\d\.\d)L ([^()]*?)(?:, | \()(\d{2,4}) hp',ph)
            if not m: continue
            Y=[int(x) for x in re.findall(r'(?<!\d)(?:19|20)\d\d',ph.split('hp',1)[1])] or [None]
            die=lambda x:bool(re.search('iesel|TDI|BlueTEC|OM6|Duramax|Cummins',x));hyb=lambda x:bool(re.search('ybrid|PHEV|plug-in',x))
            for y in Y:
                q=[r for r in R if (y is None or r[1]<=y<=r[2]) and die(ph)==die(r[5]+r[6]) and hyb(ph)==hyb(r[5]+r[6]) and ('urbo' in ph)==bool(re.search('urbo|TFSI|TSI|EcoBoost|TDI|BlueTEC|supercharg',r[5]+' '+r[6]+' '+ph)) and any(abs(float(x)-float(m[1]))<.11 for x in disp(r[6]+' '+r[5]))]
                if not q or (t in('Speedster','GTS') and k.split('|')[2] in('911','Cayenne')) or re.match('B5 ',t): continue
                b0=min(abs(r[3]-int(m[3])) for r in q);z=[r for r in q if abs(r[3]-int(m[3]))==b0]
                if b0<=.055*int(m[3]) and len({(r[0],r[3]) for r in z})==1:
                    for r in z: add(r[0],r[3],max(y or a,r[1]),min(y or b,r[2]),'near')
                    if got: NEAR.append((k,t,ph.strip(),z[0][0],z[0][3],z[0][5]))
    if not got:   # the trim is named after its engine size
        m=re.search(r'(?<![\d.])(\d\.\d)(?!\d)',t);m=m[1] if m else None
        if not m and re.match(r'B(23|25|30|40)00\b',t): m=t[1]+'.'+t[2]
        if m:
            die=lambda x:bool(re.search('iesel|TDI|TDCi|Tdi|HDi|CRDi|dCi|Td5',x));bo=lambda x:bool(re.search(r'urbo|\dT\b|TFSI|TSI|EcoBoost|\bT[56]?\b',x))
            q=[r for r in R if m in disp(r[5]+' '+r[6]) and die(t+d)==die(r[5]+r[6]) and bo(t+' '+d)==bo(r[5]+' '+r[6]) and 'ybrid' not in r[5]+r[6]]
            if q and len({(r[0],r[3]) for r in q})==1:
                for r in q: add(r[0],r[3],r[1],r[2],'name')
                NAME.append((k,t,c['y'],d[:80],q[0][0],q[0][1:4],q[0][5]))
    if not got:
        E={(r[0],r[3]) for r in R};cov=all(any(r[1]<=y<=r[2] for r in R) for y in range(a,min(b,2026)+1))
        if len(E)==1 and cov and t in SOK and k not in SKB:
            for r in R: add(r[0],r[3],r[1],r[2],'sole')
        elif len(E)==1 and cov: SOLE.append((k,t,c['y'],d[:130],R[0][0],R[0][3],R[0][5][:60]))
    if got: OUT[k]+=[[t]+g for g in got]
    else: left.append(c)
print(why,sum(len({x[0] for x in v}) for v in OUT.values()),'trims linked on',len(OUT),'vehicles; left',len(left))
if __name__=='__main__':
    T0=json.loads(open('../../v238/te0.json').read());T0=set(json.loads(T0) if isinstance(T0,str) else T0)
    OUT={k:[x for x in v if k+'|'+x[0] not in T0] for k,v in OUT.items()};OUT={k:v for k,v in OUT.items() if v}
    print('new links',sum(len({x[0] for x in v}) for v in OUT.values()),'on',len(OUT));print({k:v for k,v in list(OUT.items())[:12]})
    json.dump(OUT,open('../../v238/trim_eng.json','w'),ensure_ascii=False)
    json.dump(left,open('../../v238/left.json','w'),ensure_ascii=False)

    for n,L in (('NEAR',NEAR),('NAME',NAME),('SOLE',SOLE)):
        print('=====',n,len(L))
        for x in L: print('  ',x)
