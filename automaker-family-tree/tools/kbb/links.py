import json,re,importlib,collections
for m in ['f1','f2','f3','f4','f5']: importlib.import_module(m)
import deep
C=json.load(open('../../v229/cand.json'));OUT=collections.defaultdict(list);why=collections.Counter();left=[]
nz=lambda s:re.sub(r'\s+',' ',s.lower().replace('’',"'")).strip()
DL=collections.defaultdict(lambda:collections.defaultdict(set))
for key,y,eid,hp,t,sl in deep.LINK: DL[key,nz(t)][eid,hp].add(y)
DISP=[]
HAND={('stellantis|Dodge|Power Wagon','Power Wagon (crew cab only)'):[('hemi57',383,2010,2010),('ram57hd',383,2011,2013),('hemi64hd',410,2014,2024),('hemi64hd',405,2025,2026)],('stellantis|Dodge|Power Wagon','Tradesman, SLT and Laramie Power Wagon'):[('hemi64hd',410,2014,2018)],('stellantis|Dodge|Power Wagon','Power Wagon (own trim level)'):[('hemi64hd',410,2019,2024),('hemi64hd',405,2025,2026)],('stellantis|Dodge|Power Wagon','Tradesman with Power Wagon Package'):[('hemi64hd',410,2019,2024),('hemi64hd',405,2025,2026)],('stellantis|Dodge|Power Wagon','75th Anniversary Edition'):[('hemi64hd',410,2021,2021)],
('stellantis|Dodge|Durango','Rallye'):[('pent',295,2014,2014)],('stellantis|Dodge|Durango','Express'):[('pent',290,2011,2011)],('stellantis|Dodge|Durango','Heat'):[('pent',290,2011,2011)],('stellantis|Dodge|Durango','Citadel'):[('pent',290,2011,2011),('hemi57',360,2011,2011)],
('stellantis|Dodge|Ram 1500','ST'):[('pt37',210,2009,2009),('pt47',310,2009,2009),('hemi57',390,2009,2009)],('stellantis|Dodge|Ram 1500','SLT'):[('pt47',310,2009,2009),('hemi57',390,2009,2009)],('stellantis|Dodge|Ram 1500','Laramie'):[('hemi57',390,2009,2009)],
('stellantis|Ram|1500','R/T'):[('hemi57',395,2013,2014)],('ford|Ford|F-150','Lobo'):[('coyote',400,2025,2026)],('stellantis|Dodge|Power Wagon','Power Wagon with Cummins diesel'):[('c67',430,2027,2027)],
('gm|Chevrolet|Suburban','Task Force Suburban'):[('sbc265',145,1955,1959),('sbc283',155,1955,1959)],('gm|Chevrolet|K5 Blazer','M1009 CUCV'):[('lh6',135,1983,1987)]}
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
    if got: OUT[k]+=[[t]+g for g in got]
    else: left.append(c)
print(why,sum(len({x[0] for x in v}) for v in OUT.values()),'trims linked on',len(OUT),'vehicles; left',len(left))
if __name__=='__main__':
    T0=json.loads(open('../../v229/te0.json').read());T0=set(json.loads(T0) if isinstance(T0,str) else T0)
    OUT={k:[x for x in v if k+'|'+x[0] not in T0] for k,v in OUT.items()};OUT={k:v for k,v in OUT.items() if v}
    print('new links',sum(len({x[0] for x in v}) for v in OUT.values()),'on',len(OUT));print({k:v for k,v in list(OUT.items())[:12]})
    json.dump(OUT,open('../../v229/trim_eng.json','w'),ensure_ascii=False)
    json.dump(left,open('../../v229/left.json','w'),ensure_ascii=False)
