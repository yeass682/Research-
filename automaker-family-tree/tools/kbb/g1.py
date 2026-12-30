# v241: Jobs 7, 8 and 10 (truck torque, new full-size Jimmy, disagreements), with every figure re-read on its page
import json
from core import *
import core
from hlp import tr,tm,T,E as EP,D as DT,N as NH,P as PB,BS,CB,C
SV='/tmp/claude-0/s/476234644542/scratchpad/v241/'
def on(k,wiki=None): core.cur=dict(key=k,kbb='',wiki=W+wiki if wiki else core.ABW.get(k))
BASE=json.load(open(SV+'base_pw.json'));FIX=[]
def have(k,e,a,b,hp,tq=0): return [r for r in BASE if r[0]==k and r[1]==e and r[4]==hp and r[2]<=b and r[3]>=a and not(r[5] and tq and r[5]!=tq)]
def R(L,b='n',site=None):
    for r in L:
        a,z=(r[1],r[1]) if isinstance(r[1],int) else r[1]
        if not(len(r)>9 and r[9]): assert not have(core.cur['key'],r[0],a,z,r[2],r[3]),(core.cur['key'],r[:4])
        o(r[0],r[1],r[2],r[3],r[4],r[5],r[8] if len(r)>8 and r[8] else b,r[6] if len(r)>6 else '',r[7] if len(r)>7 and r[7] else 'w')
        if site:
            n=core.ROWS[r[0]][-1][7];n['note']=__import__('re').sub(r"Wikipedia's [^:]*? article:",site+':',n['note'])
def fill(e,y1,hp,tq,url,site): FIX.append([e,core.cur['key'],y1,hp,tq,'u'+url,site])
X='https://xr793.com/wp-content/uploads/';FD='https://www.fordification.com/'
B53,B54,B57,B62,B66,B70=X+'2022/08/1953-Ford-F-100-Trucks.pdf',X+'2016/11/1954-Ford-F100.pdf',X+'2020/08/1957-Ford-Light-Duty-Trucks.pdf',X+'2020/08/1962-Ford-F-100-Trucks-Rev.pdf',X+'2020/11/1966-Ford-F-100-F-250-4WD-Trucks-Rev.pdf',X+'2020/11/1970-Ford-Light-Truck-Sales-Features.pdf'
ST68=FD+'downloads/PDFs/Ford%20Shop%20Tips%20-%201968%20Vol6%20No1.pdf'
B90,B93,BR94,BR95=X+'2016/10/1990-Ford-F-Series.pdf',X+'2022/11/1993-Ford-Commercial-Trucks-Pickups-Chassis.pdf',X+'2022/12/1994-Ford-Bronco-Fold-Out.pdf',X+'2016/10/1995-Ford-Bronco.pdf'
C11,C12,G13=X+'2016/10/2011-Ford-Comercial-Truck.pdf',X+'2016/10/2012-Ford-Super-Duty-Chassis-Cab.pdf',X+'2022/05/2013-Ford-RV-Trailer-Towing-Guide.pdf'
G17='https://pictures.dealer.com/chastangfordfd/512847420a0e0acc50b3c5429ed35849.pdf'
VIN=lambda y:FD+'tech/VIN%s.htm'%y
RS22='https://www.therangerstation.com/tech/1983-1987-ford-ranger-2-2-2-3-diesels/'
STU='https://studebakerdriversclub.com/wp-content/uploads/2020/03/A-Brief-History-of-Studebaker-Trucks.pdf'
FB="Ford's brochure"
TQDEL=[]
# ================================================================ FORD F-SERIES
YB,M6,F8='ford:yblock','ford:mileage6','ford:flat8'
on('ford|Ford|F-100','Ford_F-Series_(second_generation)')
fill('ford:six215',1953,101,185,B53,"Ford's 1953 brochure");fill(M6,1954,115,193,B54,"Ford's 1954 brochure");fill(YB,1954,130,214,B54,"Ford's 1954 brochure")
R([(M6,1955,115,0,'F-100','223 six','',None,'g',True),(YB,1955,130,0,'F-100','239 Y-block V8','',None,'g',True)])
for m in('F-100','F-250','F-350'):
    on('ford|Ford|'+m,'Ford_F-Series_(fifth_generation)')
    TQDEL+=['%s|ford|Ford|%s|1967|%d'%(e,m,h) for e,h in(('ford:thrift6',105),)]
    two=' Ford fitted the 390 only to two-wheel-drive trucks.'
    R([('ford:i6300',1967,170,0,m,'300 inline-six','','%s'%VIN(67),'u',True),
       ('ford:i6300',(1968,1971),165,294,m,'300 inline-six',"Ford's 1970 sales book. Ford's 1968 Shop Tips magazine still prints 170 hp / 283 lb-ft.",B70,'u'),
       ('ford:i6300',1972,165,0,m,'300 inline-six','',VIN(72),'u',True),('ford:six240',1972,121,0,m,'240 inline-six','The 1972 rating is lower than the 150 hp of 1967 to 1971.',VIN(72),'u'),
       ('ford:fetruck',1972,196,0,m,'360 V8','The 1972 rating is lower than the 215 hp of 1968 to 1971.',VIN(72),'u'),('ford:fetruck',1972,201,0,m,'390 V8','The 1972 rating is lower than the 255 hp of 1968 to 1971.'+two,VIN(72),'u')],site="FORDification's VIN table")
    core.ROWS['ford:i6300'][-2][7]['note']=core.ROWS['ford:i6300'][-2][7]['note'].replace("FORDification's VIN table:","Ford's 1970 truck sales book:")
    fill('ford:i6300',1967,170,283,ST68,"Ford's Shop Tips magazine")
    if m!='F-100':
        fill('ford:fetruck',1968,215,327,B70,"Ford's 1970 sales book");fill('ford:fetruck',1968,255,376,B70,"Ford's 1970 sales book")
    yn(1967,1967,"New body and frame design. Ford's VIN codes for 1967 to 1972 list the 240 and 300 sixes and V8s only. Wikipedia also lists a 170 six for these years, which those codes and Ford's 1970 sales book leave out.",VIN(67))
    yn(1972,1972,'Most engines carry lower ratings than in 1971: 121 hp for the 240, 196 for the 360 and 201 for the 390. The 390 comes only with two-wheel drive.',VIN(72))
on('ford|Ford|F-100','Ford_F-Series_(fifth_generation)')
R([('ford:windsor302',1972,154,0,'F-100','302 V8','The 1972 rating is lower than the 205 hp of 1969 to 1971.',VIN(72),'u')],site="FORDification's VIN table")
yn(1969,1969,'The 302 V8 arrives partway through the model year, and only in the F-100.',B70)
for m in('F-250','F-350'):
    on('ford|Ford|'+m,'Ford_F-Series_(fifth_generation)');yn(1969,1969,"Ford's 1970 sales book offers the new 302 V8 only in the F-100, not in this truck.",B70)
for m in('F-100','F-250'):
    on('ford|Ford|'+m,'Ford_F-Series_(fourth_generation)')
    fill('ford:i6300',1965,170,283,B66,"Ford's 1966 four-wheel-drive brochure");fill('ford:fetruck',1964,208,315,B66,"Ford's 1966 four-wheel-drive brochure")
    yn(1966,1966,"Ford's four-wheel-drive brochure prints both ratings. Gross: 150, 170 and 208 hp. Net, as fitted in the truck: 129 hp / 218 lb-ft for the 240, 150 / 272 for the 300 and 172 / 295 for the 352.",B66)
for m in('F-250','F-350'):
    on('ford|Ford|'+m,'Ford_F-Series_(third_generation)')
    r=[(M6,1957,139,207,m,'223 six','',B57,'g'),(YB,1957,171,260,m,'272 Y-block V8','',B57,'g')]
    if m=='F-350': r.append((YB,1957,181,262,m,'272 Y-block V8 · dual rear wheels only','',B57,'g'))
    R(r,site="Ford's 1957 light-duty truck brochure")
    yn(1957,1957,'New third generation, with the smooth-sided Styleside bed.')
for m,g in(('F-250',0),('F-350',0)):
    on('ford|Ford|'+m)
    differ('ford:i6300',1987,150,"Wikipedia, used here, prints 150 hp / 265 lb-ft. Ford's 1990 brochure prints 150 hp / 260 lb-ft, and keeps 145 hp / 265 lb-ft for F-150s with the 3.08 axle.")
    differ('ford:idi',1983,170,"Wikipedia, used here, prints 315 lb-ft for every year of the 6.9L diesel. Blue Oval Trucks gives 315 lb-ft for 1983 and 338 lb-ft for 1984 to 1987.")
on('ford|Ford|F-150');differ('ford:i6300',1990,145,"Ford's 1990 brochure prints 145 hp / 265 lb-ft with the 3.08 axle and 150 hp / 260 lb-ft with the others.")
# ================================================================ FORD CHASSIS CABS, BRONCO, RANGER
cab="Ford's 2011 commercial truck guide"
for m in('F-350','F-450','F-550'):
    on('ford|Ford|%s Chassis Cab'%m,'Ford_Super_Duty')
    L=[('ford:ps',(2011,2013),300,660,m,'6.7L Power Stroke diesel',"The chassis cab's own tune, lower than the pickup's. Ford's 2012 chassis cab guide prints the same.",C11)]
    if m=='F-350': L.append(('ford:boss62',(2011,2013),316,397,m,'6.2L V8 · over 10,000 lb GVWR',"The 385 hp version is for trucks of 10,000 lb GVWR or less. Ford's 2012 chassis cab guide prints the same.",C11))
    R(L,site=cab)
    if m!='F-350':
        differ('ford:triton68',2005,288,"Wikipedia's Modular engine article, used here, gives 288 hp / 424 lb-ft for 2005 to 2019. Ford's own guides print 362 hp / 457 lb-ft for 2011 to 2016 and say the lower figure comes from new test rules for 2017, so these trucks were probably sold with the higher one.")
        yn(2017,2017,"The V10's figures drop from 362 hp / 457 lb-ft to 288 / 424 without a change to the engine. Ford's guide says it was re-rated to the latest SAE test and emission standards.",G17)
on('ford|Ford|Bronco','Ford_Bronco')
w5='ford:windsor302'
fill(w5,1994,205,275,BR94,"Ford's 1994 Bronco brochure")
R([(w5,1995,205,275,'XL / XLT / Eddie Bauer','5.0L V8, manual transmission','',BR95,'n',True),(w5,1995,195,275,'XL / XLT / Eddie Bauer','5.0L V8, automatic transmission','',BR95)],site="Ford's 1995 Bronco brochure")
yn(1975,1975,'The Sport and Ranger take the two-spoke steering wheel of the F-Series.')
yn(1995,1995,'The 5.0L V8 is rated at 205 hp with the manual and 195 hp with the automatic. Both make 275 lb-ft.',BR95)
tm([(PB,'Preferred Equipment Package','The order code that set the trim in the 1990s Bronco: 680A for the XL, 684A for the XLT and 686A for the Eddie Bauer.')],BR95)
on('ford|Ford|Ranger','Ford_Ranger_(Americas)')
fill('ford:rangerdiesel',1983,59,90,RS22,'The Ranger Station');fill('ford:rangerdiesel',1985,86,134,RS22,'The Ranger Station')
# ================================================================ GM
on('gm|Chevrolet|El Camino','Chevrolet_El_Camino')
E0,E1,E2=X+'2017/07/1980-Chevrolet-El-Camino.pdf',X+'2017/07/1981-Chevrolet-El-Camino.pdf',X+'2021/08/1982-Chevrolet-El-Camino.pdf'
s,c,b="gm:sbc305c","gm:buick231","El Camino / Super Sport"
fill('gm:v6229',1980,115,175,E0,"Chevrolet's 1980 brochure");fill(s,1980,155,240,E0,"Chevrolet's 1980 brochure");fill(c,1981,110,190,E1,"Chevrolet's 1981 brochure")
R([(c,1980,110,190,b,'231 V6 · California only','',E0),(s,1980,155,230,'El Camino','305 V8 · California only','',E0,None,True)],site="Chevrolet's 1980 El Camino brochure")
R([('gm:v6229',1982,110,170,b,'229 V6 · not sold in California','',E2),('gm:sbc267',1982,115,200,b,'267 V8 · not sold in California','',E2),(s,1982,150,240,'El Camino','305 V8','',E2),(c,1982,110,190,b,'231 V6 · California only','',E2)],site="Chevrolet's 1982 El Camino brochure")
yn(1980,1980,'California buyers get a Buick-built 231 V6 in place of the 229, and their own version of the 305 V8.',E0)
CAB=X+'2023/10/1987-GMC-Caballero.pdf'
tr([('GMC Caballero',1978,1987,'The same vehicle sold by GMC, which had called it the Sprint before 1978.'),('GMC Caballero Amarillo',1987,1987,'Bright moldings and a two-tone paint treatment.',CAB),('GMC Caballero Diablo',1987,1987,"The sporty one of GMC's three versions.",CAB)])
yn(1987,1987,"GMC's Caballero comes as the standard model, the Amarillo and the Diablo. A fuel-injected 4.3L V6 is standard and a four-barrel 5.0L V8 is optional.",CAB)
on('gm|Chevrolet|S-10 Blazer','Chevrolet_S-10_Blazer')
SB=X+'2022/05/1984-Chevrolet-S-10-Blazer.pdf'
fill('gm:cav20',1983,83,108,SB,"Chevrolet's 1984 brochure");fill('gm:gm60v6',1983,110,145,SB,"Chevrolet's 1984 brochure")
R([('gm:isug200',1984,82,101,'S-10 Blazer','1.9L four · California only','Buyers in the other states got the 83 hp 2.0L instead.',SB)],site="Chevrolet's 1984 S-10 Blazer brochure")
on('gm|GMC|Jimmy','Chevrolet_S-10_Blazer')
SJ=X+'2017/07/1985-GMC-S-15-Jimmy.pdf'
R([('gm:ironduke',1985,92,134,'S-15 Jimmy','2.5L four, fuel-injected','',SJ),('gm:gm60v6',1985,115,150,'S-15 Jimmy','2.8L V6','',SJ)],site="GMC's 1985 S-15 Jimmy brochure")
yn(1985,1985,'A fuel-injected 2.5L four becomes the standard engine, with the 2.8L V6 optional.',SJ)
eng('gm','lb1','4.3L LB1 V6 (four-barrel)','LB1','V6','g',"The first version of Chevrolet's 4.3L V6 (262 cu in), with a four-barrel carburetor. The fuel-injected LB4 followed.")
on('gm|GMC|Safari','Chevrolet_Astro')
SF=X+'2017/07/1985-GMC-Safari.pdf'
R([('gm:ironduke',1985,92,134,'SL / SLX / SLE','2.5L four, fuel-injected','The standard engine.',SF),('gm:lb1',1985,145,225,'SL / SLX / SLE','4.3L V6, four-barrel (LB1)','Required for the eight-person seating.',SF)],site="GMC's 1985 Safari brochure")
tr([('SLE',1985,1985,'Top level of the first People Mover: bright trim, two-tone paint choices, full carpet and custom cloth or vinyl seats.'),('SLX',1985,1985,'The middle level, a step up from the SL.')],SF)
yn(1985,1985,'First year, as a passenger People Mover or a Cargo Mover. The passenger van comes as the SL, SLX or SLE.',SF)
yn(1985,1985,'Towing: 5,000 lb with the 4.3L V6, 3.73 axle and Heavy-duty Trailering equipment (Z82), 4,000 lb with the 3.42 axle, and 2,000 lb with the 2.5L four. The weights include passengers and cargo.',SF)
on('gm|Chevrolet|Astro','Chevrolet_Astro');yn(1985,1985,"First year. General Motors' first minivan, sold by GMC as the Safari.")
# full-size Jimmy
J5,J6=X+'2017/07/1985-GMC-Jimmy.pdf',X+'2017/08/1986-GMC-Jimmy.pdf'
veh('gm|GMC|Jimmy (full-size)','','Chevrolet_K5_Blazer',"GMC's version of the full-size Chevrolet Blazer, sold from 1970 to 1991: a short, two-door 4x4 cut down from the half-ton pickup, with a removable roof.",
    "GMC called it the K-Jimmy from 1983, when the smaller S-15 Jimmy arrived, and the V-Jimmy from 1987. The Yukon replaced it for 1992. The S-15 Jimmy has its own page.",
    None)
core.ABOUT['gm|GMC|Jimmy (full-size)']['g']=[['1970–72','First generation','On the shortened pickup chassis. The whole roof came off.'],['1973–91','Second generation','The square body. From 1976 only the rear part of the roof came off.']]
JW="The article's engine table covers the Blazer and the Jimmy together."
J='Jimmy'
R([('gm:atlas14',(1973,1978),105,185,J,'250 inline-six',JW),('gm:sbc307',1973,115,205,J,'307 V8',JW),('gm:atlas15',(1973,1984),160,275,J,'350 V8',JW),('gm:sbc400',(1975,1979),185,300,J,'400 V8',JW),
   ('gm:sbc305c',(1977,1982),130,240,J,'305 V8, two-barrel',JW),('gm:atlas14',(1979,1982),130,210,J,'250 inline-six',JW),('gm:sbc305c',(1981,1984),155,240,J,'305 V8, California emissions',JW),('gm:sbc305c',(1981,1984),160,235,J,'305 V8, federal emissions',JW),
   ('gm:lh6',(1982,1984),135,240,J,'6.2L diesel V8',JW),('gm:lh6',(1987,1991),135,240,'V-Jimmy','6.2L diesel V8',JW),('gm:l03',1987,170,260,'V-Jimmy','305 V8, throttle-body injection',JW),('gm:l05',(1987,1991),210,300,'V-Jimmy','350 V8, throttle-body injection',JW)],'u')
X8='The 1986 brochure prints the same.'
R([('gm:sbc305c',(1985,1986),160,235,'Sierra / Sierra Classic','305 V8 (LE9) · not sold in California',X8+' Wikipedia gives the same figure.',J5),('gm:atlas15',(1985,1986),165,275,'Sierra / Sierra Classic','350 V8 (LS9) · California only',X8,J5),('gm:lh6',(1985,1986),130,240,'Sierra / Sierra Classic','6.2L diesel V8 (LH6)','Sold in every state for 1985, and outside California for 1986. '+X8,J5)],site="GMC's 1985 Jimmy brochure")
differ('gm:lh6',1985,130,"GMC's 1985 and 1986 brochures, used here, print 130 hp / 240 lb-ft. Wikipedia gives 135 hp / 240 lb-ft for 1982 to 1991.")
differ('gm:atlas15',1985,165,"GMC's 1985 and 1986 brochures, used here, print 165 hp / 275 lb-ft. Wikipedia gives 160 hp / 275 lb-ft for 1973 to 1986.")
tr([('Sierra',1985,1986,'The standard trim: single rectangular headlamps, chromed bumpers, bright mirrors and hubcaps, and vinyl seats.',J5),('Sierra Classic',1985,1986,'The upper trim: dual headlamps, bright moldings, a deluxe instrument panel, a center console, color-keyed carpet and vinyl or velour bucket seats.',J5),
    ('Casa Grande',1976,1977,'A factory-offered camper by Chinook, with a pop-up roof that raises headroom from 59 to 79.5 inches. About 1,800 were built with its Chevrolet twin, the Blazer Chalet.')])
tm([(NH,'K-Jimmy and V-Jimmy',"GMC's names for the full-size truck once the S-15 Jimmy arrived for 1983. K became V for 1987."),(NH,'S-15 Jimmy','The smaller, separate truck sold from 1983. It took over the plain Jimmy name for 1992.'),(BS,'Removable roof','The whole roof came off until 1975. From 1976 the front of the cab was fixed and only the rear section came off.'),
    (EP,'LE9, LS9 and LH6',"GMC's order codes for the 5.0L V8, the 5.7L V8 and the 6.2L diesel in 1985 and 1986. California buyers got the 5.7L instead of the 5.0L.",J5),(BS,'Casa Grande','A Jimmy with a pop-up camper body, built with Chinook in 1976 and 1977.')])
yn(1970,1970,"First year. The engine choices matched the pickups: 250 and 292 sixes, 307 and 350 V8s. No source was found for their output in the Jimmy.")
yn(1973,1973,'New square-body truck, larger than before.')
yn(1976,1976,'The front of the cab becomes fixed, so only the rear roof section comes off. The Casa Grande camper arrives.')
yn(1985,1985,'The 5.0L V8 is not sold in California, where the 5.7L V8 replaces it. The 6.2L diesel is sold everywhere.',J5)
yn(1986,1986,'The 6.2L diesel is no longer sold in California.',J6)
yn(1987,1987,'Renamed the V-Jimmy. Both gasoline V8s get throttle-body fuel injection.')
yn(1991,1991,'Last full-size Jimmy. The Yukon takes over for 1992.')
on('gm|Chevrolet|K5 Blazer','Chevrolet_K5_Blazer')
yn(1969,1969,'First year, with part-time four-wheel drive only. The hardtop, the soft top and even the passenger seat were options.')
yn(1970,1970,'A rear-wheel-drive version joins, and GMC starts selling its own copy as the Jimmy.')
differ('gm:lh6',1982,135,"Wikipedia, used here, gives the diesel 135 hp / 240 lb-ft. GMC's 1985 and 1986 brochures for the matching Jimmy print 130 hp / 240 lb-ft.")
for k in('gm|Chevrolet|Kodiak','gm|GMC|TopKick'):
    on(k,'Chevrolet_Kodiak');yn(1981,1981,'First year, as the biggest of the C70 (Chevrolet) and C7000 (GMC) medium-duty trucks.')
# ================================================================ DODGE, PLYMOUTH, JEEP, INTERNATIONAL
on('stellantis|Dodge|B Series','Dodge_B_series')
R([('stellantis:flatsix',1949,102,187,'B-1-D (one-ton)','230 flathead six','',X+'2017/01/1949-Dodge-1-Ton-.pdf','u')],site="Dodge's 1949 one-ton truck brochure")
on('stellantis|Dodge|Dakota');fill('stellantis:amc25',1996,120,145,'https://www.kbb.com/dodge/dakota-regular-cab/1996/specs/','KBB')
on('stellantis|Dodge|Ramcharger','Dodge_Ramcharger');yn(1981,1981,'Restyled along with the new Dodge Ram pickup, with an egg-crate grille and a fixed steel roof.')
on('stellantis|Plymouth|Trail Duster','Dodge_Ramcharger');yn(1981,1981,'Restyled along with the Dodge Ram pickup, and dropped after this one year.')
on('stellantis|Dodge|Ram Van','Dodge_Ram_van');yn(1971,1971,'First year of the full-size B-series van, sold as the Tradesman and Sportsman.')
on('stellantis|Jeep|Cherokee (SJ)','Jeep_Cherokee_(SJ)');yn(1976,1976,'The Cherokee Chief arrives, with larger fenders and wider axles to fit bigger tires.')
on('stellantis|Jeep|Wagoneer (SJ)','Jeep_Wagoneer_(SJ)');yn(1974,1974,'Front disc brakes become standard.');yn(1978,1978,'The Limited arrives midway through the year, with Quadra-Trac, air conditioning, power seats and leather.')
on('vw|International|Travelall','International_Harvester_Travelall');yn(1959,1959,'The A series is revised and becomes the B series.')
on('ford|Ford|Ranchero','Ford_Ranchero');yn(1966,1966,'Falcon front sheet metal and trim on a modified station wagon platform. Late 1966 trucks have the Fairlane front end.')
# ================================================================ STUDEBAKER TRUCKS
SDC="The Studebaker Drivers Club's truck history"
eng('independents','stude226','217 / 226 cu in Studebaker Commander six','226','I6','g','The side-valve Commander six in its 217 and 226 cu in sizes, used in Studebaker trucks from 1937 to 1949. It grew to 245 cu in at the end of 1948.')
eng('independents','stude233','233 cu in Studebaker V8','233','V8','g',"Studebaker's first overhead-valve V8. In trucks it went to export models from 1951 and to American buyers in 1954.")
eng('independents','hercjxd','320 cu in Hercules JXD six','JXD','I6','g',"A side-valve six built by Hercules. It powered Studebaker's 2½-ton US6 military trucks.")
eng('independents','dd159','159 cu in Detroit Diesel two-stroke','3-53','I3','d',"The three-cylinder version of GM's 53-series two-stroke diesel, offered in Studebaker's 1963 and 1964 one-ton and 1½-ton trucks.")
s170,s185,s226,s245,s224,s259,s289='independents:stude170','independents:stude185','independents:stude226','independents:stude245','independents:stude224','independents:stude259','independents:stude289'
def SR(L): R([(e,y,h,0,t,x,n,STU,'u',True) for e,y,h,t,x,n in L],site=SDC)
on('independents|Studebaker|E-Series trucks','Studebaker_E-series_truck')
SR([(s185,(1956,1958),92,'Half-ton and ¾-ton','185 Champion six',''),(s245,1956,102,'Half-ton to one-ton','246 Commander six',''),(s224,1956,140,'Half-ton and ¾-ton','224 V8',''),(s224,1956,160,'Half-ton and ¾-ton','224 V8, four-barrel, optional',''),
    (s259,1956,156,'One-ton to two-ton','259 V8',''),(s259,1956,175,'One-ton to two-ton','259 V8, four-barrel, optional',''),(s245,(1957,1958),106,'Half-ton to two-ton','246 Commander six',''),
    (s259,(1957,1958),170,'Half-ton to two-ton','259 V8',''),(s259,(1957,1958),178,'Half-ton to two-ton','259 V8, four-barrel, optional',''),(s289,(1957,1958),182,'3E40 heavy-duty two-ton','289 heavy-duty V8',''),(s289,(1957,1958),192,'3E40 heavy-duty two-ton','289 heavy-duty V8, four-barrel, optional',''),
    (s170,1959,90,'Half-ton (Scotsman and 4E5)','170 Champion six',''),(s245,1959,118,'Half-ton to 1½-ton','246 Commander six',''),(s259,1959,180,'Scotsman 4E2','259 V8',''),(s289,1959,210,'Half-ton to two-ton','289 V8',''),(s289,1959,225,'Half-ton to two-ton','289 V8, four-barrel, optional',''),
    (s245,1960,118,'Transtar one-ton and 1½-ton','246 Commander six',''),(s259,(1960,1964),180,'Transtar one-ton and 1½-ton','259 V8',''),(s289,(1960,1964),210,'Transtar two-ton · optional from one-ton','289 heavy-duty V8',''),('independents:dd159',(1963,1964),97,'8E15 one-ton / 8E25 1½-ton','159 Detroit Diesel 3-53','')])
yn(1957,1957,'The 3E40, a new heavy-duty two-ton, brings the 289 V8 to the truck line.',STU)
yn(1958,1958,'Half-ton to one-ton four-wheel-drive trucks join the catalog, along with the bare-bones Scotsman.',STU)
yn(1960,1960,'The half-ton and ¾-ton trucks become the Champ, which has its own page. The Transtar name stays on the one-ton and bigger trucks.',STU)
yn(1961,1961,'The old Commander six is dropped, so the bigger Transtars come only with V8s.',STU)
on('independents|Studebaker|Champ','Studebaker_Champ')
SR([(s259,(1960,1964),180,'Champ','259 V8',''),(s289,(1960,1964),210,'Champ','289 V8, optional','')])
differ(s245,1960,110,"Wikipedia, used here, gives the 245 six 110 hp. The Studebaker Drivers Club's truck history lists it at 118 hp for 1959 and 1960.")
differ(s170,1961,112,"Wikipedia, used here, gives the overhead-valve 170 six 112 hp. The Studebaker Drivers Club's truck history lists it at 110 hp for 1961 to 1964.")
yn(1961,1961,'The 170 six gets overhead valves. A wide Spaceside bed is offered, made with tooling bought from Dodge.',STU)
tr([('Zip Van (8E5FC)',1964,1964,'A forward-control delivery van on an 85-inch wheelbase, with the 110 hp six.')],STU)
M='independents|Studebaker|M Series trucks'
veh(M,'',None,"Studebaker's trucks from 1941 to 1948, with a cab that shared panels and a dashboard with the 1941 Champion car. The M5 half-ton was the farm pickup of the line.",
    "Studebaker's adverts called the half-ton pickup the Coupe-Express, although it shares nothing with the 1937 to 1939 car-based one.")
SR([(s170,(1941,1942),80,'M5 half-ton / M15 one-ton','170 Champion six',''),(s170,(1945,1948),80,'M5 half-ton (from 1946) / M15 one-ton','170 Champion six',''),(s226,(1941,1942),94,'M16 1½-ton','226 Commander six',''),(s226,(1946,1948),94,'M16 1½-ton / M17 two-ton','226 Commander six',''),('independents:hercjxd',(1941,1945),86,'US6 2½-ton military truck','320 Hercules JXD six','')])
tr([('M5',1941,1948,'Half-ton on a 113-inch wheelbase, most often with a 6½-foot pickup box.'),('M15',1941,1948,'One-ton, on wheelbases of 120 inches and up. The shortest came with an 8-foot pickup box.'),('M16',1941,1948,'1½-ton with the bigger Commander six.'),('M17',1946,1948,'Two-ton, added after the war.'),
    ('DeLuxe',1941,1948,'Stainless grille bars, bright side moldings and body-colored fenders. Standard trucks had a painted grille and black fenders.'),('US6',1941,1945,"A 2½-ton 6x6 or 6x4 built for the Army with a modified M-series cab. More than 100,000 went to the Soviet Union under Lend-Lease."),('US6 open cab',1942,1943,'A version without a roof, built at the Army\'s request. 10,006 were made.')],STU)
tm([(NH,'M Series',"Studebaker's 1941 to 1948 truck line. The number after the M gives the size: M5 half-ton, M15 one-ton, M16 1½-ton and M17 two-ton."),(BS,'Interchangeable fenders','The front fender on one side also fits the rear of the same side, which saved tooling.'),(NH,'Coupe-Express',"The name Studebaker's adverts used for the half-ton pickup. It began with the car-based pickup of 1937 to 1939."),(NH,'Lend-Lease','The wartime program that supplied the Allies. It took most of the US6 trucks to the Soviet Union.')],STU)
yn(1941,1941,'New line of light and medium trucks. Production began in November 1940.',STU);yn(1942,1942,'The last trucks before the wartime stop had their bright trim painted black.',STU);yn(1948,1948,'Last year. 19,316 were built in the first three months, before the 2R trucks took over.',STU)
notsold([],'') if 0 else None
R2='independents|Studebaker|2R and 3R trucks'
veh(R2,'',None,"Studebaker's trucks from 1949 to 1954, styled by Robert Bourke of Raymond Loewy's studio. They were the first American trucks without exposed running boards, and the pickup bed was smooth inside and out.",
    "The model number gives the size and engine: 2R5 is a half-ton with the Champion six, and 2R6 is the same truck with the bigger Commander six. The 1954 trucks became the 3R.")
SR([(s170,(1949,1953),85,'2R5 / 2R10 / 2R15','170 Champion six',''),(s226,1949,94,'2R16 1½-ton / 2R17 two-ton','226 Commander six',''),(s245,(1950,1953),102,'2R6 / 2R11 / 2R14 / 2R16A / 2R17A','246 Commander six',''),('independents:stude233',(1951,1953),120,'2R28 1½-ton · four-wheel drive, export only','233 V8',''),
    (s170,1954,85,'3R5 / 3R10 / 3R15','170 Champion six',''),(s245,1954,102,'3R6 / 3R11 / 3R14 / 3R16 / 3R17','246 Commander six',''),('independents:stude233',1954,127,'3R28 1½-ton / 3R38 two-ton','233 V8','')])
tr([('2R5',1949,1953,'Half-ton on a 112-inch wheelbase, most with a 6½-foot box. The October 1949 list price was $1,262.'),('2R6',1950,1953,'The half-ton with the 102 hp Commander six.'),('2R10',1949,1953,'¾-ton on a 122-inch wheelbase, with an 8-foot pickup or stake body.'),('2R11',1950,1953,'The ¾-ton with the Commander six.'),('2R15',1949,1953,'One-ton with the Champion six.'),('2R16 / 2R17',1949,1953,'The 1½-ton and two-ton trucks. An A was added to the name when the bigger 102 hp six arrived.'),
    ('2R28',1951,1953,'An export truck with right-hand drive, four-wheel drive and the V8, believed to have been built for the Indian Army.'),('3R5 / 3R6',1954,1954,'The 1954 half-tons. The 3R5 pickup listed at $1,372.'),('3R28 / 3R38',1954,1954,"The first V8 trucks Studebaker sold at home, at 1½ and two tons.")],STU)
tm([(NH,'2R and 3R',"Studebaker's second post-war truck design. An earlier design was dropped, which is why the line starts at 2."),(EP,'Econ-o-miser','The truck name for the 170 cu in Champion six.'),(EP,'Power-Plus','The truck name for the Commander six, and later for the 259 V8.'),(BS,'Double-walled bed','The 2R pickup box has smooth panels inside and out, so a shifting load does not dent the outside.')],STU)
yn(1949,1949,'New truck, on sale from early 1948 as a 1949 model. Studebaker built 67,981 trucks in 1948, its record.',STU);yn(1950,1950,'The 102 hp Commander six is offered in the half-ton to one-ton trucks as the 2R6, 2R11 and 2R14.',STU)
yn(1954,1954,"Facelift, and the first V8s in Studebaker's domestic truck line. Built for only eight months.",STU)
CE='independents|Studebaker|Coupe-Express'
veh(CE,'',None,"A car-based pickup from 1937 to 1939, built from Studebaker's passenger car with a separate double-walled bed.",
    "Studebaker listed it as a car, not a truck. A few 1937 station wagons with wooden bodies were built on it too.")
SR([(s226,1937,85,'J5','217 Studebaker six',''),(s226,(1938,1939),90,'K5 (1938) / L5 (1939)','226 Commander six','')])
tr([('J5',1937,1937,'The first year. 3,500 were built: 3,125 in South Bend and 375 in California.'),('K5',1938,1938,'Restyled with the 1938 cars. 1,000 were built.'),('L5',1939,1939,'Restyled with the 1939 cars. 1,200 were built, and then it was dropped.')],STU)
tm([(NH,'J5, K5 and L5','The model codes for 1937, 1938 and 1939.'),(BS,'Double-walled bed','The bed has separate inner and outer panels, well ahead of most pickups.'),(BS,'Wind wings','Small swiveling front windows. No other American truck had them until after the Second World War.')],STU)
yn(1937,1937,'First year, built from January to July.',STU);yn(1939,1939,'Last year. Production ended in August 1939.',STU)
