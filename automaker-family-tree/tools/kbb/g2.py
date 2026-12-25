# v235: early American pickups, 1960s-70s Cadillacs, K-cars, A-bodies and the last independents
import re
from core import *
import core
from hlp import tr,tm,T,E as EP,D as DT,N as NH,P as PB,BS,CB
def on(k,wiki=None): core.cur=dict(key=k,kbb='',wiki=W+wiki if wiki else core.ABW.get(k))
def R(L,b='n'):
    for r in L: o(r[0],r[1],r[2],r[3],r[4],r[5],r[8] if len(r)>8 else b,r[6] if len(r)>6 else '',r[7] if len(r)>7 and r[7] else 'w')
G='gm|Chevrolet|';OL='gm|Oldsmobile|';PO='gm|Pontiac|';CA='gm|Cadillac|';F='ford|Ford|';M='ford|Mercury|';PL='stellantis|Plymouth|';DD='stellantis|Dodge|';ST='independents|Studebaker|';WI='stellantis|Willys|'
core.BRANDS+=[['stellantis','Willys'],['stellantis','Nash'],['stellantis','Kaiser']]
core.GROUPS.append({"id":"checker","n":"Checker","cat":"detroit","hq":"Kalamazoo, USA (closed)","s":None,"own":"Checker Motors, best known for its taxis. It stopped building cars in 1982.","br":["Checker"],"st":["Historical entry: no longer building cars","Bought its engines from Continental and later Chevrolet"],"e":[]})
core.GROUPS.append({"id":"tucker","n":"Tucker","cat":"detroit","hq":"Chicago, USA (closed)","s":None,"own":"Preston Tucker's company. It built 51 cars, the prototype included, before closing on March 3, 1949.","br":["Tucker"],"st":["Historical entry: 51 cars built"],"e":[]})
eng('gm','stove216','216 cu in Stovebolt inline-six','Thriftmaster','I6','g',"Chevrolet's overhead-valve six from before and after the war. It powered every light Advance-Design truck until 1953 and oiled its connecting rods by splash.")
eng('gm','turboair','140 / 145 / 164 cu in Turbo-Air flat-six','Corvair','H6','g',"The Corvair's air-cooled aluminum flat-six, mounted behind the rear axle. A turbocharged version arrived in 1962.")
eng('gm','cad429','429 cu in Cadillac V8','429 · 1964 to 1967','V8','g',"The last and largest version of Cadillac's 1963 redesign, used through 1967.")
eng('gm','cad425','425 cu in Cadillac V8','L33 · L35','V8','g',"A smaller-bore, lighter relative of the 472 for the downsized 1977 to 1979 Cadillacs.")
eng('gm','lt7d','4.3L Oldsmobile diesel V6 (LT7)','LT7','V6','d',"A diesel V6 sold in GM's front-drive mid-size cars from 1982 to 1985.")
eng('gm','v6229','229 cu in Chevrolet V6','3.8L · LC3','V6','g',"Chevrolet's own 3.8L V6, not to be confused with Buick's 231.")
eng('ford','six215','215 cu in Ford inline-six','215 six','I6','g',"The truck six that replaced the 226 flathead in 1952.")
eng('ford','flat6','226 / 254 cu in Ford flathead six','L-head six','I6','g',"The side-valve sixes in 1948 to 1951 Ford trucks. The 254 was kept for the F-6.")
eng('ford','flat8','239 cu in Ford flathead V8','Flathead V8','V8','g',"The last version of Ford's side-valve V8 in American trucks. The overhead-valve Y-block replaced it for 1954.")
eng('ford','flat337','337 cu in Ford flathead V8','337','V8','g',"A large side-valve V8 for the F-7 and F-8 heavy trucks.")
eng('ford','rf20','2.0L Mazda RF diesel I4','RF','I4','d',"A small Mazda-built diesel offered in the 1984 to 1987 Escort and Lynx.")
eng('stellantis','super226','226 cu in Continental six','Super Hurricane','I6','g',"A Continental-built six. Willys called the side-valve version Super Hurricane, and Checker used both side-valve and overhead-valve versions.")
eng('stellantis','bf161','161 cu in Willys F-head six','Hurricane 6 · BF-161','I6','g',"A small six with overhead intake and side exhaust valves, used by Willys and the Kaiser Darrin.")
eng('stellantis','hdflat6','282 / 306 / 331 / 377 / 413 cu in Dodge truck flathead six','L-head truck six','I6','g',"The big side-valve sixes in heavy Dodge trucks. Some carried two carburetors.")
eng('stellantis','bmcb','1.2L / 1.5L BMC B-series I4','Austin A40 · A55','I4','g',"The Austin four in the Nash Metropolitan.")
eng('independents','stude245','245 cu in Studebaker Big Six','Commander six','I6','g',"A side-valve six that dated to the early 1930s and ended in the 1960 trucks.")
eng('independents','stude224','224 cu in Studebaker V8','224','V8','g',"The smallest version of Studebaker's overhead-valve V8, new for 1955.")
eng('independents','stude304','304.5 cu in supercharged Studebaker V8 (R3)','R3','V8','g',"The rare supercharged V8 at the top of the Jet Thrust line.")
eng('independents','dd212','212 cu in Detroit Diesel two-stroke','4-53','I4','d',"A two-stroke diesel offered in Studebaker's 1962 and later trucks of one ton and up.")
eng('tucker','o335','334 cu in Tucker flat-six','Franklin O-335','H6','g',"A helicopter engine converted from air to water cooling and mounted in the rear.")

# ======== trucks ========
on(F+'F-650 / F-750','Ford_F-650')
PDF='https://xr793.com/wp-content/uploads/2018/01/2018-Ford-F650-F750.pdf';LB='F-650 / F-750'
R([('ford:ps',2018,h,q,LB,'6.7L Power Stroke diesel, '+n,'',PDF) for h,q,n in((270,675,'base rating'),(300,700,'middle rating'),(330,725,'top rating'))]+[('ford:triton68',2018,320,460,LB,'6.8L Triton V10','Peak power at 3,900 rpm and torque at 3,000 rpm.',PDF)])
yn(2018,2018,"Tractor versions are rated for combined weights up to 50,000 lb.",PDF)
yn(2018,2018,"The V10 could be ordered ready for compressed natural gas or propane.",PDF)
term(DT,'TorqShift HD','The six-speed automatic in the 2018 F-650 and F-750.',PDF)

veh(F+'F-Series (1948–52)','','Ford_F-Series_(first_generation)',"Ford's first postwar truck, and the first to be called F-Series. The number gave the size: F-1 was the half-ton pickup and F-8 the heaviest truck. Ford advertised a \"Million Dollar Cab\", after the $1 million it spent designing it. Canadian Mercury dealers sold it as the M-Series.",
 "Horsepower is gross, as Ford rated it then.",[(1948,1950,'Early trucks','A grille of horizontal bars, with the headlights set into the fenders.'),(1951,1952,'Restyled','A wide cross piece joins the headlights.')])
R([('ford:six215',1952,101,145,'F-1 / F-2 / F-3 / F-4','215 six'),('ford:flat6',(1948,1951),95,180,'F-1 / F-2 / F-3 / F-4 / F-5 / F-6','226 flathead six'),('ford:flat8',(1948,1952),100,170,'F-1 / F-2 / F-3 / F-4 / F-5 / F-6','239 flathead V8'),
   ('ford:flat6',(1948,1951),110,212,'F-6','254 flathead six'),('ford:lincolny',1952,145,246,'F-7','279 V8, Lincoln-based'),('ford:lincolny',1952,155,284,'F-8','317 V8, Lincoln-based'),('ford:flat337',(1948,1951),145,265,'F-7 / F-8','337 flathead V8')],'g')
tr([('F-1',1948,1952,'Half-ton. Gross weight rating 4,700 lb.'),('F-2',1948,1952,'Three-quarter-ton. 5,700 lb.'),('F-3',1948,1952,'Heavy three-quarter-ton. From 6,800 lb.'),('F-4',1948,1952,'One-ton. 7,500 to 10,000 lb.'),('F-5',1948,1952,'Ton-and-a-half. 9,000 to 14,000 lb.'),('F-6',1948,1952,'Two-ton. 14,000 to 16,000 lb.'),('F-7',1948,1952,'Called "Big Job" from 1951. 17,000 to 19,000 lb.'),('F-8',1948,1952,'The largest F-Series truck. 20,000 to 22,000 lb.')])
tm([(NH,'Bonus Built',"Ford's advertising name for the 1948 trucks."),(CB,'Million Dollar Cab','The new 1948 cab, named for the $1 million spent on its design and tooling.'),(EP,'Flathead','An engine with its valves beside the cylinders instead of above them. Most trucks of this generation used one.')])
yn(1948,1948,'The F-Series went on sale on January 16, 1948.');yn(1952,1952,'The 215 six replaced the 226 flathead.')

on(F+'F-100','Ford_F-Series_(second_generation)')
R([('ford:six215',1953,101,0,'F-100','215 six'),('ford:flat8',1953,100,0,'F-100','239 flathead V8'),('ford:mileage6',(1954,1955),115,0,'F-100','223 six'),('ford:yblock',(1954,1955),130,0,'F-100','239 Y-block V8'),
   ('ford:mileage6',1956,137,0,'F-100','223 six'),('ford:yblock',1955,140,0,'F-100','256 Y-block V8'),('ford:yblock',1956,172,0,'F-100','272 Y-block V8')],'g')
yn(1953,1953,"The F-1 became the F-100. A horn-button emblem marked Ford's 50th anniversary.")
yn(1954,1954,'The overhead-valve Y-block V8 replaced the flathead V8.')
yn(1956,1956,'A wraparound windshield, a deep-dish "Lifeguard" steering wheel and 12-volt electrics.')
yn(1957,1960,'The F-100 continued in these years, but no source read so far gives checked engine ratings for them.')

veh(G+'Advance-Design','','Chevrolet_Advance_Design',"Chevrolet's first new postwar vehicle, launched on June 28, 1947. It was the best-selling truck in the United States from 1947 to 1955. The same design covered pickups, panel vans, the Suburban, cab-over trucks and heavy trucks. GMC sold it as the New Design.",
 "Horsepower is gross. The heavy-truck engines are listed too, because the light and heavy trucks shared one name.",[(1947,1953,'Early trucks','Five horizontal grille bars and a divided windshield.'),(1954,1955,'Restyled','A crossbar grille and a one-piece windshield. Sold into early 1955.')])
SW=W+'Chevrolet_Stovebolt_engine';LT='3100 / 3600 / 3800';HV='4000 / 6000 heavy trucks';CO='5000 cab-over'
R([('gm:stove216',(1947,1949),90,174,LT,'216 Thriftmaster six','',SW),('gm:stove216',(1950,1953),92,176,LT,'216 Thriftmaster six','',SW),('gm:stove235',(1947,1949),93,192,'Heavy trucks','235 six','',SW),('gm:stove235',(1947,1949),90,189,'Cab-over trucks','235 six','',SW),
   ('gm:stove235',(1950,1952),105,193,HV,'235 six','',SW),('gm:stove235',(1950,1952),100,190,CO,'235 six','',SW),('gm:stove235',(1950,1952),92,182,'3700 Dubl-Duti van','235 six','',SW),('gm:stove235',1953,108,200,HV,'235 six','',SW),('gm:stove235',1953,107,192,CO+' / 3700 Dubl-Duti van','235 six','',SW),
   ('gm:stove235',1954,112,200,LT+' / '+HV,'235 six','',SW),('gm:stove235',1954,107,192,CO+' / 3700 Dubl-Duti van','235 six','',SW),('gm:stove235',(1954,1955),135,220,'Heavy trucks','261 Jobmaster six','',SW)],'g')
tr([('3100',1947,1955,'Half-ton pickup, panel and Suburban.'),('3600',1947,1955,'Three-quarter-ton.'),('3800',1947,1955,'One-ton.'),('Thriftmaster',1947,1949,'Hood emblem on the light trucks until late 1949, when numbers took over.'),('Loadmaster',1947,1949,'Hood emblem on the heavier trucks until late 1949.'),('Suburban',1947,1955,'The two-door wagon on the light-truck chassis.'),('Canopy Express',1947,1955,'A delivery body on the light-truck chassis.')])
tm([(EP,'Stovebolt','The nickname for Chevrolet\'s early overhead-valve sixes.',),(NH,'New Design',"GMC's name for the same trucks."),(CB,'Cab-over','A truck with the cab above the engine, which leaves more room for the load.')])
yn(1951,1951,'The doors gained vent windows.');yn(1952,1952,'Push-button door handles replaced the turn-down kind.');yn(1954,1954,'New grille, one-piece windshield and an optional automatic transmission.')

veh(G+'Task Force','','Chevrolet_Task_Force',"The truck that replaced the Advance-Design on March 25, 1955. It brought Chevrolet pickups their first V8, wraparound windshield, power steering and power brakes. GMC sold it as the Blue Chip. The C/K replaced it for 1960.",
 "Only the six-cylinder ratings are listed so far. Horsepower is gross.",[(1955,1957,'Single headlights',''),(1958,1959,'Four headlights','The Apache, Viking and Spartan names arrived.')])
R([('gm:stove235',1955,123,207,LT,'235 Thriftmaster six','',SW),('gm:stove235',(1956,1957),140,210,LT,'235 Thriftmaster six','',SW),('gm:stove235',1958,145,215,LT,'235 Thriftmaster six','',SW),('gm:stove235',1959,135,217,LT,'235 Thriftmaster six','',SW),
   ('gm:stove235',1959,110,210,LT,'235 six, economy option','',SW),('gm:stove235',1955,135,220,'Heavy trucks','261 Jobmaster six','',SW),('gm:stove235',(1956,1957),148,232,'Heavy trucks','261 Jobmaster six','',SW),('gm:stove235',(1958,1959),150,235,'Heavy trucks','261 Jobmaster six','',SW)],'g')
tr([('3100',1955,1957,'Half-ton.'),('Cameo Carrier',1955,1958,'A smooth-sided pickup finished like a car. It helped pave the way for the Fleetside bed of 1958.'),('Apache',1958,1959,'The name for every light-duty truck from 1958.'),('Viking',1958,1959,'Medium-duty trucks.'),('Spartan',1958,1959,'Heavy-duty trucks.')])
tm([(DT,'NAPCO Powr-Pak','A four-wheel-drive conversion that could be ordered from the factory. 1959 was the last year.'),(NH,'Blue Chip',"GMC's name for the same trucks.")])
yn(1958,1958,'Factory air conditioning became available.')

veh(DD+'B Series','','Dodge_B_series',"Dodge's first postwar truck, sold from 1948 to 1953 in sizes from half-ton pickups to heavy trucks. It is remembered for the \"pilot-house\" cab, which has optional rear quarter windows. The C Series replaced it.",
 "Horsepower is gross. Dodge trucks of this era used side-valve sixes only.")
FL=W+'Chrysler_flathead_engine'
R([('stellantis:flatsix',(1948,1949),95,0,'B-1-B','flathead six'),('stellantis:flatsix',(1948,1949),108,0,'B-1-C','flathead six'),('stellantis:hdflat6',(1948,1949),115,0,'B-1-R','282 flathead six','',FL),('stellantis:hdflat6',(1950,1953),122,0,'B-2-R / B-3-R / B-4-R','306 flathead six','',FL),
   ('stellantis:hdflat6',(1951,1953),137,0,'B-2-R / B-3-R / B-4-R','306 flathead six, two carburetors, optional','',FL),('stellantis:hdflat6',(1948,1953),128,0,'T / V models','331 flathead six','',FL),('stellantis:hdflat6',(1951,1953),145,0,'T / V models','331 flathead six, two carburetors, optional','',FL),('stellantis:hdflat6',(1950,1953),154,0,'B-2-Y / B-3-Y / B-4-Y','377 flathead six, two carburetors','',FL)],'g')
tr([('B-1-B',1948,1949,'Half-ton.'),('B-1-C',1948,1949,'Three-quarter-ton.'),('B-4',1953,1953,'The last trucks of the series, with a longer pickup bed available.')])
tm([(CB,'Pilot-house cab','Dodge\'s name for its high-visibility cab.'),(DT,'Truck-O-Matic','The automatic transmission offered on half-ton and three-quarter-ton trucks in 1953.')])

veh(DD+'C Series','','Dodge_C_Series',"Dodge's truck from 1954 to 1960, and the one that brought V8 power to the line. Factory four-wheel-drive versions, the W-100 to W-500, joined for 1957. The Sweptside of 1957 to 1959 was Dodge's rival to the Chevrolet Cameo Carrier.",
 "Ratings cover 1957 to 1960 for the light trucks and 1954 to 1956 for the largest six. Horsepower is gross.")
R([('stellantis:flatsix',(1957,1960),120,0,'D100 / D200 / D300','230 flathead six'),('stellantis:redram',(1957,1959),204,0,'D100 / D200 / D300','315 Red Ram V8'),('stellantis:firepower',1959,172,0,'C Series','331 FirePower V8'),('stellantis:polya',1959,200,0,'D100 / D200 / D300','318 A-type V8'),('stellantis:hdflat6',(1954,1956),171,0,'C-1-Y / C-3-Y','413 flathead six, two carburetors','',FL)],'g')
tr([('Sweptside',1957,1959,'A dressed-up pickup. It never sold in large numbers.'),('Sweptline',1959,1960,'The wide, flat-sided bed.'),('W-100 / W-200 / W-300 / W-500',1957,1960,'Factory four-wheel drive.')])
tm([(NH,'Power Giant',"Dodge's 1957 name for trucks with the Hemi-head V8.")])
yn(1957,1957,'Power steering, power brakes, a three-speed automatic and 12-volt electrics arrived.')


veh(DD+'Ram 50','','Dodge_Ram_50',"The compact pickup Mitsubishi built for Dodge. It was the D50 from 1979, then the Ram 50. Mitsubishi sold its own version as the Mighty Max. Plymouth's version was the Arrow Truck. The last model year was 1994.",
 "Figures come from Wikipedia's article on the shared Mitsubishi truck, plus KBB for 1993.",[(1979,1986,'First generation',''),(1987,1994,'Second generation','Optional extended Macrocab.')])
R([('mitsubishi:4d55t',1983,80,125,'Turbo-diesel','2.3L turbo-diesel four'),('mitsubishi:4d55t',(1984,1985),86,134,'Turbo-diesel','2.3L turbo-diesel four'),('mitsubishi:g63b',(1987,1989),92,0,'Base','2.0L four'),('mitsubishi:4g54m',(1987,1989),109,0,'Optional','2.6L four'),
   ('mitsubishi:4g64m',(1991,1993),116,136,'Base / SE','2.4L four','',kurl(1993,'dodge/ram-50-regular-cab')),('mitsubishi:6g72',(1991,1993),143,0,'4WD','3.0L V6')],'n')
tr([('SE',1993,1993,'The better-equipped trim.')],kurl(1993,'dodge/ram-50-regular-cab'))
tr([('One-Ton',1987,1994,'A higher payload rating, with the regular cab and long bed.')]);tm([(CB,'Macrocab',"Mitsubishi's extended cab on the second generation.")])

veh(PL+'Trail Duster','','Plymouth_Trail_Duster',"Plymouth's only sport utility vehicle, sold from 1974 to 1981. It is Plymouth's version of the Dodge Ramcharger. Early trucks came without a roof, or with a fabric top or a removable steel one.",
 "The 1978 and 1979 figures come from Wikipedia's Ramcharger article, which covers both.")
R([('stellantis:la360',1978,175,0,'Trail Duster','360 cu in (5.9L) V8'),('stellantis:la360',1979,160,0,'Trail Duster','360 cu in (5.9L) V8')])

veh('stellantis|Jeep|Forward Control','','Jeep_Forward_Control',"A Jeep truck with its cab pushed forward over the engine, which leaves room for a long bed on a short frame. Brooks Stevens designed it. Just over 30,000 were built. The FC-150 shares the CJ-5's 81-inch wheelbase, and the FC-170 is longer.",
 "Horsepower is gross.")
HW=W+'Willys_Hurricane_engine'
R([('stellantis:hurricane',(1957,1964),72,112,'FC-150','134 Hurricane four','Rated 75 hp and 114 lb-ft with the higher 7.5:1 compression ratio.',HW),('stellantis:super226',(1957,1964),105,190,'FC-170','226 Super Hurricane six','The same page also gives a 115 hp rating without saying which years.',HW)],'g')
tr([('FC-150',1957,1964,'81-inch wheelbase with a 78-inch bed.'),('FC-170',1957,1964,'103.5-inch wheelbase with a 108-inch bed.'),('FC-170 DRW',None,None,'Dual rear wheels. Rated for 8,000 or 9,000 lb gross.'),('M676 / M677 / M678 / M679',None,None,'Military versions with an 85 hp two-stroke diesel: pickup, crew-cab pickup, carryall and ambulance.')])
tm([(CB,'Forward control','A layout with the driver above or ahead of the front axle.')])

GD=W+'Willys_Go_Devil_engine'
veh(WI+'Jeep Truck','','Willys_Jeep_Truck',"The pickup Willys built from 1947 to 1965, based on the Jeep Station Wagon and CJ-2A. More than 200,000 were built. The Jeep Gladiator took over from it.",
 "Horsepower is gross. Willys was renamed Kaiser Jeep in 1963, and the truck stayed in production.")
R([('stellantis:godevil',(1947,1950),63,0,'Jeep Truck','134 Go Devil four'),('stellantis:hurricane',(1951,1965),72,112,'4-73','134 Hurricane four','',HW),('stellantis:super226',(1954,1962),105,190,'6-226','226 Super Hurricane six','The same page also gives a 115 hp rating without saying which years.',HW),('stellantis:tornado',(1962,1965),140,210,'6-230','230 Tornado six','',W+'Jeep_Tornado_engine')],'g')
yn(1950,1950,'A V-shaped grille with five horizontal bars replaced the flat one.')
veh(WI+'Jeep Station Wagon','','Willys_Jeep_Station_Wagon',"The first mass-market all-steel station wagon, introduced in July 1946 and built through 1964. The four-wheel-drive version of 1949 is often called the first production sport utility vehicle. The Wagoneer replaced it.",
 "Horsepower is gross.")
R([('stellantis:godevil',(1946,1950),63,0,'4-63','134 Go Devil four','',GD),('stellantis:hurricane',(1950,1961),72,112,'4-73','134 Hurricane four','',HW),('stellantis:bf161',1952,90,135,'6-85','161 Hurricane F-head six','',HW),('stellantis:super226',(1954,1962),105,190,'6-226','226 Super Hurricane six','The same page also gives a 115 hp rating without saying which years.',HW),('stellantis:tornado',(1962,1964),140,210,'6-230','230 Tornado six','',W+'Jeep_Tornado_engine')],'g')
tr([('Station Sedan',1948,None,'A luxury version with basket-weave trim on its sides.'),('Panel Delivery',None,None,'The windowless van version.'),('Maverick',1958,None,'A plusher two-wheel-drive wagon with two-tone paint and the four-cylinder engine.')])
yn(1949,1949,'Four-wheel drive became an option.')

veh(ST+'Champ','','Studebaker_Champ',"Studebaker's light pickup from 1960 to 1964. The cab came from the Lark sedan, set on the older E-Series truck frame. It introduced a feature now common on pickups, the sliding rear window.",
 "The 259 and 289 V8s were also offered, but the source prints no truck ratings for them.")
R([('independents:stude170',1960,90,0,'Champ','170 flathead six'),('independents:stude245',1960,110,0,'Champ','245 Big Six'),('independents:stude170',(1961,1964),112,0,'Champ','170 overhead-valve six')],'g')
tr([('Spaceside',1961,1964,'A full-width bed made with tooling bought from Dodge, so it does not line up with the narrower cab.')])
tm([(CB,'Sliding rear window','Now common on pickups. The Champ offered one from the start.')])
veh(ST+'E-Series trucks','','Studebaker_E-series_truck',"Studebaker's trucks from half-ton to two-ton, built from 1955 to 1964. The cab dated to the 1949 models. Several names were used: Transtar, Scotsman and, from 1960, Champ for the light pickup.",
 "Horsepower is gross.")
R([('independents:stude224',1955,140,0,'Half-ton to one-ton','224 V8'),('independents:stude259',1955,156,0,'1.5-ton / two-ton','259 V8'),('independents:stude259',1955,175,0,'1.5-ton / two-ton','259 V8, higher output'),('independents:stude245',1955,102,0,'Half-ton to one-ton','246 Commander six'),('independents:dd212',(1962,1964),130,0,'Diesel','212 Detroit Diesel')],'g')
tr([('Transtar',1956,1958,'The name for the whole line in these years.'),('Scotsman',1958,1959,'A stripped, low-price pickup.')])
yn(1957,1957,'Four-wheel drive by NAPCO became available, and the 289 V8 reached the heaviest trucks.')

# ======== Cadillac 1961-79 ========
CV='Cadillac_V8_engine';C1='472 cu in (7.7L) V8';C5='500 cu in (8.2L) V8';C4='425 cu in (7.0L) V8'
def caddy(key,tr_,y4,big=True,last=1979):
    on(CA+key,CV)
    R([('gm:cad429',y4,340,480,tr_,'429 cu in (7.0L) V8')],'g')
    if big:
        R([('gm:cad472500',(1968,1970),375,525,tr_,C1),('gm:cad472500',1971,345,500,tr_,C1)],'g')
        R([('gm:cad472500',(1972,1973),220,365,tr_,C1),('gm:cad472500',1974,205,380,tr_,C1),('gm:cad472500',1975,210,380,tr_,C5),('gm:cad472500',1976,190,360,tr_,C5)])
    if last>1976: R([('gm:cad425',(1977,last),180,320,tr_,C4+', four-barrel'),('gm:cad425',(1977,last),195,320,tr_,C4+', fuel injection, optional')])
veh(CA+'Calais','','Cadillac_Calais',"The least expensive Cadillac from 1965 to 1976. It replaced the Series 62 and used the same body and engine as the DeVille with less equipment. Hand-cranked windows and manual seats were standard at first.",
 "Horsepower through 1971 is gross. From 1972 it is net, so the same engine looks much weaker.",[(1965,1970,'First generation',''),(1971,1976,'Second generation','')])
caddy('Calais','Calais',(1965,1967),last=1976)
caddy('DeVille','Coupe de Ville / Sedan de Ville',(1964,1967))
on(CA+'DeVille',CV);R([('gm:cad331',(1961,1963),325,430,'Coupe de Ville / Sedan de Ville','390 V8, four-barrel')],'g')
yn(1964,1964,'The V8 grew from 390 to 429 cu in.');yn(1968,1968,'The new 472 V8 arrived.');yn(1975,1975,'The 500 V8, until now only in the Eldorado, became standard.',W+'Cadillac_Calais');yn(1977,1977,'The car was downsized and a 425 V8 replaced the 500.')
on(CA+'Series 62',CV);R([('gm:cad331',(1961,1963),325,430,'Series 62','390 V8, four-barrel'),('gm:cad429',1964,340,480,'Series 62','429 cu in (7.0L) V8')],'g')
on(CA+'Eldorado',CV);R([('gm:cad331',1963,325,430,'Eldorado Biarritz','390 V8, four-barrel'),('gm:cad429',(1964,1967),340,480,'Eldorado','429 cu in (7.0L) V8'),('gm:cad472500',1971,365,535,'Eldorado',C5)],'g')
R([('gm:cad472500',(1972,1973),235,385,'Eldorado',C5),('gm:cad472500',(1974,1975),210,380,'Eldorado',C5),('gm:cad472500',1976,190,360,'Eldorado',C5),('gm:cad472500',1976,215,0,'Eldorado',C5+', fuel injection, optional'),('gm:cad425',(1977,1978),180,320,'Eldorado',C4+', four-barrel')])
term(EP,'Bendix fuel injection','An option on the 500 V8 that raised it to 215 hp.')
veh(CA+'Cimarron','','Cadillac_Cimarron',"Cadillac's compact sedan from 1982 to 1988, closely based on the Chevrolet Cavalier. It became one of the most criticized examples of badge engineering, because it shared so much of its design with the Chevrolet.")
R([('gm:j18',1982,88,100,'Cimarron','1.8L four','',W+'General_Motors_122_engine'),('gm:cav20',(1983,1986),86,0,'Cimarron','2.0L four, fuel injection'),('gm:gm60v6',(1985,1988),130,0,'Cimarron','2.8L V6')])
yn(1985,1985,'A 2.8L V6 became optional.');yn(1988,1988,'The V6 became standard in the last model year.')

# ======== GM cars ========
veh(G+'Corvair','','Chevrolet_Corvair',"Chevrolet's rear-engined compact, built from 1960 to 1969 with an air-cooled flat-six. The line covered coupes, sedans, convertibles, a wagon, vans and pickups. Chevrolet built 1,835,170. Its early swing-axle suspension became famous through Ralph Nader's book Unsafe at Any Speed.",
 "Horsepower is gross.",[(1960,1964,'First generation','Swing-axle rear suspension.'),(1965,1969,'Second generation','A new body and fully independent rear suspension.')])
CW=W+'Chevrolet_Turbo-Air_6_engine';AL='500 / 700 / Monza'
R([('gm:turboair',1960,80,125,'500 / 700 / Monza 900','140 flat-six','',CW),('gm:turboair',1960,95,125,'Monza 900','140 flat-six, Super Turbo-Air'),('gm:turboair',1961,80,0,AL,'145 flat-six'),('gm:turboair',1961,84,0,'Monza','145 flat-six, with Powerglide'),('gm:turboair',1961,98,132,AL,'145 flat-six, Super Turbo-Air','',CW),
   ('gm:turboair',(1962,1963),80,128,AL,'145 flat-six','',CW),('gm:turboair',(1962,1963),84,130,'Monza','145 flat-six, with Powerglide','',CW),('gm:turboair',(1962,1963),102,134,AL,'145 flat-six, Super Turbo-Air','',CW),('gm:turboair',(1962,1963),150,210,'Monza Spyder','145 turbo flat-six','',CW),
   ('gm:turboair',1964,95,154,AL,'164 flat-six','',CW),('gm:turboair',1964,110,160,AL,'164 flat-six, Super Turbo-Air','',CW),('gm:turboair',1964,150,232,'Monza Spyder','164 turbo flat-six','',CW),
   ('gm:turboair',(1965,1969),95,154,'500 / Monza','164 flat-six','',CW),('gm:turboair',(1965,1969),110,160,'500 / Monza','164 flat-six, high compression','',CW),('gm:turboair',(1965,1966),140,160,'Corsa (optional on others)','164 flat-six, four carburetors','',CW),('gm:turboair',(1967,1969),140,160,'500 / Monza','164 flat-six, four carburetors, optional','Dropped early in 1967, then reinstated.',CW),('gm:turboair',(1965,1966),180,232,'Corsa','164 turbo flat-six','',CW)],'g')
tr([('500',1960,1969,'The base series.'),('700',1960,1964,'The middle series.'),('Monza',1960,1969,'Bucket seats and better trim. It began as the 900 club coupe.'),('Monza Spyder',1962,1964,'The turbocharged model. A package at first, then its own model for 1964.'),('Corsa',1965,1966,'The top sport model, with the four-carburetor or turbocharged engine.'),('Lakewood',1961,1962,'The station wagon. The name was dropped during 1962.'),('Greenbrier',1961,1965,'The windowed van.'),('Corvan',1961,1964,'The panel van.'),('Loadside',1961,1962,'A pickup.'),('Rampside',1961,1964,'A pickup with a side ramp for loading.'),('Yenko Stinger',None,None,'A modified car sold by Don Yenko.'),('Fitch Sprint',None,None,"John Fitch's tuned road version.")])
tm([(DT,'Swing axle','A simple independent rear suspension whose wheels tilt as the car moves. Used through 1964.'),(EP,'Turbo-Air',"The name of the air-cooled flat-six. The standard engines are not turbocharged.")])
yn(1960,1960,'Motor Trend named it Car of the Year.');yn(1969,1969,'The final year: 6,000 built, 521 of them Monza convertibles.')

veh(G+'Celebrity','','Chevrolet_Celebrity',"Chevrolet's front-drive mid-size car from 1982 to 1990. It shared its body with the Pontiac 6000, Oldsmobile Cutlass Ciera and Buick Century. The Lumina replaced it.")
CE='Celebrity';FF='2.5L Iron Duke four'
R([('gm:ironduke',1982,90,132,CE,FF),('gm:ironduke',(1983,1986),92,134,CE,FF),('gm:ironduke',(1987,1989),98,135,CE,FF),('gm:ironduke',1990,110,135,CE,FF),('gm:gm60v6',(1982,1986),112,145,CE,'2.8L V6 (LE2)'),('gm:gm60v6',1984,130,145,CE+' / Eurosport','2.8L High Output V6 (LH7)'),
   ('gm:gm60v6',1985,130,155,CE+' / Eurosport','2.8L V6, fuel injection (LB6)'),('gm:gm60v6',(1986,1989),125,160,CE+' / Eurosport','2.8L V6, fuel injection (LB6)'),('gm:gm60v6',1990,135,180,CE,'3.1L V6 (LH0)'),('gm:lt7d',(1983,1985),85,165,CE,'4.3L diesel V6')])
tr([('CS / CL',None,None,'Trim packages offered during the run.'),('Estate',None,None,'A wagon with imitation wood sides.'),('Eurosport',1984,1990,'A cosmetic and performance package with black window trim.'),('Eurosport VR',None,None,'A rarer, more heavily styled Eurosport.')])
yn(1984,1984,'A five-door wagon joined the range.');yn(1987,1987,'A lower hood and flush headlights.')

veh(PO+'6000','','Pontiac_6000',"Pontiac's version of GM's front-drive mid-size car, sold from 1982 to 1991. The 6000 STE was its answer to European sport sedans. A few later cars had all-wheel drive.")
P6='6000 / 6000 LE'
R([('gm:ironduke',(1982,1991),90,0,P6,FF),('gm:gm60v6',(1982,1986),112,0,P6,'2.8L V6 (LE2)'),('gm:lt7d',(1982,1985),85,0,P6,'4.3L diesel V6'),('gm:gm60v6',(1983,1984),135,0,'6000 STE','2.8L High Output V6 (LH7)'),('gm:gm60v6',(1985,1986),140,0,'6000 STE','2.8L V6, fuel injection (L44)'),('gm:gm60v6',1986,125,0,P6,'2.8L V6, fuel injection'),('gm:gm60v6',(1987,1989),130,0,'6000 / LE / S/E / STE','2.8L V6 (LB6)'),('gm:gm60v6',(1988,1989),135,0,'6000 STE AWD','3.1L V6 (LH0)'),('gm:gm60v6',(1990,1991),135,0,'6000 LE / S/E','3.1L V6 (LH0)')])
differ('gm:gm60v6',1985,140,"Wikipedia's 6000 article disagrees with itself. Its engine table lists 140 hp for the fuel-injected STE, and its text gives 135 hp.")
tr([('LE',1982,1991,'The better-equipped trim.'),('STE',1983,1989,'Special Touring Edition: the sport sedan, with a stronger V6.'),('S/E',1986,1991,'The STE\'s running gear with fewer features. Also sold as a wagon.')])
yn(1990,1990,'The STE was dropped, and the S/E took over its all-wheel-drive option.')
veh(PO+'Phoenix','','Pontiac_Phoenix',"A compact Pontiac sold from 1977 to 1984. The first was a dressed-up Ventura with rear-wheel drive. The 1980 redesign was Pontiac's first front-wheel-drive car, sharing its design with the Chevrolet Citation.",
 "The source prints power for only two of the early engines. The four and V6 in the 1980 to 1984 cars are the ones in the Citation.",[(1977,1979,'First generation','Rear-wheel drive.'),(1980,1984,'Second generation','Front-wheel drive.')])
R([('gm:buick231',(1977,1979),110,0,'Phoenix / LJ','231 V6'),('gm:sbc305c',(1977,1979),140,0,'Phoenix / LJ','305 V8 (LG3)')])
tr([('LJ',None,None,'The luxury trim.'),('SJ',None,None,'The sport trim.')])

veh(OL+'Calais','','Oldsmobile_Cutlass_Calais',"Oldsmobile's compact from 1985 to 1991, called Cutlass Calais from 1988. It shared its design with the Pontiac Grand Am and Buick Somerset. The Achieva replaced it.",
 "Where the source gives a range for several years, the lower figure is shown and the note says so.")
OC='Calais / Cutlass Calais';RG='The source prints a range of %s hp for these years without saying which year is which.'
R([('gm:ironduke',(1985,1988),92,135,OC,'2.5L Tech IV four',RG%'92 to 98'),('gm:ironduke',(1989,1991),98,135,OC,'2.5L Tech IV four',RG%'98 to 110'),('gm:quad4',(1987,1991),150,160,OC,'2.3L Quad 4',RG%'150 to 160'),('gm:quad4',(1990,1991),180,160,'Quad 442 / International Series','2.3L Quad 4 High Output'),('gm:quad4',1991,190,160,'Quad 442 W41','2.3L Quad 4 High Output (W41)'),('gm:ln7',(1985,1988),125,150,OC,'3.0L Buick V6'),('gm:b33',(1989,1991),160,185,OC,'3.3L V6')])
tr([('Quad 442',1990,1991,'The name stands for four cylinders, four valves each and two camshafts. It has the 180 hp engine and a Getrag five-speed manual.'),('W41',1991,1991,'A 190 hp version of the Quad 442.'),('International Series',None,None,'A sport trim with its own bumpers, seats and exhaust. The High Output Quad 4 was standard for 1990.')])

# ======== Chrysler cars ========
def kcar(key,b,sis,x):
    veh(key,'','Dodge_Aries',x,"Figures come from Wikipedia's shared Aries and Reliant article.")
    R([('stellantis:k22',(1981,1982),85,111,b,'2.2L K four'),('stellantis:k22',(1983,1985),94,117,b,'2.2L K four'),('stellantis:k22',(1986,1987),97,122,b,'2.2L K four, fuel injection'),('stellantis:k22',(1988,1989),93,122,b+' America','2.2L K four, fuel injection'),('stellantis:k25',(1986,1989),100,136,b,'2.5L K four'),('stellantis:mit26',(1981,1983),92,131,b,'2.6L Mitsubishi four'),('stellantis:mit26',(1984,1985),101,140,b,'2.6L Mitsubishi four')])
    tr([('Base',1981,1987,'The plain model, not offered as a wagon.'),('Custom',1981,None,'The middle trim.'),('SE',1981,None,'Special Edition, the top trim. It was later called LE.'),('LE',1985,1989,'Luxury Edition, the top trim from 1985.'),('America',1988,1989,'One simple, low-price version.')])
    yn(1981,1981,'Motor Trend named the Aries and Reliant its Car of the Year.');yn(1985,1985,'A rounder nose and new grille.');yn(1986,1986,'Fuel injection arrived, and a 2.5L four replaced the Mitsubishi 2.6L.')
    tm([(NH,'K-car',"Chrysler's front-drive platform of 1981. It sold well enough to help the company through its financial crisis.")])
kcar(DD+'Aries','Aries','Reliant',"One of the two original K-cars, sold from 1981 to 1989 with the Plymouth Reliant. It came as a coupe, sedan or wagon and could seat six. Dodge and Plymouth each sold more than 150,000 in 1981 alone.")
kcar(PL+'Reliant','Reliant','Aries',"One of the two original K-cars, sold from 1981 to 1989 with the Dodge Aries. It came as a coupe, sedan or wagon and could seat six. About 1.1 million were sold.")
veh(DD+'600','','Dodge_600',"Dodge's upmarket mid-size car from 1983 to 1988, based on the K-car. The sedan used a longer version of the platform. A coupe and convertible joined for 1984, when the Dodge 400 name was dropped. The Dynasty replaced it.")
R([('stellantis:k22',(1984,1986),142,0,'ES Turbo (optional on others)','2.2L turbo four')])
tr([('ES',1983,1984,'The sport trim.'),('SE',1985,1988,'The trim that replaced the base and ES cars for 1985.'),('ES Turbo',1984,1986,'A convertible package with a 142 hp turbo engine and firmer suspension. Dodge sold 1,786 in 1984, 5,621 in 1985 and 4,759 in 1986.')])
yn(1986,1986,'New front and rear styling with the crosshair grille.');yn(1987,1987,'The coupe and convertible were dropped.')
veh(DD+'Dynasty','','Dodge_Dynasty',"Dodge's traditional front-drive sedan from 1988 to 1993, with an upright body and near-vertical rear window. It shared much with the Chrysler New Yorker and was sold as a Chrysler in Canada. The Intrepid replaced it.")
R([('stellantis:k25',(1988,1993),100,135,'Dynasty','2.5L K four'),('stellantis:mit30v6',(1988,1993),141,171,'Dynasty / LE','3.0L Mitsubishi V6'),('stellantis:ega33',(1990,1993),147,183,'Dynasty / LE','3.3L V6')])
tr([('Base',1988,1993,'The only trim sold with the four.'),('LE',1988,1993,'The plusher trim, with a V6.')])
yn(1989,1989,'A four-speed automatic joined the V6.')
veh(PL+'Horizon','','Plymouth_Horizon',"The Plymouth twin of the Dodge Omni, sold from 1978 to 1990. They were the first American cars with front-wheel drive and a four mounted sideways. The hatchback coupe was the Horizon TC3, which later became the Turismo.",
 "Figures come from Wikipedia's shared Omni and Horizon article.")
R([('stellantis:vw17',1978,75,90,'Horizon','1.7L four','The source gives 70 or 75 hp for this year.'),('stellantis:vw17',1979,77,0,'Horizon / TC3','1.7L four'),('stellantis:vw17',1980,68,83,'Horizon / TC3','1.7L four'),('stellantis:simca16',(1983,1986),62,85,'Horizon','1.6L four'),('stellantis:k22',1981,84,111,'Horizon / TC3','2.2L K four'),('stellantis:k22',1986,93,119,'Horizon','2.2L K four'),('stellantis:k22',(1988,1990),96,122,'Horizon','2.2L K four')])
tr([('TC3',1979,1982,'The three-door hatchback coupe on a shorter wheelbase.'),])
veh(PL+'Turismo','','Plymouth_Turismo',"The Plymouth twin of the front-drive Dodge Charger, sold until 1987. It had been the Horizon TC3; sources give 1982 or 1983 as the year of the new name. Plymouth never got a turbocharged version. The Sundance replaced it.")
OW=W+'Plymouth_Horizon'
R([('stellantis:simca16',(1983,1986),62,85,'Turismo','1.6L four','',OW),('stellantis:k22',1984,110,129,'Turismo 2.2','2.2L K High Output four','',OW)])
tr([('Turismo 2.2',None,None,'The sport version with the 2.2L engine.'),('Turismo Duster',1985,None,'A version that revived an older Plymouth name.')])
veh(PL+'Sundance','','Plymouth_Sundance',"Plymouth's compact hatchback from 1987 to 1994, twin of the Dodge Shadow. It looks like a sedan, but the rear opens as a hatch. The Neon replaced it.")
R([('stellantis:k22',1987,97,122,'Sundance','2.2L K four','The source gives 97 hp early in the run and 93 hp later.'),('stellantis:k22',1992,93,122,'America / Highline / Duster','2.2L K four','',kurl(1992,'plymouth/sundance')),('stellantis:k22',1993,93,121,'Sundance / Duster','2.2L K four','',kurl(1993,'plymouth/sundance')),
   ('stellantis:k22',(1987,1988),146,170,'Turbo','2.2L Turbo I four'),('stellantis:k25',(1988,1994),100,135,'Sundance','2.5L K four'),('stellantis:k25',(1989,1991),150,190,'RS / Turbo','2.5L Turbo I four'),('stellantis:mit30v6',(1992,1994),141,171,'Duster','3.0L Mitsubishi V6')])
tr([('RS',1988,1991,'Rally Sport trim.'),('America',1991,1992,'The low-price version.'),('Highline',1991,1992,'The middle trim.'),('Duster',1992,1994,'The sporty version with an available V6.')])
veh(DD+'330','','Dodge_330',"A mid-size Dodge of 1962 to 1964. It sat above the base Dart at first, then became the entry model. Drag racers know it as the light, plain body for the Max Wedge V8.")
R([('stellantis:rb413',(1963,1964),415,0,'330 Max Wedge','426 V8, two four-barrels')],'g')
tr([('330 Max Wedge',1963,1964,'A two-door sedan with the 426 racing V8.')])
tm([(EP,'Max Wedge','A big-block V8 with wedge-shaped combustion chambers and two four-barrel carburetors, sold for racing.')])
veh('stellantis|Chrysler|Conquest','','Chrysler_Conquest',"The Mitsubishi Starion as sold by Chrysler: a rear-drive turbocharged coupe. It wore Dodge and Plymouth badges from 1984 to 1986 and the Chrysler name from 1987 to 1989.",
 "The source gives a separate figure only for the early cars without an intercooler.")
R([('stellantis:mit26',(1984,1985),145,0,'Conquest','2.6L turbo four')])
tr([('TSi',1986,1989,'The widebody version with an intercooled engine.')])

# ======== Ford and Mercury ========
CVH=W+'Ford_CVH_engine'
def esc(key,b,gt,last):
    H=b+' (optional) / '+gt
    R([('ford:cvh16',1981,65,85,b,'1.6L four','',CVH),('ford:cvh16',1982,69,0,b,'1.6L four'),('ford:cvh16',(1982,1985),80,0,H,'1.6L H.O. four'),('ford:cvh16',(1983,1985),88,0,gt,'1.6L four, fuel injection'),('ford:rf20',(1984,1987),52,0,b,'2.0L diesel four'),('ford:cvh19',1986,86,100,b,'1.9L four','It arrived midway through the 1985 model year.',CVH),('ford:cvh19',(1987,last),90,0,b,'1.9L four, fuel injection')])
on(F+'Escort','Ford_Escort_(North_America)');esc(F+'Escort','Escort','GT',1990)
R([('ford:cvh16',(1984,1985),120,0,'Turbo GT','1.6L turbo four'),('ford:cvh19',(1986,1988),108,114,'GT','1.9L H.O. four','',CVH),('ford:cvh19',(1989,1990),110,0,'GT','1.9L H.O. four','It arrived midway through the 1988 model year.')])
tr([('Turbo GT',1984,1985,'A turbocharged GT built in small numbers. About 1,000 were made for 1984.'),('Pony',1987,1990,'The low-price three-door.')])
yn(1981,1981,'The first North American Escort, launched on October 3, 1980. It replaced the Pinto.');yn(1987,1987,'The range was cut to Pony, GL and GT. The diesel ended this year.');yn(1984,1984,'Two new engines: a Mazda diesel and a 120 hp turbo.')
GR='https://www.conceptcarz.com/z19003/ford-granada.aspx'
veh(F+'Granada','','Ford_Granada_(North_America)',"Ford's compact with luxury-car looks, sold from 1975 to 1982. It was planned as a replacement for the Maverick and used the Maverick's basic structure. Mercury sold it as the Monarch. The 1981 redesign moved it to the Fox platform of the Fairmont.",
 "Ratings are listed for 1976 and 1977 only, and the source prints no torque.",[(1975,1980,'First generation','Based on the Maverick.'),(1981,1982,'Second generation','On the Fox platform.')])
R([(e,y,h,0,'Granada',l,'',GR) for y,L in((1976,((81,'ford:thrift6','200 six'),(87,'ford:thrift6','250 six'),(138,'ford:windsor302','302 V8'),(152,'ford:windsor58','351 Windsor V8'))),(1977,((96,'ford:thrift6','200 six'),(98,'ford:thrift6','250 six'),(122,'ford:windsor302','302 V8'),(130,'ford:windsor302','302 V8, higher rating'),(135,'ford:windsor58','351 Windsor V8'),(161,'ford:windsor58','351 Windsor V8, higher rating')))) for h,e,l in L],'u')
tr([('Ghia',1975,1980,'The top trim, with a vinyl roof and a plusher interior.'),('Sports Coupe',1976,1977,'Bucket seats, exterior stripes and styled steel wheels.'),('ESS',1978,1980,'European Sport Sedan, with blacked-out trim. It replaced the Sports Coupe.')])
yn(1982,1982,'A station wagon joined the range.')
veh(M+'Lynx','','Mercury_Lynx',"Mercury's version of the first American Ford Escort, sold from 1981 to 1987. It replaced the Bobcat. The Tracer took its place.")
esc(M+'Lynx','Lynx','LTS / XR3',1987)
tr([('LTS',1983,None,'Luxury Touring Sedan, with the high-output engine and black trim.'),('RS',None,None,'The sport model until 1986.'),('XR3',1986,None,'The new name for the RS.')])
veh(M+'LN7','','Mercury_LN7',"A two-seat coupe sold for 1982 and 1983 only, twin of the Ford EXP. A curved \"bubbleback\" rear window sets it apart. About 40,000 were sold, far fewer than planned.")
R([('ford:cvh16',1982,70,0,'LN7','1.6L four'),('ford:cvh16',(1982,1983),80,0,'LN7','1.6L H.O. four'),('ford:cvh16',1983,88,94,'LN7','1.6L four, fuel injection')])

# ======== the independents ========
veh('stellantis|AMC|Rambler Classic','','Rambler_Classic',"AMC's mid-size car from 1961 to 1966, and a high-volume seller for the company. It came as a sedan, wagon and, later, a hardtop and convertible. It took the place of the Rambler Six and was renamed Rebel for 1967.",
 "The six-cylinder ratings for 1961 to early 1964 are left out, because no page read so far prints them clearly. Horsepower is gross.",[(1961,1962,'First generation',''),(1963,1964,'Second generation',''),(1965,1966,'Third generation','')])
R([('stellantis:amc327',(1963,1965),198,0,'Classic','287 V8','It arrived in mid-1963.'),('stellantis:amcsix',1964,145,0,'Typhoon','232 six'),('stellantis:amcsix',1965,128,0,'Classic 550','199 six'),('stellantis:amcsix',1965,145,0,'Classic 660 / 770','232 six'),('stellantis:amcsix',1965,155,0,'Classic 660 / 770','232 six, optional'),('stellantis:amc327',(1965,1966),270,0,'Classic','327 V8, four-barrel')],'g')
tr([('Deluxe',1961,1962,'The base trim.'),('Super',1961,1961,'The middle trim.'),('Custom',1961,1962,'The top trim of 1961.'),('400',1962,1962,'It replaced the Super.'),('550',1963,1966,'The base trim.'),('660',1963,1965,'The middle trim.'),('770',1963,1966,'The top trim.'),('Typhoon',1964,1964,'A sporty two-door hardtop that introduced the 232 six.'),('Cross Country',1961,1966,'The station wagon.')])
veh('stellantis|Nash|Metropolitan','','Nash_Metropolitan',"A very small car designed by Nash and built in England by Austin. It wore Nash and Hudson badges at first, and became its own brand in 1957. It was the first postwar American car marketed specifically to women.",
 "Only the later 1.5L engine has a rating printed in the source.")
R([('stellantis:bmcb',(1958,1962),55,0,'1500','1.5L four','The change came in October 1957.')],'u')
tr([('1200',None,None,'The early cars with a 1.2L engine.'),('1500',None,1962,'Later cars with a 1.5L engine and two-tone paint.')])
veh('stellantis|Kaiser|Darrin','','Kaiser_Darrin',"A 1954 sports car with doors that slide into the front fenders. It was the second American car with a fiberglass body, after the Corvette. Kaiser built 435 cars and six prototypes.",
 "Kaiser owned Willys, so the engine is a Willys six. Kaiser's Jeep business passed to AMC and later Chrysler, which is why it is filed here.")
R([('stellantis:bf161',1954,90,135,'Darrin','161 Willys F-head six','',HW)],'g')
tr([('Darrin Special',None,None,'Six cars fitted with 305 hp Cadillac Eldorado V8s by designer Howard Darrin.')])
veh(ST+'Gran Turismo Hawk','','Studebaker_Gran_Turismo_Hawk',"Studebaker's grand touring coupe from 1962 to 1964, and the last of the Hawks. Brooks Stevens restyled the older Hawk body on a small budget, removing the tailfins and adding a formal roof.",
 "Horsepower is gross.")
R([('independents:stude289',1962,210,0,'GT Hawk','289 V8, two-barrel'),('independents:stude289',1962,225,0,'GT Hawk','289 V8, four-barrel'),('independents:stude289',(1963,1964),240,0,'GT Hawk R1','289 V8, four-barrel'),('independents:stude289',(1963,1964),289,0,'GT Hawk R2','289 V8, supercharged'),('independents:stude304',(1963,1964),335,0,'GT Hawk R3','304.5 V8, supercharged')],'g')
tm([(EP,'Jet Thrust',"The Avanti's R-series V8s. From 1963 they could be ordered across the Studebaker line.")])

veh('checker|Checker|Marathon','','Checker_Marathon',"The car behind the classic American taxi, built from 1961 to 1982 with almost no change to its shape. Private buyers could order one too. Checker used Continental engines at first, then Chevrolet sixes and V8s.",
 "Horsepower through 1970 is gross. Net figures are shown from 1972.")
CK='Marathon';
R([('stellantis:super226',(1961,1964),80,0,CK,'226 side-valve six'),('stellantis:super226',(1961,1962),122,0,'Marathon wagon','226 overhead-valve six'),('stellantis:super226',(1963,1964),141,0,CK,'226 overhead-valve six, two-barrel, optional'),('gm:atlas14',(1965,1968),140,0,CK,'230 six'),('gm:atlas14',(1969,1970),155,0,CK,'250 six'),
   ('gm:sbc283',(1965,1967),195,0,CK,'283 V8, two-barrel'),('gm:sbc327',(1966,1968),250,0,CK,'327 V8, four-barrel'),('gm:sbc327',1969,235,0,CK,'327 V8, four-barrel'),('gm:sbc307',1968,200,0,CK,'307 V8, two-barrel'),('gm:atlas15',1969,300,0,CK,'350 V8, four-barrel'),('gm:atlas15',1970,250,0,CK,'350 V8, four-barrel')],'g')
R([('gm:atlas14',(1971,1972),110,0,CK,'250 six','Rated 145 hp gross.'),('gm:atlas14',(1973,1975),100,0,CK,'250 six'),('gm:atlas14',1976,105,0,CK,'250 six'),('gm:atlas14',(1977,1979),110,0,CK,'250 six'),('gm:v6229',1980,115,0,CK,'229 V6'),('gm:v6229',(1981,1982),110,0,CK,'229 V6'),('gm:atlas15',(1971,1972),165,0,CK,'350 V8','Rated 245 hp gross.'),('gm:atlas15',(1973,1976),145,0,CK,'350 V8, two-barrel'),
   ('gm:atlas15',1977,170,0,CK,'350 V8, four-barrel'),('gm:atlas15',(1978,1979),160,0,CK,'350 V8, four-barrel'),('gm:sbc305c',(1977,1979),145,0,CK,'305 V8, two-barrel'),('gm:sbc305c',1980,155,0,CK,'305 V8'),('gm:sbc305c',1981,150,0,CK,'305 V8')])
tr([('Marathon',1961,1982,'The version for private buyers.'),('Superba',None,None,'The plainer sister model it later replaced.'),('Town Custom',1963,None,'An eight-seat limousine on a 129-inch wheelbase.'),('Aerobus',None,None,'A stretched sedan or wagon with six or eight doors and up to 12 seats.'),('Taxi',1961,1982,'The fleet version.')])
yn(1969,1969,'A Perkins diesel was offered for one year.');yn(1974,1974,'Larger, heavier silver-painted bumpers.');yn(1980,1980,'An Oldsmobile diesel V8 joined, and a V6 replaced the inline six.')
veh('tucker|Tucker|48','','Tucker_48',"Preston Tucker's advanced sedan of 1948. It had a rear-mounted flat-six, a third headlight that turned with the steering and a padded dashboard. The company closed in 1949 after 51 cars, amid a fraud case that ended in acquittal.",
 "Often called the Tucker Torpedo, which was the name of the prototype.")
R([('tucker:o335',1948,166,372,'Tucker 48','334 flat-six')],'g')
tm([(BS,'Center headlight','A third headlight that turned with the steering to light corners. Some states did not allow it, so Tucker made a cover.')])
# ---- one or more explained terms for every new vehicle
for k,w,L in ((PL+'Trail Duster',None,[(CB,'Removable roof','The 1974 to 1980 trucks came without a roof. A fabric top and a removable steel roof were optional.')]),
 (PL+'Horizon',None,[(DT,'Twist-beam rear axle','A simple, compact rear suspension in which one beam links both wheels and twists as they move.'),(NH,'L platform',"Chrysler's small front-drive design. It also became the TC3, Turismo, Charger and the Rampage and Scamp pickups.")]),
 (PL+'Turismo',None,[(NH,'TC3','The name of this coupe before it became the Turismo.')]),
 (PL+'Sundance',None,[(NH,'P-body',"The Sundance and Shadow's version of the K-car platform."),(EP,'Turbo I',"Chrysler's basic turbocharged four, without an intercooler.")]),
 (PO+'6000',None,[(NH,'A-body',"GM's front-drive mid-size platform, shared with the Celebrity, Century and Cutlass Ciera."),(PB,'STE','Special Touring Edition.'),(EP,'Tech IV',"Pontiac's name for the 2.5L four with throttle-body fuel injection.")]),
 (OL+'Calais',None,[(EP,'Quad 4','A 2.3L four with two overhead camshafts and four valves per cylinder.'),(NH,'N platform',"GM's compact platform, shared with the Pontiac Grand Am and Buick Skylark and Somerset.")]),
 (WI+'Jeep Truck',None,[(EP,'F-head','An engine with its intake valves above the cylinder and its exhaust valves beside it. Willys called its version Hurricane.'),(EP,'Go Devil','The side-valve four from the wartime Jeep.')]),
 (WI+'Jeep Station Wagon',None,[(DT,'Planadyne','An independent front suspension with one crosswise leaf spring, used on two-wheel-drive wagons.'),(EP,'F-head','An engine with its intake valves above the cylinder and its exhaust valves beside it. Willys called its version Hurricane.')]),
 ('stellantis|AMC|Rambler Classic',None,[(DT,'E-Stick','A three-speed manual with an automatic clutch, offered in 1963 and 1964.'),(DT,'Twin-Grip',"AMC's limited-slip rear differential."),(DT,'Double-Safety brakes','A dual master cylinder, so a leak in one brake circuit left the other working.')]),
 (ST+'E-Series trucks',None,[(DT,'NAPCO','Northwestern Auto Parts Company, which supplied the four-wheel-drive hardware.'),(EP,'Two-stroke diesel','A diesel that fires on every turn of the crankshaft instead of every second turn.')]),
 ('stellantis|Kaiser|Darrin',None,[(BS,'Sliding doors','The doors roll forward on tracks into the front fenders.'),(BS,'Landau top','A soft top with three positions, one of them partly open.')]),
 ('stellantis|Nash|Metropolitan',None,[(BS,'Trunk lid','Early cars had no outside trunk opening. Luggage went in behind the rear seatback until a 1959 redesign added a lid.')]),
 ('checker|Checker|Marathon',None,[(BS,'Aerobus','The stretched Checker, with six or eight doors and seats for up to 12.')]),
 (CA+'Cimarron',None,[(NH,'J-car',"GM's compact front-drive platform, shared with the Chevrolet Cavalier and its Buick, Oldsmobile and Pontiac sisters.")]),
 (DD+'Dynasty',None,[(DT,'Ultradrive',"Chrysler's four-speed automatic.")]),
 (DD+'600',None,[(PB,'ES','Short for Euro Sport.')]),
 (F+'Granada',None,[(PB,'ESS','European Sport Sedan.')]),
 (M+'LN7',None,[(BS,'Bubbleback',"The LN7's curved glass rear hatch.")])): on(k,w);tm(L)
on(PO+'Phoenix');tm([(NH,'X platform','The front-drive compact design used from 1980, shared with the Chevrolet Citation.')])
