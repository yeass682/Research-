import re,json,collections,sys
sys.path.insert(0,'/tmp/claude-0/s/476234644542/scratchpad/v241')
from grid import rows
V='/tmp/claude-0/s/476234644542/scratchpad/v241/'
FP='https://content.fordpro.com/content/dam/fordpro/us/en-us/pdf/towing-guides/Ford_Linc_%sRVTTowGuide.pdf'
U={y:FP%y[2:] for y in('2011','2013','2014','2015','2016')};
A=[json.loads(l) for l in open('/root/.claude/uploads/4f000660-2808-5bba-92ad-a40b342fd3f2/1cce2df7-job9.jsonl')]
U['2005']=next(r['source_url'] for r in A if r['year']==2005)
for y in(2023,2024,2025,2026):U[str(y)]=next(r['source_url'] for r in A if r['year']==y)
OUT=collections.OrderedDict() # (key,year)->rows [eng,label,t,cab,bed,drive,w,hitch,x]
F='ford|Ford|'
num=lambda s:int(s.replace(',',''))
def val(s):
    fn=re.findall(r'\((\d)\)',s);v=re.sub(r'\(\d\)','',s).split('/');return [num(x) for x in v],fn
def put(k,y,e,l,t,c,b,d,w,h='',x=0): OUT.setdefault((F+k,int(y)),[]).append([e,l,t,c,b,d,w,h,x])
def T(*p): return ', '.join(q for q in p if q)
g=lambda s:'GCWR %s lb'%re.sub(r'\(\d\)','',s)
CB=['Regular cab','SuperCab','Crew cab']
# ------------------------------------------------ engine names for each table, in printed order
def seq(rs,names):
    """walk rows, moving to the next engine whenever the axle ratio falls back or a new label starts"""
    return names
# ---- chassis cabs: 24 columns, (cab)x(F-350 SRW, F-350 DRW, F-450, F-550)x(4x2,4x4)
COL=[(c,m,d) for c in CB for m in('F-350 SRW','F-350 DRW','F-450','F-550') for d in('2WD','4WD')]
E5=[('ford:triton543v','5.4L SEFI V8'),('ford:triton68','6.8L SEFI V10'),('ford:ps60','6.0L V8 Turbo Diesel')]
E11=[('ford:boss62','6.2L SOHC V8 FFV'),('ford:triton68','6.8L SOHC V10'),('ford:ps','6.7L V8 Turbo Diesel')]
def engof(pre,prev,L,first):
    for e in L:
        if pre and pre.startswith(e[1][:4]): return e
    return prev
def chassis(y,p,h,start,stop,L,manual=False):
    o,b=rows(y,p,24,start,stop);assert not b,b
    cur=None;pend=None
    for x in o:
        if x[0]=='T':
            m=re.match(r'(\d\.\dL)',x[1])
            if m:pend=next((e for e in L if e[1].startswith(m[1])),None)
            continue
        _,pre,ax,gc,c=x
        e=engof(pre,None,L,0) or pend or cur;pend=None;cur=e;assert e,(y,x)
        pk='(1)' in gc or '(3)' in gc
        for q,(cb,m,d) in zip(c,COL):
            if q=='–':continue
            v,fn=val(q);assert len(v)==1
            dr='SRW' if 'SRW' in m else 'DRW';mm=m.split()[0]
            put(mm+' Chassis Cab',y,e[0],e[1],T('manual transmission' if manual else '',dr,ax+' axle',g(gc),'High Capacity Trailer Tow Package' if pk else ''),cb,'',d,v[0],h)
for p,h in((18,'Conventional'),(19,'Fifth-wheel')):
    chassis('2005',p,h,'Automatic Transmission','Manual Transmission',E5);chassis('2005',p,h,'Manual Transmission',None,E5,True)
for y,p in(('2011',21),('2013',17),('2014',17),('2015',19),('2016',19)):
    chassis(y,p,'Conventional','CONVENTIONAL TOWING','5th-WHEEL TOWING',E11);chassis(y,p,'Fifth-wheel','5th-WHEEL TOWING',None,E11)
# ---- Super Duty pickups, fifth-wheel (the conventional tables are already on the page)
C15=[('Regular cab','SRW','2WD',0),('Regular cab','SRW','4WD',0),('Regular cab','DRW','2WD','F-350'),('Regular cab','DRW','4WD','F-350')]
for c in('SuperCab','Crew cab'): C15+=[(c,'SRW','2WD',0),(c,'SRW','4WD','F-250'),(c,'SRW','4WD','F-350'),(c,'DRW','2WD','F-350'),(c,'DRW','4WD','F-350')]
C15+=[('Crew cab','DRW','4WD','F-450')]
C19=[(c,'SRW',d,m) for c in CB for m in('F-250','F-350') for d in('2WD','4WD')]
C19=[];
for c in CB: C19+=[(c,'SRW','2WD','F-250'),(c,'SRW','4WD','F-250'),(c,'SRW','2WD','F-350'),(c,'SRW','4WD','F-350'),(c,'DRW','2WD','F-350'),(c,'DRW','4WD','F-350')]
C19+=[('Crew cab','DRW','4WD','F-450')]
CONV={} # conventional tables, kept to check what is already on the page
def pick(y,p,N,cols,start,stop,h,L,into,first=None,manual=False):
    o,b=rows(y,p,N,start,stop)
    if b:print('  not a full row',y,b)
    cur=None
    for x in o:
        if x[0]=='T':continue
        _,pre,ax,gc,c=x;e=engof(pre,None,L,0) or cur;cur=e;assert e,(y,x)
        box='(2)' in gc
        for q,(cb,rw,d,m) in zip(c,cols):
            if q=='–':continue
            v,fn=val(q)
            ms=[m] if m else(['F-250','F-350'] if len(v)==2 else ['F-250/F-350'])
            for i,mm in enumerate(ms): into.append((y,mm,e[0],e[1],T('manual transmission' if manual else '',rw,ax+' axle',g(gc),'Pickup Box Delete' if box else ''),cb,d,v[i if len(ms)==2 else 0],h,fn))
FW=[];CV=[]
E11p=[E11[0],E11[2]]
for y,p,N,C in(('2011',20,15,C15),('2013',16,15,C15),('2014',16,15,C15),('2015',18,15,C15),('2016',18,19,C19)):
    pick(y,p,N,C,'CONVENTIONAL TOWING','5th-WHEEL','Conventional',E11p,CV);pick(y,p,N,C,'5th-WHEEL',None,'Fifth-wheel',E11p,FW)
bad=collections.Counter()
SRW11={'2011':"Ford prints the F-250 figure for this column and says the F-350's is within 200 lb."}
for y,mm,e,l,t,cb,d,w,h,fn in FW:
    if mm=='F-250/F-350' and y=='2011': put('F-250 Super Duty',y,e,l,t,cb,'',d,w,h);continue
    if '4' in fn: t+=', limited by the 26,500 lb hitch'
    for m in mm.split('/'): put(m+' Super Duty',y,e,l,t,cb,'',d,w,h)
for y in('2015','2016'): put('F-450 Super Duty',y,'ford:ps','6.7L V8 Turbo Diesel','DRW, 4.30 axle, GCWR 40,400 lb','Crew cab','','4WD',31200,'Gooseneck')
# ---- 2005 F-350 fifth-wheel (12 columns); Ford prints the F-350 figure for single-rear-wheel trucks
C12=[(c,r,d) for c in CB for r in('SRW','DRW') for d in('2WD','4WD')]
def f05(start,stop,man):
    t0=open(V+'pdfs/webfetch-1798659153253-3hjnc8/d.txt').read().split('\f')[16];a=t0.index('FIFTH-WHEEL TOWING');a=t0.index(start,a)
    o,b=rows('2005',17,12,a,stop)
    cur=None;n=0
    for x in o+[('B',s) for s in b]:
        if x[0]=='T':continue
        if x[0]=='B':
            assert '16,500/17,000(1)' in x[1],x
            v=re.findall(r'\d\d,\d{3}/(\d\d,\d{3})\(1\)',x[1].split('4.30')[1]);assert v[0]=='23,000' and len(v)==7,v
            for q,(c,r,d) in zip(v[1:],[k for k in C12 if k[1]=='SRW']): put('F-350 Super Duty','2005',E5[1][0],E5[1][1],T(r,'4.30 axle','GCWR 23,000 lb'),c,'',d,num(q),'Fifth-wheel')
            continue
        _,pre,ax,gc,c=x;e=engof(pre,None,E5,0) or cur;cur=e
        for q,(cb,r,d) in zip(c,C12):
            if q!='–': put('F-350 Super Duty','2005',e[0],e[1],T('manual transmission' if man else '',r,ax+' axle',g(gc)),cb,'',d,val(q)[0][0],'Fifth-wheel')
f05('Automatic Transmission','Manual Transmission',False);f05('Manual Transmission','(1) Available',True)
# ---- E-Series
EV=['E-150 van','E-150 extended van','E-250 van','E-250 extended van','E-350 Super Duty van','E-350 Super Duty extended van','E-150 wagon','E-350 Super Duty wagon','E-350 Super Duty extended wagon, 11-passenger']
EE=[('ford:triton462v','4.6L SOHC V8'),('ford:triton542v','5.4L SOHC V8'),('ford:triton68','6.8L SOHC V10'),('ford:ps60','6.0L V8 Turbo Diesel')]
for y,p in(('2011',23),('2013',19),('2014',19)):
    o,b=rows(y,p,10,'VAN/WAGON','(1) Maximum loaded');assert not b,b
    n=0;cur=None
    for x in o:
        if x[0]=='T':continue
        _,pre,ax,gc,c=x;e=engof(pre,None,EE,0) or cur;cur=e;n+=1
        for q,bd in zip(c,EV+['E-350 Super Duty extended wagon, '+('14- or 15-passenger' if y=='2011' else '15-passenger')]):
            if q!='–': put('E-Series',y,e[0],e[1],T(ax+' axle',g(gc)),bd,'','',val(q)[0][0])
    assert n==6,(y,n)
V5=['E-150 van','E-250 van','E-250 extended van','E-350 Super Duty van','E-350 Super Duty extended van','E-150 wagon','E-350 Super Duty wagon','E-350 Super Duty extended wagon']
o,b=rows('2005',21,8,'E-SERIES VAN/WAGON','E-SERIES CUTAWAY');assert not b,b;cur=None;n=0
for x in o:
    if x[0]=='T':continue
    _,pre,ax,gc,c=x;e=engof(pre,None,EE,0) or cur;cur=e;n+=1
    for q,bd in zip(c,V5):
        if q!='–': put('E-Series','2005',e[0],e[1].replace('SOHC','SEFI'),T(ax+' axle',g(gc)),bd,'','',val(q)[0][0])
assert n==10,n
# ---- Expedition (columns 5-8 are the Navigator)
XB=[('Expedition','2WD'),('Expedition','4WD'),('Expedition EL','2WD'),('Expedition EL','4WD')]
for y,p,e in(('2011',24,('ford:triton543v','5.4L SOHC V8')),('2013',20,('ford:triton543v','5.4L SOHC V8')),('2014',20,('ford:triton543v','5.4L SOHC V8')),('2015',22,('ford:eb35','3.5L V6 EcoBoost')),('2016',22,('ford:eb35','3.5L V6 EcoBoost'))):
    o,b=rows(y,p,8,'EXPEDITION/NAVIGATOR','(1) Maximum loaded')
    if y=='2011': assert len(b)==1 and b[0].startswith('EXPLORER 15,000(2)'),b
    else: assert not b,(y,b)
    for x in o:
        if x[0]=='T':continue
        _,pre,ax,gc,c=x
        for q,(bd,d) in zip(c,XB):
            if q!='–': put('Expedition',y,e[0],e[1],T(ax+' axle',g(gc),'Heavy-Duty Trailer Tow Package' if '(' in gc else ''),bd,'',d,val(q)[0][0])
E=lambda k,y,e,l,t,c,b,d,w:put(k,y,e,l,t,c,b,d,w)
HD='Heavy-Duty Trailer Tow Package'
for q,(bd,d) in zip((9200,8900,8900,8700),XB): E('Expedition','2011','ford:triton543v','5.4L SOHC V8','3.73 axle, GCWR 15,000 lb, '+HD,bd,'',d,q)
s5=('ford:triton543v','5.4L SEFI V8')
for ax,gc,d,w,pk in(('3.31','11,800','2WD',6000,''),('3.73','11,900','4WD',6000,''),('3.73','14,500','2WD',8900,HD),('3.73','14,500','4WD',8600,HD)): E('Expedition','2005',*s5,T(ax+' axle','GCWR %s lb'%gc,pk),'Expedition','',d,w)
# ---- Explorer
x40=('ford:cologne40','4.0L SOHC V6');x46=('ford:triton462v','4.6L SOHC V8')
for e,ax,gc,d,k,w in((x40,'3.55','7,700','2WD','Class II',3240),(x40,'3.55','8,000','4WD','Class II',3380),(x40,'3.73','10,000','4WD','Class III/IV',5380),(x40,'3.73','10,240','2WD','Class III/IV',5760),(x46,'3.55','7,700','2WD','Class II',3260),(x46,'3.55','8,000','4WD','Class II',3400),(x46,'3.73','11,600','2WD','Class III/IV',7140),(x46,'3.73','11,600','4WD','Class III/IV',7000)):
    E('Explorer','2005',*e,'%s axle, GCWR %s lb, %s hitch'%(ax,gc,k),'','',d,w)
for d,w in(('2WD',5300),('4WD',5080)): E('Explorer Sport Trac','2005',*x40,'GCWR 9,600 lb, any axle ratio','','',d,w)
i4=('ford:eb20','2.0L I4 EcoBoost');v6=('ford:cyclone35na','3.5L V6');e35=('ford:eb35','3.5L V6 EcoBoost')
XP={'2011':[(v6,'3.16','6,880','FWD',2000,''),(v6,'3.39','7,060','4WD',2000,''),(v6,'3.16','9,920','FWD',5000,HD),(v6,'3.39','10,096','4WD',5000,HD)],
 '2013':[(i4,'3.36','6,830','FWD',2000,''),(i4,'3.51','6,830','FWD',2000,''),(v6,'3.39','6,940','FWD',2000,''),(v6,'3.65','7,110','4WD',2000,''),(v6,'3.39','9,980','FWD',5000,HD),(v6,'3.65','10,160','4WD',5000,HD),(e35,'3.16','7,400','',2000,''),(e35,'3.16','10,400','',5000,HD)],
 '2015':[(i4,'3.36','6,880','FWD',2000,''),(i4,'3.51','6,880','FWD',2000,''),(v6,'3.39','6,940','FWD',2000,''),(v6,'3.65','7,110','4WD',2000,''),(v6,'3.39','9,980','FWD',5000,HD),(v6,'3.65','10,160','4WD',5000,HD),(e35,'3.16','7,400','4WD',2000,''),(e35,'3.16','10,400','4WD',5000,HD)],
 '2016':[(('ford:eb23','2.3L I4 EcoBoost'),'3.36','6,900','FWD',2000,'dealer-fitted towing equipment'),(('ford:eb23','2.3L I4 EcoBoost'),'3.36','7,950','FWD',3000,'Class II Trailer Towing Package'),(('ford:eb23','2.3L I4 EcoBoost'),'3.51','8,150','4WD',3000,'Class II Trailer Towing Package'),(v6,'3.39','6,900','FWD',2000,'dealer-fitted towing equipment'),(v6,'3.65','7,110','4WD',2000,'dealer-fitted towing equipment'),(v6,'3.39','9,950','FWD',5000,'Class III Trailer Tow Package'),(v6,'3.65','10,150','4WD',5000,'Class III Trailer Tow Package'),(e35,'3.16','10,400','4WD',5000,'Class III Trailer Tow Package')]}
XP['2014']=XP['2015']
for y,L in XP.items():
    for e,ax,gc,d,w,pk in L: E('Explorer',y,*e,T(ax+' final drive','GCWR %s lb'%gc,pk),'','',d,w)
# ---- Escape
h25=('ford:hy25','2.5L Hybrid I4');i25=('ford:duratec25i4','2.5L I4');v30=('ford:duratec30','3.0L V6');e16=('ford:eb16','1.6L I4 EcoBoost');e20=('ford:eb20','2.0L I4 EcoBoost')
C2='Class II Trailer Tow Package';DA='dealer-fitted towing equipment'
ESC={'2005':[(('ford:hy23','2.3L Hybrid I4'),'','4,800','4,960',1000,'no factory towing equipment'),(('ford:duratec2023','2.3L SEFI I4'),'automatic transmission','4,940','5,100',1500,'no factory towing equipment'),(('ford:duratec2023','2.3L SEFI I4'),'manual transmission','4,860','5,040',1500,'no factory towing equipment'),(v30,'automatic transmission','7,080','7,240',3500,'')],
 '2013':[(i25,'3.51 final drive','5,417','',1500,DA),(e16,'3.21 final drive','5,866','',2000,DA),(e16,'3.51 final drive','','6,035',2000,DA),(e20,'3.07 final drive','7,477','7,626',3500,C2)]}
ESC['2014']=ESC['2015']=ESC['2013'];ESC['2016']=[(i25,'3.51 final drive','5,374','',1500,DA),(e16,'3.21 final drive','5,871','',2000,DA),(e16,'3.51 final drive','','6,023',2000,DA),(e20,'3.07 final drive','7,486','7,638',3500,C2)]
for y,L in ESC.items():
    for e,ax,f,q,w,pk in L:
        for gc,d in((f,'FWD'),(q,'4WD')):
            if gc: E('Escape',y,*e,T(ax,'GCWR %s lb'%gc,pk),'','',d,w)
# ---- Transit
t37=('ford:cyclone37','3.7L V6');t35=('ford:eb35','3.5L V6 EcoBoost');t32=('ford:puma32','3.2L I5 Power Stroke diesel')
def transit(y,wb):
    S,L=wb
    VAN=['150 / 250 van, %s, low roof'%S,'150 / 250 van, %s, medium roof'%S,'150 / 250 van, %s, low roof'%L,'250 van, %s, medium roof'%L,'250 van, %s, high roof'%L,'350 van, %s, low roof'%L,'350 van, %s, medium roof'%L,'350 van, %s, high roof'%L,'250 van, extended, high roof','350 van, extended, high roof','150 wagon, %s, low roof'%S,'150 wagon, %s, medium roof'%S,'350 wagon, %s, low roof'%L,'350 wagon, %s, medium roof'%L,'350 wagon, %s, high roof'%L,'350 wagon, extended, high roof']
    o,b=rows(y,21,16,'VAN/WAGON','(1) Calculated');assert not b,b;cur=None;n=0
    for x in o:
        if x[0]=='T':continue
        _,pre,ax,gc,c=x;e=next((q for q in(t37,t35,t32) if pre.startswith(q[1][:4])),cur);cur=e;n+=1
        for q,bd in zip(c,VAN):
            if q!='–': put('Transit',y,e[0],e[1],T(ax+' axle',g(gc)),bd,'','',val(q)[0][0])
    assert n==10,(y,n)
    CC=[k%z for k in('250 %s, %%s','350 %s, %%s') for z in()]
    CC=['250 cutaway, '+S,'250 cutaway, '+L,'350 cutaway, '+S,'350 cutaway, '+L,'350 cutaway, extended','250 chassis cab, '+S,'250 chassis cab, '+L,'350 chassis cab, '+S,'350 chassis cab, '+L,'350 chassis cab, extended']
    o,b=rows(y,21,10,'Cutaway/Chassis Cab');assert not b,b
    R=[x for x in o if x[0]=='R'];assert len(R)==2
    for (_,pre,ax,gc,c),e in zip(R,(t37,t32)):
        assert pre.startswith(e[1][:4])
        for q,bd in zip(c,CC): put('Transit',y,e[0],e[1],T(ax+' axle',g(gc)),bd,'','',val(q)[0][0])
transit('2015',('medium wheelbase','long wheelbase'));transit('2016',('regular wheelbase','long wheelbase'))
# ---- Ranger (Astra, checked on the page)
RE={'2.3L':'ford:duratec23ranger','3.0L':'ford:vulcan30','4.0L':'ford:cologne40'}
for r in A:
    if r['model']!='Ranger':continue
    pk=r['package'] or ''
    E('Ranger',r['year'],RE[r['engine'][:4]],r['engine'],T(r['transmission'].lower()+' transmission',r['axle_ratio']+' axle','GCWR %s lb'%format(r['gcwr_lb'],',')) + (', '+pk if pk else ''),{'Regular Cab':'Regular cab','SuperCab':'SuperCab'}[r['cab']],r['bed'].replace('-ft. Box',' ft bed'),{'4x2':'2WD','4x4':'4WD'}[r['drive']],r['max_tow_lb'])
# ---- cross-check: every 2005 / 2011 row Astra gives must be here with the same weight
M=collections.defaultdict(set)
for (k,y),L in OUT.items():
    for r in L: M[k.split('|')[2].replace(' Chassis Cab',''),y].add((r[6],))
chk=miss=0
CBm={'Regular Chassis Cab':'Regular cab','Super Chassis Cab':'SuperCab','Crew Chassis Cab':'Crew cab'}
for r in A:
    if r['year']>2020 or r['model']=='Ranger':continue
    m=r['model'];k=F+(m+' Chassis Cab' if m in('F-450','F-550') else m)
    d={'4x2':'2WD','4x4':'4WD','FWD':'FWD','AWD':'4WD'}.get(r['drive'],'')
    hit=[q for q in OUT.get((k,r['year']),[]) if q[6]==r['max_tow_lb'] and (not d or q[5]==d) and format(r['gcwr_lb'],',') in q[2] and (not r['axle_ratio'] or r['axle_ratio'] in q[2]) and (r['cab'] not in CBm or q[3]==CBm[r['cab']]) and (m[:2]!='F-' or q[7]==r['hitch'].capitalize())]
    chk+=1
    if not hit and '176-inch' not in (r['notes'] or ''):miss+=1;print('MISS',r['year'],m,r['engine'],r['cab'],r['drive'],r['axle_ratio'],r['gcwr_lb'],r['max_tow_lb'],r['hitch'],r['notes'][:80])
print('Astra 2005/2011 rows checked',chk,'missing here',miss)
# ---- 2023-26 Super Duty pickups
SRW=json.load(open(V+'srw.json'));EN={'6.8L V8':'ford:godz','7.3L V8':'ford:godz','6.7L V8 Turbo Diesel':'ford:ps','6.7L V8 H.O. Turbo Diesel':'ford:ps'}
bd={"8' Box":'8 ft bed',"6-3/4' Box":'6 ft 9 in bed'};cbn={'Regular Cab':'Regular cab','SuperCab':'SuperCab','Crew Cab':'Crew cab'};dv={'4x2':'2WD','4x4':'4WD'}
f=lambda n:format(n,',')
GS={}
for r in SRW:
    if r['m']=='F-250' and r['h']=='fifth-wheel' and r['goose']: GS[r['y'],r['E'],r['ax'],r['g'],tuple(r['col']),r['v'][0][0]]=r['goose'][0][0]
ORD={}
for r in A:
    if r['year']>2020: ORD.setdefault((r['year'],r['model'],r['hitch'],r['quote']),[]).append(r)
gm=gc=gb=0;ng=[]
for r in A:
    if r['year']<2020:continue
    gt=''
    if r['hitch']=='fifth-wheel':
        q=r['quote'].replace('31/800','31,800');w=f(r['max_tow_lb'])
        s=GS.get((r['year'],r['engine'],r['axle_ratio'],r['gcwr_lb'],(r['cab'],r['bed'],r['drive']),r['max_tow_lb'])) if r['model']=='F-250' else None
        # printed cells after the GCWR: fifth-wheel, gooseneck, fifth-wheel, gooseneck ...; a cell can hold several footnoted values
        cells=[re.findall(r'(\d\d,\d{3})([¹²³⁴]?)',c) for c in re.split(f(r['gcwr_lb'])+r'[¹²³⁴]*\s',q,maxsplit=1)[1].split()]
        P=[(cells[i],cells[i+1]) for i in range(0,len(cells)-1,2)]
        if (r['year'],r['model'],r['axle_ratio'],r['engine'])==(2026,'F-350','3.55','6.7L V8 Turbo Diesel'):
            gt={31900:'32,000',31600:'31,800',31200:'31,400'}[r['max_tow_lb']]
        elif r['model']=='F-250':
            c=set()
            for a,b2 in P:
                for v,m in a:
                    if v==w: c|={x for x,n in b2 if n==m} or {b2[0][0]}
            if s:
                gc+=1
                if f(s) not in c:gb+=1;print('GOOSE?',r['year'],r['axle_ratio'],r['cab'],r['bed'],r['drive'],w,s,c)
                gt=f(s)
            elif len(c)==1:gt=c.pop()
            else: ng.append((r['year'],r['axle_ratio'],r['gcwr_lb'],r['cab'],r['bed'],r['drive'],w,c))
        else:
            sib=ORD[r['year'],r['model'],r['hitch'],r['quote']];u=[x for x in sib if not x['package']] or sib
            k=next(i for i,x in enumerate(u) if (x['cab'],x['bed'],x['drive'])==(r['cab'],r['bed'],r['drive']))
            assert len(P)==len(u),(q,len(P),len(u));a,b2=P[k]
            i=next(i for i,(v,m) in enumerate(a) if v==w and (bool(m)==bool(r['package']) or len(u)==1));gt=b2[min(i,len(b2)-1)][0]
        if (gt,r['max_tow_lb'])==('15,400',17100): gt=''  # Ford prints two values with one footnote here
        if gt:gm+=1;assert int(gt.replace(',',''))>=r['max_tow_lb']-100,(r,gt)
    rw='SRW' if 'SRW' in r['notes'] else 'DRW'
    loc=', electronic locking axle' if 'locking' in r['notes'] else ''
    put(r['model']+' Super Duty',r['year'],EN[r['engine']],r['engine'],T(rw,r['axle_ratio']+' axle'+loc.replace(', ',' with ') if loc else r['axle_ratio']+' axle','GCWR %s lb'%f(r['gcwr_lb']),r['package'] or '','gooseneck %s lb'%gt if gt else ''),cbn[r['cab']],bd[r['bed']],dv[r['drive']],r['max_tow_lb'],r['hitch'].capitalize())
print('no single gooseneck figure',ng)
print('gooseneck figures',gm,'checked twice',gc,'different',gb)
n=0
for r in SRW:
    if r['m']!='F-350':continue
    ax=r['ax']+' axle'
    if r['h']=='fifth-wheel' and r['g']==28600: ax=''
    if r['af']=='E': ax=r['ax']+' axle with electronic locking axle'
    v=[x[0] for x in r['v']];fn=r['v'][0][1]
    oth=[x for x in dict.fromkeys(v[1:]) if x!=v[0]]
    t=T('SRW',ax,'GCWR %s lb'%f(r['g']),'certain tires only' if fn else '','gooseneck %s lb'%f(r['goose'][0][0]) if r['goose'] else '','%s lb with other tires'%' or '.join(f(x) for x in oth) if oth else '')
    c,b_,d=r['col'];put('F-350 Super Duty',r['y'],EN[r['E']],r['E'],t,cbn[c],bd[b_],dv[d],v[0],r['h'].capitalize());n+=1
print('F-350 SRW rows',n)
have={(r[2],r[3],r[5],r[6]) for r in OUT[F+'F-350 Super Duty',2026]}
for t,w,h in(('DRW, 3.55 axle, GCWR 40,000 lb',24800,'Conventional'),('DRW, 4.10 axle, GCWR 43,900 lb',24800,'Conventional'),('DRW, 3.55 axle, GCWR 40,000 lb, gooseneck 32,400 lb',32300,'Fifth-wheel'),('DRW, 4.10 axle, GCWR 43,900 lb, gooseneck 36,300 lb',35000,'Fifth-wheel')):
    print('2026 regular cab 2WD',t,w,'already' if (t,'Regular cab','2WD',w) in have else 'added')
    if (t,'Regular cab','2WD',w) not in have: put('F-350 Super Duty',2026,'ford:ps','6.7L V8 Turbo Diesel',t+(', Ford also prints 18,200 lb' if h[0]=='C' else ''),'Regular cab','8 ft bed','2WD',w,h)
# ---- 1995 Bronco (sales brochure)
BR='https://xr793.com/wp-content/uploads/2016/10/1995-Ford-Bronco.pdf'
for e,t,w in((('ford:windsor302','5.0L V8'),'automatic transmission, 3.55 axle, GCWR 11,500 lb',6600),(('ford:windsor58','5.8L V8'),'automatic transmission, 3.55 axle, GCWR 12,000 lb',7000),(('ford:windsor302','5.0L V8'),'manual transmission, 3.55 axle, GCWR 7,800 lb',3000)): E('Bronco','1995',*e,t,'','','4WD',w)
OUT.pop((F+'F-350 Chassis Cab',2005))
if __name__=='__main__': print({k:len(v) for k,v in OUT.items() if k[1]>2020 or 'Trans' in k[0] or 'Esc' in k[0]},sum(map(len,OUT.values())))
