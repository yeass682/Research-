# v238: KBB pages for 1992 to 1998 (trucks and vans first, then cars)
from auto import *
import core,auto,json,re
from core import *
import deep as DP
from deep import deep
eng('toyota','3vzfe','3.0L 3VZ-FE V6','A2','V6','g',"The twin-cam V6 of the first Lexus ES 300 and the V6 Camry of the same years. The aluminum 1MZ-FE replaced it.")
eng('toyota','3ee','1.5L Tercel I4 (early 1990s)','A2','I4','g',"The small four in the 1991 to 1994 Tercel. The twin-cam 5E-FE took over in the car that followed.")
eng('honda','f22a','2.2L F22 I4 (1990s Accord)','A1','I4','g',"The single-cam 2.2-liter four that powered the early-1990s Accord.")
eng('honda','h23','2.3L Prelude Si I4','A1','I4','g',"The larger, simpler of the two fours in the 1992 to 1996 Prelude. The VTEC car used a smaller 2.2-liter engine with more power.")
eng('mazda','mpv30','3.0L V6 (first MPV)','A1','V6','g',"The V6 of the first-generation MPV, the rear- or four-wheel-drive van sold through 1998.")
eng('mazda','protege15','1.5L I4 (Protegé)','A1','I4','g',"The small base four in the mid-1990s Protegé.")
eng('hyundai','elan16','1.6L I4 (first Elantra)','A1','I4','g',"The twin-cam four in the first-generation Elantra sold in the US.")
eng('vw','i420v16','2.0L 16-valve I4','A1','I4','g',"Volkswagen's twin-cam 2.0 of the early 1990s, used in the GTI, GLI and Passat.")
eng('ford','mazdaf2','2.2L Mazda F2 I4 (first Probe)','A1','I4','g',"The Mazda-built four in the 1989 to 1992 Ford Probe. The GT used a turbocharged version.")
C='gm|Chevrolet|';G='gm|GMC|';F='ford|Ford|';M='ford|Mercury|';T='toyota|Toyota|';LX='toyota|Lexus|';N='nissan|Nissan|';H='honda|Honda|';BU='gm|Buick|';PO='gm|Pontiac|';OL='gm|Oldsmobile|';I='gm|Isuzu|';MI='mitsubishi|Mitsubishi|';MZ='mazda|Mazda|';D='stellantis|Dodge|';V='vw|Volkswagen|'
V6='4.3L V6'
MAP=[
(F+'Explorer',['ford/explorer'],[('ford:cologne40ohv','4.0L V6',r'4\.0')],{'skip':'h145 '}),
(F+'Aerostar',['ford/aerostar'],[('ford:vulcan30','3.0L V6',r'3\.0')],{'skip':'h145 '}),
(C+'Suburban',['chevrolet/suburban-1500'],[],{}),
(G+'Suburban',['gmc/suburban-1500'],[('gm:l05','5.7L V8',r'5\.7')],{}),
(C+'Astro',['chevrolet/astro-passenger','chevrolet/astro-cargo'],[('gm:lb4',V6,r'4\.3')],{}),
(G+'Safari',['gmc/safari-cargo'],[('gm:lb4',V6,r'4\.3')],{}),
(C+'S-10 Blazer',['chevrolet/s10-blazer'],[('gm:l35','4.3L high-output V6',r'4\.3')],{}),
(G+'Jimmy',['gmc/jimmy'],[('gm:l35','4.3L high-output V6',r'4\.3')],{}),
(C+'S-10',['chevrolet/s10-extended-cab'],[('gm:lb4',V6,r'4\.3')],{}),
(OL+'Bravada',['oldsmobile/bravada'],[('gm:lb4',V6,r'h160')],{}),
(I+'Trooper',['isuzu/trooper'],[],{}),(I+'Rodeo',['isuzu/rodeo'],[('gm:isu26','2.6L four',r'2\.6')],{}),
(MI+'Montero',['mitsubishi/montero'],[('mitsubishi:6g72','3.0L V6',r'3\.0')],{}),
(D+'Ramcharger',['dodge/ramcharger'],[('stellantis:magnum52','5.2L Magnum V8',r'5\.2')],{}),
('tata|Discovery|Discovery',['land-rover/discovery'],[('tata:rover40efi','3.9L V8',r'3\.9')],{}),
('tata|Range Rover|Range Rover Classic',['land-rover/range-rover'],[('tata:rover40efi','4.2L V8',r'4\.2')],{}),
('suzuki|Suzuki|Samurai',['suzuki/samurai'],[('suzuki:g13','1.3L four',r'1\.3')],{}),
('suzuki|Suzuki|Sidekick',['suzuki/sidekick'],[('suzuki:g16','1.6L four, 16-valve',r'16V'),('suzuki:g16','1.6L four',r'1\.6')],{}),
(MZ+'MPV',['mazda/mpv'],[('mazda:mpv30','3.0L V6',r'3\.0')],{}),
(D+'Caravan',['dodge/caravan'],[],{}),
# cars
(T+'Camry',['toyota/camry'],[('toyota:5sfe','2.2L four',r'2\.2')],{}),
(T+'Corolla',['toyota/corolla'],[('toyota:celica18','1.8L four',r'1\.8'),('toyota:4afe','1.6L four',r'1\.6')],{}),
(T+'Tercel',['toyota/tercel'],[('toyota:3ee','1.5L four',r'1\.5')],{}),
(T+'MR2',['toyota/mr2'],[('toyota:5sfe','2.2L four',r'2\.2')],{}),
(T+'Celica',['toyota/celica'],[('toyota:5sfe','2.2L four',r'2\.2')],{}),
(LX+'ES',['lexus/es'],[('toyota:3vzfe','3.0L V6','h185',(1992,1993)),('toyota:1mzfe','3.0L V6','h188')],{}),
(LX+'GS',['lexus/gs'],[('toyota:2jz','3.0L inline-six',r'3\.0')],{}),(LX+'SC',['lexus/sc'],[],{}),
(H+'Accord',['honda/accord'],[('honda:f22a','2.2L four',r'2\.2')],{}),
(H+'Prelude',['honda/prelude'],[('honda:h23','2.3L four',r'2\.3')],{}),
(H+'Civic',['honda/civic'],[('honda:d15sol','1.5L four',r'1\.5')],{}),
(H+'Del Sol',['honda/del-sol'],[('honda:d16z6','1.6L VTEC four',r'1\.6')],{}),
('honda|Acura|Integra',['acura/integra'],[('honda:b17a1','1.8L four',r'1\.8')],{}),
(N+'Altima',['nissan/altima'],[],{}),
(F+'Taurus',['ford/taurus'],[('ford:vulcan30','3.0L V6',r'3\.0')],{}),
(F+'Escort',['ford/escort'],[('ford:cvh19','1.9L four',r'1\.9')],{}),
(F+'Crown Victoria',['ford/crown-victoria'],[('ford:crown462v','4.6L V8, single exhaust','h190')],{}),
(F+'Probe',['ford/probe'],[('ford:mazdaf2','2.2L four',r'2\.2')],{}),
(F+'Tempo',['ford/tempo'],[('ford:vulcan30','3.0L V6',r'3\.0')],{}),(F+'Thunderbird',['ford/thunderbird'],[],{}),
(M+'Sable',['mercury/sable'],[],{}),(M+'Cougar',['mercury/cougar'],[('ford:essex38','3.8L V6',r'3\.8')],{}),
('ford|Lincoln|Continental',['lincoln/continental'],[('ford:essex38','3.8L V6',r'3\.8')],{}),
(BU+'Century',['buick/century'],[('gm:b33','3.3L V6',r'3\.3'),('gm:v3100','3.1L V6',r'3\.1')],{}),
(BU+'Regal',['buick/regal'],[('gm:l27','3.8L V6','h170'),('gm:l36','3.8L V6','h205')],{}),
(BU+'Riviera',['buick/riviera'],[('gm:l27','3.8L V6','h170')],{}),
(PO+'Grand Prix',['pontiac/grand-prix'],[('gm:gm60v6','3.1L V6','h140'),('gm:v3100','3.1L V6','h160')],{}),
(PO+'Sunbird',['pontiac/sunbird'],[('gm:bra18','2.0L four',r'2\.0')],{}),
(OL+'Cutlass Ciera',['oldsmobile/cutlass-ciera'],[],{}),
(C+'Caprice',['chevrolet/caprice'],[],{}),(C+'Cavalier',['chevrolet/cavalier'],[],{}),
('stellantis|Chrysler|New Yorker',['chrysler/new-yorker'],[],{}),
(D+'Daytona',['dodge/daytona'],[('stellantis:k25','2.5L four',r'2\.5')],{}),
('subaru|Subaru|Legacy',['subaru/legacy'],[('subaru:ej22','2.2L boxer four',r'2\.2')],{}),
('subaru|Subaru|Impreza',['subaru/impreza'],[('subaru:ej18','1.8L boxer four',r'1\.8')],{}),
(V+'Golf',['volkswagen/golf'],[('vw:i420','2.0L four',r'2\.0')],{}),(V+'Jetta',['volkswagen/jetta'],[('vw:i420','2.0L four',r'2\.0')],{}),
(V+'Passat',['volkswagen/passat'],[('vw:i420v16','2.0L 16-valve four','h134'),('vw:vr628','2.8L VR6',r'2\.8'),('vw:tdi19','1.9L turbo-diesel four','Diesel')],{}),
(MI+'Galant',['mitsubishi/galant'],[('mitsubishi:4g63n','2.0L four',r'2\.0')],{}),
(MI+'Diamante',['mitsubishi/diamante'],[('mitsubishi:6g72','3.0L V6',r'3\.0')],{}),
(MI+'Mirage',['mitsubishi/mirage'],[('mitsubishi:mir15','1.5L four',r'1\.5')],{}),
(MI+'Eclipse',['mitsubishi/eclipse'],[('mitsubishi:4g37','1.8L four',r'1\.8')],{}),
(MZ+'Protegé',['mazda/protege'],[('mazda:protege18','1.8L four',r'1\.8'),('mazda:protege15','1.5L four',r'1\.5')],{}),
(MZ+'RX-7',['mazda/rx-7'],[],{}),
('hyundai|Hyundai|Elantra',['hyundai/elantra'],[('hyundai:elan16','1.6L four',r'1\.6')],{}),
('mercedes|Mercedes-Benz|E-Class',['mercedes-benz/e-class'],[('mercedes:m104','3.2L inline-six',r'3\.2')],{}),
]
FULL={'S':'S'}
def tidy(t):
    t=re.sub(r'^(Sport Utility|Window|Extended Window|Extended|Short Bed|Long Bed|EL Short Bed|Van|S10|S10 Blazer|S10 Extended Cab)$','',t);t=re.sub(r' (2|4)D$','',t)
    t=re.sub(r' (Minivan|Sport Utility|SUV|Hatchback|Liftback|Sport Sedan|Luxury Sedan|Sport Coupe|Convertible SUV|Cruiser|4WD)$','',t)
    return t.strip()
SUBS={LX+'ES':{'300':'ES 300'},LX+'GS':{'300':'GS 300'},LX+'SC':{'300 Sport':'SC 300','400 Sport':'SC 400'},F+'Thunderbird':{'Super':'Super Coupe','Sport':'Sport Coupe'},T+'Celica':{'GT Sport':'GT','ST Sport':'ST'},
 MI+'Galant':{'GSX Sport':'GSX','GS Sport':'GS','VR-4 Sport':'VR-4','GSR Sport':'GSR','LS Sport':'LS'},MI+'Diamante':{'LS Luxury':'LS','ES Luxury':'ES'},MI+'Eclipse':{'GSX AWD':'GSX'},MZ+'MPV':{'4WD':''},F+'Crown Victoria':{'Touring':'Touring Sedan'}}
def sub_(k):
    m=SUBS.get(k,{})
    def f(t):
        t=tidy(t);t=m.get(t,t)
        return '' if t.lower().strip('() ') in('extended','ext') else t
    return f
for k,s,new,kw in MAP:
    deep(k,s,new=new,cap=40000,trimsub=sub_(k),wag=False,**kw)

# ---------------- second engines: KBB prints a horsepower range and the list of engines for the year
eng('bmw','m73','5.4L / 5.6L V12 (8 Series)','A1','V12','g',"The twelve-cylinder in the later 850Ci and the larger one in the 850CSi.")
OPT=json.load(open('/tmp/claude-0/s/476234644542/scratchpad/v238/opt.json'));BASEPW=json.load(open('/tmp/claude-0/s/476234644542/scratchpad/v238/base_pw.json'));RSKIP=[];TBAD=[]
def P2(k,sl,ys,end,eid,label,trims=None,exp=None):
    core.cur=dict(key=k,kbb=sl,wiki=None);out=[]
    for y in ys:
        v=OPT['%s/%d'%(sl,y)];hp=v[end];assert v['lo']!=v['hi'],(sl,y);assert exp is None or hp==exp,(sl,y,hp)
        if out and out[-1][2]==hp and y-out[-1][1]<=3: out[-1][1]=y;out[-1][3].append(y)
        else: out.append([y,y,hp,[y],v])
    m=k.split('|')[2]
    for a,b_,hp,yy,v in out:
        if any(r[0]==k and r[1]==eid and r[4]==hp and r[2]<=b_ and r[3]>=a for r in BASEPW): RSKIP.append((k,eid,a,hp));continue
        if trims:
            alln=' '.join(n for y in yy for n in KD['%s/%d'%(sl,y)]['names'])
            bad=[t for t in trims.split(' / ') if t.split()[0] not in alln]
            if bad: TBAD.append((k,yy,trims,bad,sorted({n for y in yy for n in KD['%s/%d'%(sl,y)]['names']})[:12]))
        E=v['eng'];x='The page prints a range of %d to %d hp%s. This is the %s end of that range. The page does not say which engine each end belongs to, so the match is this atlas\'s reading.'%(v['lo'],v['hi'],' and lists these engines: '+'; '.join(E) if len(E)>1 else '','high' if end=='hi' else 'low')
        row(eid,a,b_,hp,0,trims or m,label,yy,x=x,slug=sl)
A_='vw|Audi|';BM='bmw|BMW|';CD='gm|Cadillac|';J='stellantis|Jeep|';E_='stellantis|Eagle|';KI='hyundai|Kia|';HY='hyundai|Hyundai|';SU='subaru|Subaru|';VO='geely|Volvo|';SA='gm|Saab|';PL='stellantis|Plymouth|';OLD_=OL
KEYS={tuple(r[0].split('|')[1:]):r[0] for r in BASEPW}
def kk(b,m): return KEYS[(b,m)]
yr=lambda a,b:list(range(a,b+1))
for q in [
# trucks, vans, SUVs
(G+'Jimmy','gmc/jimmy',[1992,1993],'hi','gm:syclone43','4.3L turbo V6','Typhoon',280),
(F+'Explorer','ford/explorer',[1997,1998,1999],'lo','ford:cologne40ohv','4.0L pushrod V6',None,160),
(I+'Trooper','isuzu/trooper',[1992,1993],'hi','gm:isu32','3.2L V6, higher-output version',None,190),
('tata|Range Rover|Range Rover Classic','land-rover/range-rover',[1993],'lo','tata:rover40efi','3.9L V8',None,182),
(MI+'Montero','mitsubishi/montero',[1994],'hi','mitsubishi:6g74','3.5L V6'),(MI+'Montero','mitsubishi/montero',[1995],'lo','mitsubishi:6g72','3.0L V6'),(MI+'Montero','mitsubishi/montero',[1996],'hi','mitsubishi:6g74','3.5L V6'),
(MI+'Montero Sport','mitsubishi/montero-sport',[1999,2000],'hi','mitsubishi:6g74','3.5L V6',None,200),
('suzuki|Suzuki|Sidekick','suzuki/sidekick',[1992],'lo','suzuki:g16','1.6L four, 8-valve',None,80),('suzuki|Suzuki|Sidekick','suzuki/sidekick',[1993,1994],'hi','suzuki:g16','1.6L four, 16-valve',None,95),
('suzuki|Suzuki|Sidekick','suzuki/sidekick',[1996,1998],'hi','suzuki:j18a','1.8L four','Sport JS / Sport JX / Sport JLX',120),
(J+'Cherokee','jeep/cherokee',[2014,2017],'hi','stellantis:pent32','3.2L V6',None,271),(J+'Wrangler','jeep/wrangler',[1994],'lo','stellantis:amc25','2.5L four',None,123),
(J+'Comanche','jeep/comanche',[1992],'lo','stellantis:amc25','2.5L four',None,130),
(kk('Mazda','B-Series'),'mazda/b-series-cab-plus',[1994,1995,1996],'hi','ford:cologne40ohv','4.0L V6','B4000',160),(kk('Mazda','B-Series'),'mazda/b-series',[1997],'hi','ford:cologne40ohv','4.0L V6','B4000',160),
(kk('Mazda','B-Series'),'mazda/b-series-cab-plus',[1998,1999],'hi','ford:cologne40ohv','4.0L V6','B4000',160),
('ford|Lincoln|Nautilus','lincoln/nautilus',[2019],'hi','ford:eb27','2.7L EcoBoost V6',None,335),(F+'Flex','ford/flex',[2018],'hi','ford:eb35','3.5L EcoBoost V6',None,365),
(F+'Edge','ford/edge',[2011],'hi','ford:cyclone37','3.7L V6','Sport',305),
(MI+'Expo','mitsubishi/expo',[1993],'lo','mitsubishi:4g93','1.8L four',None,113),
# cars
(A_+'A8','audi/a8',[1998,1999],'hi','vw:v842','4.2L V8',None,300),
(BM+'8 Series','bmw/8-series',[1995],'hi','bmw:m73','5.6L V12','850CSi',372),(BM+'8 Series','bmw/8-series',[1996,1997],'hi','bmw:m73','5.4L V12','850Ci',322),
(BU+'Park Avenue','buick/park-avenue',[1995],'hi','gm:l67s1','3.8L supercharged V6','Ultra',225),(BU+'Regal','buick/regal',[1997,1998,1999],'hi','gm:l67','3.8L supercharged V6','GS',240),
(CD+'Eldorado','cadillac/eldorado',[1994,1995,1997,2000],'hi','gm:ld8','4.6L Northstar V8, higher-output version','Touring Coupe'),
(CD+'Seville','cadillac/seville',[1995,1996],'hi','gm:ld8','4.6L Northstar V8, higher-output version','STS',300),
(C+'Impala','chevrolet/impala',[2000],'hi','gm:l36','3.8L V6','LS',200),
(C+'Monte Carlo','chevrolet/monte-carlo',[1995,1996],'lo','gm:v3100','3.1L V6','LS',160),(C+'Monte Carlo','chevrolet/monte-carlo',[1997],'hi','gm:lq1','3.4L twin-cam V6','Z34',215),(C+'Monte Carlo','chevrolet/monte-carlo',[2000],'hi','gm:l36','3.8L V6','SS',200),
(D+'Daytona','dodge/daytona',[1993],'hi','stellantis:turbo3','2.2L turbo four','IROC R/T',224),
(E_+'Summit','eagle/summit',[1993,1996],'hi','mitsubishi:4g64','2.4L four','Wagon',136),(E_+'Summit','eagle/summit',[1996],'lo','mitsubishi:mir15','1.5L four',None,92),
(F+'Contour','ford/contour',[1995],'hi','ford:duratec25','2.5L V6',None,170),(F+'Escort','ford/escort',[1996],'lo','ford:cvh19','1.9L four',None,88),
(F+'Fusion','ford/fusion',[2006],'lo','ford:duratec2023','2.3L four',None,160),
(F+'Taurus','ford/taurus',[1992,1993],'hi','ford:sho30','twin-cam V6','SHO',220),(F+'Tempo','ford/tempo',[1993,1994],'hi','ford:vulcan30','3.0L V6',None,130),
(F+'Thunderbird','ford/thunderbird',[1992],'lo','ford:essex38','3.8L V6',None,140),(F+'Thunderbird','ford/thunderbird',[1992,1995],'hi','ford:supercoupe38','3.8L supercharged V6','Super Coupe'),
('gm|Geo|Metro','geo/metro',[1995],'hi','suzuki:g13','1.3L four',None,70),
(H+'Accord','honda/accord',[1992,1993],'hi','honda:f22a','2.2L four, higher-output version',None,140),(H+'Accord','honda/accord',[1994],'hi','honda:f22a','2.2L VTEC four','EX',145),(H+'Accord','honda/accord',[1998],'hi','honda:j30na','3.0L V6',None,200),
(H+'Civic','honda/civic',[1992],'lo','honda:d15sol','1.5L four, lowest-output version',None,70),(H+'Del Sol','honda/del-sol',[1993],'lo','honda:d15sol','1.5L four','S',102),(H+'Prelude','honda/prelude',[1992],'lo','honda:f22a','2.2L four','S',135),
(HY+'Accent','hyundai/accent',[1996,1997],'hi','hyundai:acc15','1.5L four, 16-valve',None,105),(HY+'Sonata','hyundai/sonata',[1999],'lo','hyundai:son24','2.4L four',None,149),
(KI+'Sephia','kia/sephia',[1996],'hi','hyundai:sephbp','1.8L four',None,122),
('ford|Lincoln|Town Car','lincoln/town-car',[1998],'lo','ford:crown462v','4.6L V8, standard version',None,205),
(MZ+'626','mazda/626',[1993,1995],'hi','mazda:millenia25','2.5L V6',None,164),(MZ+'626','mazda/626',[1996],'hi','mazda:millenia25','2.5L V6',None,160),(MZ+'626','mazda/626',[1997],'lo','mazda:mazda20fs','2.0L four',None,114),(MZ+'626','mazda/626',[1998],'hi','mazda:millenia25','2.5L V6',None,170),
(MZ+'MX-6','mazda/mx-6',[1993,1995],'hi','mazda:millenia25','2.5L V6',None,164),(MZ+'MX-6','mazda/mx-6',[1996],'lo','mazda:mazda20fs','2.0L four',None,114),(MZ+'MX-6','mazda/mx-6',[1997],'hi','mazda:millenia25','2.5L V6',None,164),
(MZ+'Millenia','mazda/millenia',[1995],'hi','mazda:milleniamiller','2.3L Miller-cycle V6','S',210),(MZ+'Protegé','mazda/protege',[1996],'hi','mazda:protege18','1.8L four','ES',122),
('mercedes|Mercedes-Benz|E-Class','mercedes-benz/e-class',[1995],'lo','mercedes:om606','3.0L diesel inline-six','E 300 Diesel',134),('mercedes|Mercedes-Benz|E-Class','mercedes-benz/e-class',[1995],'hi','mercedes:m119','4.2L V8','E 420',275),
(MI+'3000GT','mitsubishi/3000gt',[1999],'lo','mitsubishi:6g72','3.0L V6, lowest-output version',None,161),
(MI+'Diamante','mitsubishi/diamante',[1992],'hi','mitsubishi:6g72','3.0L V6, higher-output version',None,202),(MI+'Diamante','mitsubishi/diamante',[1994],'lo','mitsubishi:6g72','3.0L V6, lower-output version',None,175),
(MI+'Eclipse','mitsubishi/eclipse',[1992,1994],'hi','mitsubishi:4g63','2.0L turbo four','GS DOHC Turbo / GSX'),
(MI+'Galant','mitsubishi/galant',[1992],'hi','mitsubishi:4g63','2.0L turbo four','VR-4',195),
(MI+'Mirage','mitsubishi/mirage',[1993,1995,1997],'hi','mitsubishi:mir18','1.8L four',None,113),(MI+'Mirage','mitsubishi/mirage',[1998],'lo','mitsubishi:mir15','1.5L four',None,92),(MI+'Mirage','mitsubishi/mirage',[1999],'hi','mitsubishi:mir18','1.8L four',None,113),
(N+'Sentra','nissan/sentra',[2000],'hi','nissan:sr20de','2.0L four','SE',145),
(OL+'Achieva','oldsmobile/achieva',[1993],'lo','gm:quadohc','2.3L four',None,115),(OL+'Achieva','oldsmobile/achieva',[1997],'hi','gm:v3100','3.1L V6',None,155),
(PL+'Laser','plymouth/laser',[1993,1994],'lo','mitsubishi:4g37','1.8L four',None,92),(PL+'Laser','plymouth/laser',[1993,1994],'hi','mitsubishi:4g63','2.0L turbo four','RS Turbo',195),
(PL+'Sundance','plymouth/sundance',[1994],'lo','stellantis:k22','2.2L four',None,93),
(PO+'Grand Prix','pontiac/grand-prix',[1992,1993],'hi','gm:lq1','3.4L twin-cam V6'),(PO+'Grand Prix','pontiac/grand-prix',[1997,1999],'lo','gm:v3100','3.1L V6','SE',160),
(PO+'Sunbird','pontiac/sunbird',[1993,1994],'hi','gm:gm60v6','3.1L V6',None,140),
(SA+'9-3','saab/9-3',[2000],'hi','gm:saab23t','2.3L high-output turbo four','Viggen',230),(SA+'9-5','saab/9-5',[2000],'hi','gm:saab23t','2.3L high-output turbo four','Aero',230),
(SA+'900','saab/900',yr(1994,1998),'hi','gm:saab20t','2.0L turbo four',None,185),
(SU+'Impreza','subaru/impreza',[1995,1996],'hi','subaru:ej22','2.2L boxer four',None,135),(SU+'Impreza','subaru/impreza',[1998,1999],'hi','subaru:ej25','2.5L boxer four','2.5 RS',165),
(SU+'Legacy','subaru/legacy',[1992,1994],'hi','subaru:ej22','2.2L turbo boxer four',None,160),(SU+'Legacy','subaru/legacy',[1996],'hi','subaru:ej25','2.5L boxer four',None,155),(SU+'Legacy','subaru/legacy',[1997,1998,1999],'hi','subaru:ej25','2.5L boxer four',None,165),
('suzuki|Suzuki|Esteem','suzuki/esteem',[2000],'hi','suzuki:j18a','1.8L four',None,122),
(T+'Camry','toyota/camry',[1992,1993],'hi','toyota:3vzfe','3.0L V6',None,185),(T+'Camry','toyota/camry',[1994,1995,1996],'hi','toyota:1mzfe','3.0L V6',None,188),
(T+'Celica','toyota/celica',[1993],'lo','toyota:4afe','1.6L four','ST',103),(T+'Celica','toyota/celica',[1993],'hi','toyota:3sgte','2.0L turbo four','All-Trac',200),(T+'Celica','toyota/celica',[1994],'hi','toyota:5sfe','2.2L four','GT',135),
(T+'Corolla','toyota/corolla',[1993],'lo','toyota:4afe','1.6L four',None,105),(T+'Corolla','toyota/corolla',[1995,1997],'hi','toyota:celica18','1.8L four',None,105),
(kk('Toyota','Solara'),'toyota/solara',[1999],'hi','toyota:1mzfe','3.0L V6',None,200),
(V+'Beetle','volkswagen/beetle',[2012],'lo','vw:i525','2.5L five',None,170),
(V+'Golf','volkswagen/golf',[1998,1999],'hi','vw:vr628','2.8L VR6','GTI VR6',172),(V+'Golf','volkswagen/golf',[2000],'lo','vw:tdi19','1.9L turbo-diesel four','TDI',90),(V+'Golf','volkswagen/golf',[2000],'hi','vw:ea113_18t','1.8L turbo four',None,150),
(V+'Jetta','volkswagen/jetta',[1995,1998,1999],'hi','vw:vr628','2.8L VR6','GLX',172),(V+'Jetta','volkswagen/jetta',[1998],'lo','vw:tdi19','1.9L turbo-diesel four','TDI',90),(V+'Jetta','volkswagen/jetta',[2000],'lo','vw:tdi19','1.9L turbo-diesel four','TDI',90),(V+'Jetta','volkswagen/jetta',[2000],'hi','vw:vr628','2.8L VR6',None,174),
(V+'New Beetle','volkswagen/new-beetle',[1998,1999],'lo','vw:tdi19','1.9L turbo-diesel four','TDI',90),(V+'New Beetle','volkswagen/new-beetle',[1999],'hi','vw:ea113_18t','1.8L turbo four',None,150),
(V+'Passat','volkswagen/passat',[1993],'hi','vw:vr628','2.8L VR6','GLX',172),(V+'Passat','volkswagen/passat',[1997],'hi','vw:vr628','2.8L VR6','GLX',172),(V+'Passat','volkswagen/passat',[1995],'lo','vw:i420','2.0L four','GLS',115),
(V+'Passat','volkswagen/passat',[1998],'lo','vw:tdi19','1.9L turbo-diesel four',None,90),(V+'Passat','volkswagen/passat',[1998,1999,2000],'hi','vw:v628','2.8L V6',None,190),
(VO+'850','volvo/850',[1994],'lo','geely:b5254s','2.4L five',None,168),(VO+'850','volvo/850',[1996],'hi','geely:v5t','2.3L turbo five',None,240),
(VO+'940','volvo/940',[1994],'lo','geely:redblock','2.3L four',None,114),(VO+'C70','volvo/c70',[1999],'lo','geely:v5t','2.4L turbo five',None,190),(VO+'C70','volvo/c70',[2000],'hi','geely:v5t','2.3L turbo five',None,236),
(VO+'S80','volvo/s80',[1999],'lo','geely:early6','2.9L inline-six','2.9',201),
]: P2(*q)
# models where KBB lists one engine for every trim: name the trims in the rating
ONE={(MZ+'MPV',1992):None,('suzuki|Suzuki|Samurai',1992):'JA / JL',(T+'Tercel',1992):'Standard / DX / LE',(SU+'Impreza',1993):'Base / L / LS',('ford|Lincoln|Continental',1992):'Executive / Signature',(MI+'Galant',1993):'S / ES / LS',(MZ+'Protegé',1993):'DX / LX',(LX+'ES',1992):'ES 300',(LX+'ES',1994):'ES 300',(LX+'GS',1993):'GS 300',(F+'Crown Victoria',1992):'Base / LX / Touring Sedan',(T+'Corolla',1992):'Standard / Deluxe / LE'}
for e in ROWS:
    for r in ROWS[e]:
        for (k,y),t in ONE.items():
            if t and k.endswith('|'+r[0].split(':')[-1]) and r[1]==y and r[5].startswith(k.split('|')[2]+' · '): r[5]=t+' · '+r[5].split(' · ',1)[1]
# torque that KBB prints for ratings the atlas already had
KFIX=[]
def kf(eid,k,y1,hp,sl,y):
    v=KD['%s/%d'%(sl,y)]['cols'][0];assert num(v['hp'])==hp,(sl,y,v);KFIX.append([eid,k,y1,hp,num(v['tq']),'u'+kurl(y,sl),"KBB's %d %s page"%(y,k.split('|')[2])])
kf('gm:cav22',C+'Cavalier',1992,110,'chevrolet/cavalier',1992);kf('gm:l35',OL+'Bravada',1992,200,'oldsmobile/bravada',1993);kf('gm:isu32',I+'Trooper',1992,175,'isuzu/trooper',1992)
kf('ford:windsor302',F+'Thunderbird',1990,200,'ford/thunderbird',1992);kf('nissan:ka24',N+'Altima',1993,150,'nissan/altima',1993)
def dif(eid,k,y,hp,text): core.cur=dict(key=k,kbb='x',wiki=None);differ(eid,y,hp,text)
dif('toyota:5sfe',T+'Camry',1993,135,"KBB's 1993 page prints 135 hp. Its 1992, 1994, 1995 and 1996 pages print 125 hp for what is listed as the same 2.2L four.")
dif('honda:d15sol',H+'Civic',1994,70,"KBB prints 70 hp in its 1994 table but 102 hp in its 1992 one. Its pages give a range of 70 to 125 hp for both years, so the 70 hp figure belongs to the lowest-output version.")
if __name__=='__main__':
    auto.finish_trims()
    print(len(DP.LINK),'links',len(ROWS),'rows engines',sum(map(len,TRIMS.values())),'trims',sum(map(len,NOTES.values())),'notes',len(DIFF),'differ')
    for e in ROWS:
        for r in ROWS[e]: print(e,r[:6])
    for l in DP.LOG: print(l)
    print('OVER',DP.OVER);print('RSKIP',RSKIP);[print('TBAD',t) for t in TBAD]
    for k,v in DIFF.items(): print(k,v)
    print({k:[x['t'] for x in v] for k,v in TRIMS.items()})
