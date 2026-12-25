# v238: trucks and SUVs, 1960 to 1993
import json,re,sys
from core import *
import core
from hlp import tr,tm,T,E as EP,D as DT,N as NH,P as PB,BS,CB,C
SV='/tmp/claude-0/s/476234644542/scratchpad/v238/'
def on(k,wiki=None): core.cur=dict(key=k,kbb='',wiki=W+wiki if wiki else core.ABW.get(k))
BASE=json.load(open(SV+'base_pw.json'));FIX=[];DUP=[]
def have(k,e,a,b,hp):
    return [r for r in BASE if r[0]==k and r[1]==e and r[4]==hp and r[2]<=b and r[3]>=a]
def R(L,b='n'):
    for r in L: o(r[0],r[1],r[2],r[3],r[4],r[5],r[8] if len(r)>8 else b,r[6] if len(r)>6 else '',r[7] if len(r)>7 and r[7] else 'w')
# ConceptCarz spec pages: hp and torque are read from the parsed page, never typed
CZP={}
exec(open(SV+'czl.py').read().split("if __name__")[0].replace("open(f)","open(SV+f)"))
CZP=load()
IXU={re.search(r'/([sz]\d+)/',u)[1]:u for u in json.load(open(SV+'other/ix.json')) if 'conceptcarz.com' in u and re.search(r'/([sz]\d+)/',u)}
def CZ(s,L,years=None,b=None):
    """L: (index, engine id, trims, label[, extra][, 'notq'])"""
    P=CZP[s];y=P['y'];a,z=years or (y,y);k=core.cur['key'];site="ConceptCarz's %d %s page"%(y,re.sub(r'^\w+ ','',P['t'],count=1) if not P['t'].startswith('Imperial') else P['t'])
    for q in L:
        i,e,t,l=q[:4];x=q[4] if len(q)>4 else '';nt=len(q)>5
        hp,tq=P['e'][i][1],0 if nt else P['e'][i][2]
        assert hp==int(hp) and tq==int(tq) and hp,(s,i);hp,tq=int(hp),int(tq)
        d=have(k,e,a,z,hp)
        if d:
            DUP.append((k,e,a,hp,tq))
            for r in d:
                if tq and not r[5] and r[2]<=y<=r[3]: FIX.append([e,k,r[2],hp,tq,'u'+IXU[s],site])
            continue
        o(e,(a,z),hp,tq,t,l,b or ('g' if y<1972 else 'n'),x,IXU[s])
G='gm|Chevrolet|';GC='gm|GMC|';CA='gm|Cadillac|';BU='gm|Buick|';OL='gm|Oldsmobile|';PO='gm|Pontiac|';F='ford|Ford|';M='ford|Mercury|';LI='ford|Lincoln|';PL='stellantis|Plymouth|';DD='stellantis|Dodge|';CH='stellantis|Chrysler|';JP='stellantis|Jeep|';AM='stellantis|AMC|';ST='independents|Studebaker|';IH='vw|International|'
JT='https://terryhowe.github.io/JeepTech/engine/factory/'

# ---------------------------------------------------------------- engine cards
eng('gm','isug200','1.9L Isuzu G200Z I4 (LR1)','IS','I4','g',"The Isuzu-built four that was the base engine of the 1982 Chevrolet S-10 and GMC S-15. GM's own 2.0L four joined it for 1983, and it stayed on for California.")
CK=lambda n: W+'Chevrolet_C/K_(%s_generation)'%n
SX="This figure comes from the C/K pickup's engine table. Wikipedia's Suburban article lists the same engine for the Suburban in these years."
# ---------------------------------------------------------------- Suburban 1960-91, Chevrolet and GMC
for k,gmc in((G+'Suburban',0),(GC+'Suburban',1)):
    on(k,'Chevrolet_Suburban')
    A='C10 / C20 / K10 / K20' if not gmc else 'C1000 / C2500 / K1000 / K2500'
    A='Suburban Carryall'
    def Q(L,p,b): R([(e,y,h,t,tm_,l,SX+(' '+x if x else ''),p) for e,y,h,t,tm_,l,x in L],b)
    Q([('gm:stove235',(1960,1962),135,217,A,'235 inline-six','')] if not gmc else [],CK('first'),'g')
    Q([('gm:atlas14',(1963,1965),140,220,A,'230 inline-six',''),('gm:six292',(1963,1966),165,280,A,'292 inline-six',''),('gm:sbc283',(1960,1966),160,270,A,'283 V8',''),('gm:atlas14',1966,155,235,A,'250 inline-six',''),('gm:sbc327',1966,220,320,A,'327 V8','')],CK('first'),'g')
    if gmc: Q([('gm:gmc305',(1960,1961),150,260,A,'305 GMC V6, 305A',''),('gm:gmc305',(1961,1966),165,280,A,'305 GMC V6, 305D / 305E','')],CK('first'),'g')
    B='C10 / C20 / K10 / K20' if not gmc else 'Suburban'
    Q([('gm:atlas14',(1970 if not gmc else 1969,1972),155,235,B,'250 inline-six',''),('gm:six292',(1969,1972),170,275,B,'292 inline-six',''),('gm:sbc307',(1969,1972),200,300,B,'307 V8',''),('gm:atlas15',(1969,1972),250,350,B,'350 V8',''),('gm:bbtruck',(1968,1970),325,410,B,'396 V8',''),('gm:bbtruck',(1971,1972),300,340,B,'402 V8','')],CK('second'),'g')
    if gmc: Q([('gm:gmc305',(1967,1969),165,280,B,'305 GMC V6','')],CK('second'),'g')
    D1='Custom / Custom Deluxe / Cheyenne Super' if not gmc else 'Custom / Super Custom / Sierra Grande'
    D2='Custom Deluxe / Scottsdale / Silverado' if not gmc else 'Sierra Classic'
    p=CK('third')
    Q([('gm:atlas14',(1973,1974),105,185,D1,'250 inline-six',''),('gm:atlas14',(1975,1978),105,185,D2,'250 inline-six',''),('gm:atlas14',1979,130,210,D2,'250 inline-six',''),
       ('gm:sbc307',1973,130,220,D1,'307 V8',''),
       ('gm:atlas15',(1973,1974),175,275,D1,'350 V8, four-barrel',''),('gm:atlas15',(1975,1986),175,275,D2,'350 V8, four-barrel',''),
       ('gm:atlas15',(1973,1974),160,260,D1,'350 V8, heavy-duty version',''),('gm:atlas15',(1975,1986),160,260,D2,'350 V8, heavy-duty version',''),
       ('gm:bbtruck',(1973,1974),230,360,D1,'454 V8','It was offered in the rear-drive Suburbans.'),('gm:bbtruck',(1975,1986),230,360,D2,'454 V8','It was offered in the rear-drive Suburbans.'),
       ('gm:sbc400',(1976,1980),185,300,D2,'400 V8','It was offered in the four-wheel-drive Suburbans.'),
       ('gm:sbc305c',(1977,1980),160,235,D2,'305 V8',''),('gm:sbc305c',(1981,1986),130,240,D2,'305 V8',''),
       ('gm:lh6',(1982,1986),148,246,D2,'6.2L diesel V8, heavy-duty version',''),('gm:lh6',(1982,1986),135,240,D2,'6.2L diesel V8',''),
       ('gm:l03',1987,170,260,'R10 / V10','305 V8, fuel-injected',''),
       ('gm:l05',(1987,1991),210,300,'R/V 10 / R/V 20' if not gmc else 'R/V 1500 / R/V 2500','350 V8, fuel-injected',''),
       ('gm:bb454',(1987,1991),230,385,'R20' if not gmc else 'R2500','454 V8, fuel-injected','It was offered in the rear-drive Suburbans.'),
       ('gm:lh6',(1987,1991),148,246,'R/V 20' if not gmc else 'R/V 2500','6.2L diesel V8, heavy-duty version','')],p,'n')
    nm='GMC' if gmc else 'Chevrolet'
    L=[('Carryall (1960–66)',1960,1966,'The two-door, truck-based wagon of the 1960s. This was the first Suburban with factory four-wheel drive, sold as the K series.'),
       ('Three-door Suburban',1967,1972,'One door on the driver side and two on the passenger side. The wheelbase grew to 127 inches, and a 3/4-ton 20 series joined.'),
       ('Four-door Suburban',1973,1991,'The first Suburban with four side doors. It shared its doors and roofline with the crew-cab pickup, in half-ton and 3/4-ton form.')]
    L+=[('Custom Deluxe',1975,1991,'The base trim from 1975.'),('Scottsdale',1975,1991,'The middle trim from 1975.'),('Silverado',1975,1991,'The top trim. It replaced Cheyenne Super for 1975.'),('Cheyenne Super',1973,1974,'The top trim of the first two four-door years.')] if not gmc else [('Sierra Grande',1973,1974,'The top GMC trim of the first four-door years.'),('Sierra Classic',1975,1991,'The top GMC trim from 1975, the match for the Chevrolet Silverado.')]
    tr(L)
    if k==GC+'Suburban': tm([(EP,'305 V6 in the GMC','GMC Suburbans came with their own 305 cu in V6, borrowed from the medium-duty truck line. Wikipedia describes it as strong on torque with poor fuel economy. The Chevrolet never had it.')])
    tm([(NH,'R/V Suburban','The 1987 to 1991 name for the older square-bodied Suburban. The C and K letters went to the new pickups that arrived for 1988, so the rear-drive wagon became the R series and the four-wheel-drive one the V series.'),
        (NH,'Carryall','The older name for the wagon-bodied truck. Chevrolet and GMC used it through the 1960s, and the 1973 four-door dropped it.')])
    yn(1960,1960,'New body, new independent front suspension and, for the first time, a factory four-wheel-drive version.')
    yn(1973,1973,'New four-door body, sharing its doors with the crew-cab pickup. The 307 V8 is offered this year only.')
    yn(1980,1980,'The V8 becomes standard, and four-wheel-drive Suburbans change from a full-time to a part-time system.')
    yn(1981,1981,'Four-speed automatic becomes an option, and four-wheel-drive models get automatic-locking front hubs.')
    yn(1982,1982,'The 6.2L diesel V8 joins the list.')
    yn(1987,1987,'The square-bodied Suburban is renamed R/V, and its gasoline engines gain fuel injection.')
    yn(1989,1989,'The largest styling change since 1973, with a grille like the new pickup.')
# ---------------------------------------------------------------- S-10 and S-15 first generation
S1=[('gm:isug200',(1982,1985),82,101,'1.9L four',''),('gm:cav20',(1983,1984),83,108,'2.0L four',''),('gm:luvd',(1984,1985),62,96,'2.2L diesel four',''),
    ('gm:ironduke',(1985,1986),92,134,'2.5L four',''),('gm:ironduke',(1987,1989),92,130,'2.5L four',''),('gm:ironduke',1990,94,130,'2.5L four',''),
    ('gm:gm60v6',1982,110,148,'2.8L V6',''),('gm:gm60v6',(1983,1984),110,145,'2.8L V6',''),('gm:gm60v6',1985,115,150,'2.8L V6',''),
    ('gm:gm60v6',(1986,1990),125,150,'2.8L V6, fuel-injected',''),('gm:lb4',(1988,1990),160,230,'4.3L V6','')]
on(G+'S-10','Chevrolet_S-10')
R([(e,y,h,t,'S-10',l,x) for e,y,h,t,l,x in S1]+[('gm:ironduke',(1991,1993),105,135,'S-10','2.5L four'),('gm:gm60v6',(1991,1993),125,150,'S-10','2.8L V6, fuel-injected'),('gm:lb4',1991,160,230,'S-10','4.3L V6'),('gm:lb4',1993,165,235,'S-10','4.3L V6'),('gm:l35',(1992,1993),195,260,'S-10','4.3L high-output V6')])
tr([('Tahoe',None,None,'An upper trim of the first S-10 line. On the Blazer it was renamed LS when the new model arrived for 1995, and the Tahoe name went to the full-size SUV.'),('Baja',1989,1991,'An appearance package for four-wheel-drive trucks: roll bar with off-road lights, tubular bumpers and a grille guard with fog lamps.'),
    ('Cameo / Cameo EL',1989,1991,'An appearance package for rear-drive trucks, with ground-effects moldings, a wraparound bumper and red, white or black paint.'),
    ('Extended cab',1983,1993,'A longer cab with room behind the seats, new for 1983.')])
tm([(NH,'Quarter-ton pickup','How GM described the S-10 at its launch. It was the first compact pickup built in the US by any of the big three.'),
    (NH,'Chicken tax','The 25% US tariff on imported trucks. It hurt the imported LUV and pushed GM to build its own small pickup, the S-10.')])
yn(1982,1982,'First year. The S-10 replaces the Isuzu-built LUV, with a 1.9L Isuzu four or a 2.8L V6.')
yn(1985,1985,"The 2.5L Iron Duke four arrives, in place of GM's 2.0L.")
yn(1988,1988,'The 4.3L V6 joins the list with 160 hp.')
veh(GC+'S-15','','Chevrolet_S-10',"GMC's version of the first Chevrolet S-10, sold from 1982 to 1990. For 1991 it was renamed the Sonoma.",
 'Figures are from the engine table Wikipedia prints for the S-10 and S-15 together.',[[1982,1990,'S-15','Fours from 1.9 to 2.5 liters, a 2.8 V6 and, from 1988, the 4.3 V6'],[1991,2004,'Sonoma','Same truck under a new name; see GMC Sonoma']])
R([(e,y,h,t,'S-15',l,x) for e,y,h,t,l,x in S1])
tr([('Extended cab',1983,1990,'A longer cab with room behind the seats, new for 1983.'),('Sierra trims',1982,1990,'The S-15 used Sierra names for its trim packages. GMC dropped them in 1991 so they would not be confused with the full-size Sierra.')])
tm([(NH,'S-15 to Sonoma','GMC renamed the S-15 the Sonoma for 1991, the same year the Syclone appeared. The truck underneath did not change.'),(NH,'S-15 Jimmy',"The SUV built from this truck. It has its own entry in the atlas as the GMC Jimmy.")])
yn(1982,1982,'First year, alongside the Chevrolet S-10.');yn(1988,1988,'The 4.3L V6 joins the list with 160 hp.');yn(1990,1990,'Last year under the S-15 name.')
on(GC+'Sonoma','Chevrolet_S-10')
R([('gm:ironduke',(1991,1993),105,135,'Sonoma','2.5L four'),('gm:gm60v6',(1991,1993),125,150,'Sonoma','2.8L V6, fuel-injected')])
tr([('Sonoma GT',1992,1992,"A rear-drive short-bed truck with the 195 hp V6 and a body kit styled after the Syclone. Only 806 were built.")])
yn(1991,1991,'The S-15 becomes the Sonoma, and the Syclone joins it.')
# S-10 Blazer / Jimmy
SB='Chevrolet_S-10_Blazer'
for k in(G+'S-10 Blazer',GC+'Jimmy'):
    on(k,SB);t='S-10 Blazer' if k[3]=='C' else 'S-15 Jimmy'
    R([('gm:cav20',(1983,1984),83,0,t,'2.0L four'),('gm:gm60v6',(1983,1984),110,0,t,'2.8L V6'),('gm:luvd',(1983,1984),58,0,t,'2.2L diesel four')])
    if k[3]!='C': R([('gm:lb4',1988,150,0,t,'4.3L V6'),('gm:lb4',(1989,1991),160,0,t,'4.3L V6')])
    yn(1983,1983,'First year, two-door only. Unlike the full-size Blazer and Jimmy, the roof does not come off.')
    yn(1988,1988,'The 4.3L V6 becomes an option.')
    yn(1989,1989,'The 4.3L V6 rises to 160 hp.')
    yn(1991,1991,'Four-door models arrive, on a wheelbase 6.5 inches longer. They went on sale in March 1990.')
    yn(1992,1992,'An electronic transfer case is offered for the first time, with a switch in place of the lever.')
    tr([('Two-door',1983,1994,'The original body, on a 100.5-inch wheelbase.'),('Four-door',1991,1994,'The longer wagon body, added in March 1990 as a 1991 model.')])
tm([(DT,'Smart-Trak','The all-wheel-drive system of the Oldsmobile Bravada, the third version of this SUV.')])
# ---------------------------------------------------------------- Aerostar
on(F+'Aerostar','Ford_Aerostar')
R([('ford:vulcan30',(1986,1993),145,165,'XL / XLT / Eddie Bauer','3.0L V6'),('ford:cologne40ohv',(1990,1997),160,220,'XL / XLT / Eddie Bauer','4.0L V6')])
FIX+=[['ford:lima',F+'Aerostar',1986,100,125,'u'+W+'Ford_Aerostar',"Wikipedia's Ford Aerostar article"],['ford:cologne2829',F+'Aerostar',1986,115,150,'u'+W+'Ford_Aerostar',"Wikipedia's Ford Aerostar article"]]
tr([('XL',1986,1997,'The base passenger van.'),('XLT',1986,1997,'The better-equipped passenger van, and one of the two trims offered with all-wheel drive.'),('Cargo Van',1986,1997,'The work version, without rear windows or seats. No Ford replaced it until the Transit Connect.')])
tm([(DT,'E-4WD',"The Aerostar's all-wheel drive, sold from 1990 to 1997 on the XLT and Eddie Bauer. A computer-controlled clutch in the center differential split the drive. It was built for wet roads and not for off-road use, and came only with the 4.0L V6 and automatic."),
    (NH,'VN1',"Ford's code for the Aerostar platform, the first Ford chassis known by a letter-and-number code."),
    (DT,'5,000-lb tow target','Ford designed the Aerostar to tow 5,000 pounds, the same goal as the Ranger. That is one reason it was rear-wheel drive when Chrysler\'s minivans were front-wheel drive.')])
yn(1986,1986,'First year. The 2.8L V6 is used only for the first few months, then the 3.0L V6 replaces it.')
yn(1988,1988,'The 3.0L V6 is the only engine for 1988 and 1989.')
yn(1990,1990,'The 4.0L V6 and all-wheel drive arrive.')
yn(1997,1997,'Last year. The 4.0L V6 gets a five-speed automatic, the first in a minivan.')
# ---------------------------------------------------------------- El Camino after 1973
on(G+'El Camino','Chevrolet_El_Camino')
EC='El Camino / Super Sport'
R([('gm:v6200',1978,95,0,EC,'200 V6'),('gm:v6229',1980,115,0,EC,'229 V6'),('gm:sbc267',1980,125,0,EC,'267 V8'),('gm:v6229',1981,110,0,EC,'229 V6'),('gm:buick231',1981,110,0,EC,'231 V6, California'),('gm:sbc267',1981,115,0,EC,'267 V8'),
   ('gm:oldsdiesel',(1982,1983),105,0,EC,'350 diesel V8'),('gm:v6229',1983,110,0,EC,'229 V6')])
tr([('Estate',1973,1976,'An option package, sold on the El Camino Custom in its later years.'),('Choo-Choo Customs SS',1983,1987,'A dealer-sold conversion with a nose like the Monte Carlo SS, side skirts and aluminum wheels, built in Chattanooga, Tennessee.')])
yn(1973,1973,'New body on the wagon chassis, the largest El Camino.')
yn(1978,1978,'New, trimmer body on a 117.1-inch wheelbase, with styling from the Malibu.')
yn(1979,1979,'A 267 V8 joins the list, between the V6 and the 305 V8.')
yn(1982,1982,'New grille with four rectangular headlights. A 105 hp diesel V8 is offered.')
yn(1983,1983,'The 267 V8 is dropped, leaving the 305 as the only gasoline V8.')
yn(1985,1985,'Production moves to Mexico, and a fuel-injected 4.3L V6 becomes the base engine.')
yn(1987,1987,'Last model year.')
# ---------------------------------------------------------------- Dodge D Series
on(DD+'D Series','Dodge_D_series')
R([('stellantis:rb413',(1961,1962),373,455,'D Series','426 V8'),('stellantis:b400',(1972,1978),185,305,'D Series','400 V8, two-barrel'),('stellantis:b400',(1972,1978),205,310,'D Series','400 V8, four-barrel, single exhaust')],'u')
# ---------------------------------------------------------------- ConceptCarz pages
on(F+'Bronco','Ford_Bronco')
CZ('s11622',[(1,'ford:windsor302','Bronco','302 V8'),(0,'ford:thrift6','Bronco','170 inline-six')])
on(F+'Ranchero','Ford_Ranchero')
CZ('s10217',[(0,'ford:thrift6','Falcon Ranchero','170 inline-six'),(1,'ford:thrift6','Falcon Ranchero','200 inline-six'),(2,'ford:windsor302','Falcon Ranchero','289 V8')])
CZ('s10953',[(0,'ford:m335','Ranchero 500 / Ranchero GT / Ranchero Squire','400 V8')])

# ---------------------------------------------------------------- Trax 2022: the direct-injection 1.4 (KBB)
on('gm|Chevrolet|Trax')
R([('gm:le2',2022,155,177,'LS / LT','1.4L turbo four, direct injection','','https://www.kbb.com/chevrolet/trax/2022/specs/','u')],'u')
on('toyota|Toyota|Corolla')
R([('toyota:2zz',2006,164,125,'XRS','1.8L 2ZZ-GE four','','https://www.kbb.com/toyota/corolla/2006/specs/','u')],'u')
on('ford|Ford|F-150')
R([('ford:windsor302',1993,185,270,'XL / XLT','5.0L V8','','https://www.kbb.com/ford/f150-super-cab/1993/specs/','u')],'u')
