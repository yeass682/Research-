# v239: factory tow charts, by configuration. Rows come from the research file (job2) or, where marked, straight from the same guide.
import json,re,collections
V='/tmp/claude-0/s/476234644542/scratchpad/v239/'
J=[json.loads(l) for l in open('/root/.claude/uploads/4f000660-2808-5bba-92ad-a40b342fd3f2/4eb4b957-job2.jsonl')]
PD={u:n for n,u in (l.split() for l in open(V+'pdfs/ix.txt'))};U={n:u for u,n in PD.items()}
def txt(n):
    t=open(V+'pdfs/%s/d.txt'%n).read();return t+'\n'+re.sub(r'(?<=\d)[ \n]+(?=\d{3}\b)','',t)+re.sub(r'(?<=\d),(?=\d{3}\b)','',t)
TX={}
def ok(n,v):
    if n not in TX: TX[n]=set(re.findall(r'\d+',txt(n)))|set(re.findall(r'(?<!\d)\d{1,2}00(?!\d)',re.sub(r'\s+','',txt(n)))) if 0 else set(re.findall(r'\d+',txt(n)))
    return str(v) in TX[n]
E={'2.5L':('ford:lima','2.5L four'),'3.0L':('ford:vulcan30','3.0L V6'),'4.0L':('ford:cologne40ohv','4.0L OHV V6'),'4.0L EFI':('ford:cologne40ohv','4.0L OHV V6'),'4.0L OHV':('ford:cologne40ohv','4.0L OHV V6'),
 '4.0L SOHC':('ford:cologne40','4.0L SOHC V6'),'5.0L':('ford:windsor302','5.0L V8'),'4.2L':('ford:f15042','4.2L V6'),'4.6L':('ford:triton462v','4.6L V8'),'5.4L':('ford:triton542v','5.4L V8'),'6.8L':('ford:triton68','6.8L V10'),'7.3L (Diesel)':('ford:ps73','7.3L turbodiesel V8')}
N=lambda v:'{:,}'.format(v)
def r(eng,ax,man,gcwr,cab,bed,drv,w,pk='',note='',pay=None):
    e,l=E[eng] if eng in E else eng
    t=', '.join(x for x in[ax and ax+' axle',{'manual':'manual transmission','automatic':'automatic'}.get(man,''),pk,'GCWR %s lb'%N(gcwr) if gcwr else '',pay and 'payload %s lb'%N(pay)] if x)
    return {'e':[e],'l':l,'t':t,'c':cab,'b':bed,'d':drv,'x':0,'w':w,'n':note}
M={'Explorer':'expo','Ranger':'ran','Expedition':'exped','E-Series':'eco'}
ROW=collections.defaultdict(list);bad=0
def cab(c): return {'Regular Cab':'Regular cab','4-door':'4-door','2-door':'2-door'}.get(c,c.replace(' passenger',' seats') if 0 else c)
def pkg(p): return {'':'','Splash':'Splash','Splash or Special Suspension':'Splash or special suspension'}.get(p) if 'tires' not in p else re.search(r'\d+ in',p)[0].replace(' in','-inch')+' tires'
for q in J:
    if q['model'] in('F-250','F-350'): continue
    n=M[q['model']]+str(q['year'])[2:];assert PD[q['source_url']]==n,(q['source_url'],n)
    x=''
    if n=='expo00' and q['max_tow_lb']==3000 and q['cab']=='4-door': x="Ford's table prints 907 kg beside this 3,000 lb figure. The two don't match; the pound figure fits the rest of the chart."
    ROW['ford|Ford|'+q['model'],q['year'],n].append(r(q['engine'],q['axle_ratio'],q['transmission'],q['gcwr_lb'],cab(q['cab']),'',q['drive'] if q['model']!='E-Series' else '',q['max_tow_lb'],pkg(q['package']),x))
# rows the guides print that the research file left out
def add(n,L):
    m={v:k for k,v in M.items()}[n[:-2]];y=1900+int(n[-2:]) if n[-2:]!='00' else 2000
    ROW['ford|Ford|'+m,y,n]+=[r(*a) for a in L]
A='4WD'
add('expo98',[('5.0L','3.73','automatic',11000,'4-door','',A,6460)]);add('expo99',[('5.0L','3.73','automatic',11000,'4-door','',A,6520)])
add('expo00',[('5.0L','3.55','automatic',10000,'4-door','',A,5620),('5.0L','3.73','automatic',11000,'4-door','',A,6620)])
add('ran00',[('3.0L','4.10','manual',6000,'Regular cab','','2WD',2600,'torsion-bar suspension'),('3.0L','4.10','automatic',7500,'Regular cab','','2WD',4060,'torsion-bar suspension')])
RV='E-350 RV cutaway, single rear wheels';RD='E-350 RV cutaway, dual rear wheels';CS='E-350 commercial cutaway, single rear wheels';CD='E-350 commercial cutaway, dual rear wheels'
SS='E-250 / E-350 stripped chassis, single rear wheels';FW='The guide allows 10,400 lb on the single-rear-wheel diesel cutaways, but only with a fifth-wheel trailer.'
d='7.3L (Diesel)'
C=lambda c,L:[(e,a,'',g,c,'','',w,'',x) for e,a,g,w,*x_ in L for x in[x_[0] if x_ else '']]
for n in('eco98','eco99'):
    add(n,C(RV,[(d,'4.10',20000,10000,FW)])+C(RD,[('5.4L','4.10',13000,2500),('6.8L','4.10',18500,8000),(d,'4.10',20000,9500)])+C(CS,[(d,'4.10',20000,10000,FW)])+C(CD,[('5.4L','4.10',13000,2700),('6.8L','4.10',18500,8200),(d,'4.10',20000,9700)])
      +C('E-Super Duty',[('6.8L','4.63',20000,10000),(d,'4.63' if n=='eco98' else '4.10',20000,10000)])+C(SS,[('4.2L','4.09',11000,2400),('5.4L','4.10',13000,3400),('6.8L','3.73',15000,5600)])
      +C('E-250 / E-350 stripped chassis, dual rear wheels' if n=='eco98' else 'E-350 stripped chassis, dual rear wheels',[('5.4L','4.10',13000,3000),('6.8L','4.10',18500,8500)]))
add('eco00',C(SS,[('4.2L','4.09',11000,2400),('5.4L','4.10',13000,3400)])+C('E-350 stripped chassis, dual rear wheels',[('5.4L','4.10',13000,3000)]))
for y,n in((1999,'f2399'),(2000,'f2300')):
    for m in('F-450','F-550'):
        ROW['ford|Ford|%s Chassis Cab'%m,y,n]+=[r('6.8L',a,t,g,'','','',10000) for a,t,g in([('4.88','manual',22000),('5.38','manual',22000),('4.88','automatic',24000),('5.38','automatic',26000)] if m=='F-450' else [('4.88','',24000),('5.38','',26000)])]
# Ram 4500 / 5500, 2011 brochure: six cab lengths, two transmissions, 4x2/4x4 pairs, read from the table
L=open(V+'pdfs/ram11/d.txt').read().split('\n');cabs=[('Regular cab','60'),('Regular cab','84'),('Regular cab','108'),('Regular cab','120'),('Crew cab','60'),('Crew cab','84')]
for m in('4500','5500'):
    i=next(k for k,l in enumerate(L) if re.search('RAM %s Weights'%m,l));B=L[i:i+36];z=next((q for q,l in enumerate(B) if q and re.search(r'RAM \d500 Weights',l)),36);B=B[:z]
    P=[re.findall(r'(\d+,\d+)/(\d+,\d+)',l) for l in B if 'Payload/Upfit' in l];Q=[re.findall(r'(\d+,\d+)/(\d+,\d+)',l) for l in B if 'Max trailer' in l];G=[re.findall(r'\d+,\d+',l) for l in B if re.match(r'\s*GCWR',l)]
    assert len(P)==len(Q)==2 and all(len(x)==6 for x in P+Q+G),(m,P,Q)
    I=lambda s:int(s.replace(',',''))
    for k,t in enumerate(('manual','automatic')):
        for c,(cb,ca) in enumerate(cabs):
            for z,dr in enumerate(('2WD','4WD')):
                ROW['stellantis|Ram|%s Chassis Cab'%m,2011,'ram11'].append(r(('cummins:c67','6.7L Cummins'),'',t,I(G[k][c]),cb,ca+' in cab to axle',dr,I(Q[k][c][z]),pay=I(P[k][c][z])))
AL=' The chart lowers the GCWR by 2% for every 1,000 ft of altitude.'
BN={'expo':"The Explorer owner's guide chart: the heaviest trailer for each engine, axle ratio, body, drive and transmission, with the gross combined weight rating (GCWR) of truck and trailer together."+AL+' A trailer over 2,000 lb (1998) or 3,500 lb (1999 and 2000) needs a weight-distributing hitch.',
 'ran':"The Ranger owner's guide chart: the heaviest trailer for each engine, axle ratio, cab, drive and transmission, with the GCWR of truck and trailer together."+AL+' With the 2.5L four and the 3.45 axle, the 1998 guide does not recommend towing with some cabs.',
 'exped':"The Expedition owner's guide chart, for trucks with the factory heavy-duty trailer tow option. Tire size changes some of the ratings.",
 'eco':"The Econoline and Club Wagon owner's guide chart: the heaviest trailer for each body, engine and axle ratio, with the GCWR of van and trailer together."+AL,
 'f23':"The Super Duty owner's guide chart. It covers a conventional or Class IV hitch only. For a fifth-wheel trailer, Ford says to subtract the truck's gross weight from the GCWR."}
SN={'expo':'Explorer','ran':'Ranger','exped':'Expedition','eco':'Econoline','f23':'Super Duty'}
OUT={}
for (k,y,n),R in ROW.items():
    for q in R:
        g=re.search(r'GCWR ([\d,]+)',q['t'])
        for v in[q['w']]+([int(g[1].replace(',',''))] if g else []):
            if not ok(n,v): print('TOWFIG',k,y,n,v,q['t']);bad+=1
    p=n[:-2]
    b=BN.get(p,'Figures are for a properly equipped truck and allow 150 lb for the driver. Cab to axle is the frame length behind the cab, which decides the body it can carry.')
    if n=='ran98': b+=' It does not recommend towing with a regular cab, two-wheel-drive, manual 2.5L truck on the 3.45 axle.'
    if n=='eco00': b+=' The guide gives no fixed figure for the E-350 and E-450 cutaways: the owner works it out from the GCWR.'
    OUT.setdefault(k,{})[str(y)]=[{'s':'research','sn':('Ford %d %s owner’s guide'%(y,SN[p])) if p in SN else 'Ram 2011 chassis cab brochure','sw':'','u':U[n],'ok':'yes','inf':'','bn':b,'r':R}]
print('tow charts',len(ROW),'rows',sum(map(len,ROW.values())),'figure problems',bad)
