# v234: medium-duty trucks and the late-1960s to 1980s cars that were still missing
import re
from core import *
import core
from hlp import tr,tm,T,E as EP,D as DT,N as NH,P as PB,BS,CB
def on(k,wiki=None): core.cur=dict(key=k,kbb='',wiki=W+wiki if wiki else core.ABW.get(k))
def R(L,b='n'):
    for r in L: o(r[0],r[1],r[2],r[3],r[4],r[5],r[8] if len(r)>8 else b,r[6] if len(r)>6 else '',r[7] if len(r)>7 and r[7] else 'w')
G='gm|Chevrolet|';OL='gm|Oldsmobile|';BU='gm|Buick|';PO='gm|Pontiac|';F='ford|Ford|';M='ford|Mercury|';LI='ford|Lincoln|';PL='stellantis|Plymouth|';DD='stellantis|Dodge|';N_='nissan|Nissan|'
eng('gm','j18','1.8L (112 cu in) OHV I4 (J-cars)','L46 · 122 family','I4','g',"The carbureted pushrod four that launched the 1982 J-cars. A 2.0L version soon replaced it.")
eng('gm','bra18','1.8L / 2.0L SOHC I4 (GM do Brasil)','LH8 · LT2 · Family II','I4','g',"An overhead-cam four with an aluminum head, imported from GM of Brazil for the Sunbird, Skyhawk and their sisters.")
eng('gm','bra18t','1.8L SOHC turbo I4 (LA5)','LA5','I4','g',"The turbocharged Brazilian four in the 1984 to 1986 Sunbird and Skyhawk T-Type. It grew to 2.0L for 1987.")

# ---- trucks
on(F+'F-650 / F-750','Ford_F-650')
FC='https://www.ford.ca/commercial-trucks/f650-f750/%d/features/power/';MW='https://www.mwsmag.com/the-2024-ford-f-650-and-f-750/';DO='https://dorschford.worktrucksolutions.com/p/f-650-f-750'
LB='F-650 / F-750'
R([('ford:godz',(2020,2026),335,468,LB,'7.3L Godzilla V8','Detuned from the Super Duty version for medium-duty work.',W+'Ford_Godzilla_engine'),
   ('ford:ps',2024,330,750,LB,'6.7L Power Stroke diesel','',MW),('ford:ps',2025,330,750,LB,'6.7L Power Stroke diesel, top rating','',FC%2025),
   ('ford:ps',2026,330,850,LB,'6.7L Power Stroke diesel, top rating','The page address says 2024, but the page itself is headed 2026.',FC%2024)],'u')
yn(2020,2020,'The 7.3L Godzilla V8 joined the F-650 and F-750.',W+'Ford_Godzilla_engine')
yn(2024,2024,'Gross weight ratings run from 26,000 to 37,000 lb.',MW)
trim('Diesel power ratings',2024,2026,'One 6.7L diesel, sold at several settings. A Ford dealer lists 270 hp with 700 lb-ft, 300 hp with 725 lb-ft and 330 hp with 750 lb-ft, without giving a model year.',DO)
term(DT,'GCWR','Gross combined weight rating: the most a truck and its trailer may weigh together. It reaches 50,000 lb on a properly equipped diesel F-650 or F-750.',DO)
term(EP,'Inverse-flow diesel','The 6.7L Power Stroke has its exhaust manifolds and turbocharger in the valley between the cylinder banks.',MW)
on(G+'Kodiak','Chevrolet_Kodiak')
IR='https://itstillruns.com/1999-chevy-c6500-specifications-7543986.html'
R([('cat:cat3126',1999,210,0,'C6500','7.2L Caterpillar 3126','',IR)],'u')
on(N_+'Frontier','Nissan_Navara')
for a,b,h,q,t in((2005,2006,154,173,'XE King Cab'),(2007,2007,152,171,'XE King Cab'),(2012,2012,152,171,'S / SV King Cab')):
    o('nissan:qr25altima',(a,b),h,q,t,'2.5L QR25DE four','u','',kurl(a,'nissan/frontier-king-cab'))

# ---- Mercury
veh(M+'Marquis','','Mercury_Marquis',"Mercury's top full-size car from 1967, and the base for the later Grand Marquis. It began as a two-door hardtop and grew into a full range for 1969. For 1983 the name moved to a mid-size sedan and wagon on the Fox platform, and the big car became the Grand Marquis. It ended with the 1986 models.",
 "Horsepower through 1971 is gross. From 1972 it is net, which makes the same engines look much weaker.",[(1967,1968,'First generation','A two-door hardtop.'),(1969,1978,'Second generation','A full range of body styles, including the Colony Park wagon.'),(1979,1982,'Third generation','Downsized.'),(1983,1986,'Fourth generation','Mid-size, on the Fox platform.')])
MQ='Marquis';MB='Marquis / Marquis Brougham'
R([('ford:fe',1967,330,444,MQ,'410 Marauder V8, four-barrel'),('ford:fe',1968,315,427,MQ,'390 Marauder Super V8'),('ford:fe',1967,345,462,MQ,'428 Super Marauder V8'),('ford:fe',1968,340,462,MQ,'428 Super Marauder V8'),
   ('ford:v460',(1969,1971),320,460,MB,'429 V8, two-barrel'),('ford:v460',(1969,1971),360,480,MB,'429 V8, four-barrel')],'g')
R([('ford:v460',1972,208,322,MB,'429 V8, four-barrel'),('ford:v460',1973,198,320,MB,'429 V8, four-barrel')])
for y,h,q in((1972,224,342),(1973,202,330),(1974,198,335),(1975,218,369),(1976,202,352),(1977,197,353),(1978,202,348)): R([('ford:v460',y,h,q,MB+(' / Grand Marquis' if y>1974 else ''),'460 V8, four-barrel')])
for y,h,q in((1975,144,255),(1976,180,338),(1977,168,324),(1978,160,319)): R([('ford:m335',y,h,q,MB+' / Grand Marquis','400 V8, two-barrel')])
R([('ford:m335',1978,145,273,MB+' / Grand Marquis','351M V8, two-barrel')])
B3=MB+' / Grand Marquis'
R([('ford:windsor302',1979,129,223,B3,'302 V8, two-barrel'),('ford:windsor302',1980,130,230,B3,'302 V8, two-barrel'),('ford:windsor302',1981,130,235,B3,'302 V8, two-barrel'),('ford:windsor302',1982,132,236,B3,'302 V8, two-barrel'),
   ('ford:windsor58',1979,138,260,B3,'351 Windsor V8'),('ford:windsor58',1980,140,265,B3,'351 Windsor V8'),('ford:windsor58',1981,145,270,B3,'351 Windsor V8'),('ford:v255',1981,120,205,B3,'255 V8'),('ford:v255',1982,122,209,B3,'255 V8'),
   ('ford:lima',1983,90,122,MB,'2.3L four'),('ford:lima',(1984,1985),88,122,MB,'2.3L four'),('ford:thrift6',1983,92,156,MB,'3.3L six'),
   ('ford:essex38',(1983,1986),112,175,MB,'3.8L V6, two-barrel','The article lists both V6 versions for 1983 to 1986 without splitting the years.'),('ford:essex38',(1983,1986),120,205,MB,'3.8L V6, throttle-body injection','The article lists both V6 versions for 1983 to 1986 without splitting the years.')])
tr([('Marquis Brougham',1969,1986,'The better-trimmed line.'),('Grand Marquis',1975,1982,'The top trim, which became a separate car for 1983.'),('Colony Park',1969,1982,'The wagon with wood-grain sides, part of the Marquis line from 1969.'),('Marquis LTS',1985,1985,'A Canada-only sedan with the 165 hp Mustang V8 and police-type suspension and brakes. It matched the Ford LTD LX.')])
tm([(EP,'Marauder','Mercury\'s name for its big V8s in the 1960s, dropped for the second generation.'),(EP,'385 series','Ford\'s family of 429 and 460 cubic-inch V8s.'),(DT,'Fox platform','The light rear-drive platform under the 1983 to 1986 Marquis, shared with the Fairmont and Mustang.'),(NH,'Ride-Engineered','Mercury\'s advertising line of the mid-1970s, which compared the ride with costlier European sedans.')])
yn(1975,1975,'The Monterey was gone, so every full-size Mercury was a Marquis. The 400 V8 arrived.')
yn(1983,1983,'The name moved to a mid-size car. The full-size sedan became the Grand Marquis.')

veh(M+'Zephyr','','Ford_Fairmont',"Mercury's version of the Ford Fairmont, sold from 1978 to 1983 in place of the Comet. It was one of the first cars on Ford's Fox platform. It came as a two-door or four-door sedan, a wagon and the Z-7 coupe, and four headlights set it apart from the Ford.",
 "Figures come from the shared Fairmont and Zephyr engine table.",[(1978,1983,'Only generation','Replaced by the Topaz for 1984.')])
ZT='Zephyr / ES / Ghia / Z-7'
R([('ford:lima',(1978,1980),88,118,ZT,'2.3L four'),('ford:thrift6',(1978,1979),85,154,ZT,'200 six'),('ford:thrift6',1980,91,160,ZT,'200 six'),('ford:thrift6',(1981,1983),91,160,'Zephyr / GS / Z-7','200 six'),
   ('ford:windsor302',(1978,1979),139,250,ZT,'302 V8'),('ford:v255',1980,119,194,ZT,'4.2L V8'),('ford:v255',1981,115,195,'Zephyr / GS / Z-7','4.2L V8'),('ford:lima',1981,88,118,'Zephyr / GS / Z-7','2.3L four'),('ford:lima',1983,90,122,'Zephyr / GS / Z-7','2.3L four')])
tr([('Z-7',1978,1983,'The two-door coupe with a wrapover roof pillar, the counterpart of the Fairmont Futura coupe.'),('ES',1978,1980,'The sporty trim, following the Monarch ESS.'),('Ghia',1978,1980,'The luxury trim.'),('GS',1981,1983,'Replaced both the ES and the Ghia.'),('Villager',1978,1981,'The wagon option package.')])
tm([(NH,'Zephyr','A name with a long history at Ford: the 1936 to 1940 Lincoln-Zephyr and the British Ford Zephyr of 1950 to 1972 used it first.'),(DT,'Fox platform','Ford\'s light rear-drive platform, first used by the Fairmont and Zephyr.')])
yn(1982,1982,'The 4.2L V8 and the wagon moved to the Cougar line.')

# ---- Lincoln
veh(LI+'Continental Mark IV','','Lincoln_Continental_Mark_IV',"The Lincoln division's personal luxury coupe for 1972 to 1976, sold simply as the Continental Mark IV. It was larger than the Mark III and shared its chassis with the Ford Thunderbird. Every car had the 460 V8 and a three-speed automatic.",
 "Wikipedia gives horsepower for 1972 and 1976 only.",[(1972,1976,'Only generation','Hidden headlights and a spare-tire hump in the trunk lid.')])
R([('ford:v460',1972,212,0,'Continental Mark IV','460 V8, four-barrel'),('ford:v460',1976,202,356,'Continental Mark IV / Designer Series','460 V8, four-barrel')])
tr([('Designer Series',1976,1976,'Matched exterior and interior color packages. Each had the designer\'s signature in the opera window and a gold-plated dashboard plaque for the owner\'s name.')])
tm([(DT,'Sure-Track','Lincoln\'s anti-lock system for the rear brakes.'),(BS,'Opera window','The small oval window in the rear roof pillar.')])
yn(1972,1972,'The 460 V8 was rated at 212 hp net, after 365 hp gross in the Mark III.')
veh(LI+'Continental Mark V','','Lincoln_Continental_Mark_V',"The follow-up to the Mark IV, sold from 1977 to 1979. A 400 V8 became standard to save fuel, and the 460 V8 was optional outside California. It was offered in several designer and anniversary editions.",
 "Wikipedia's engine table has no year column. Its figures are shown for 1977, the year of the source it cites.",[(1977,1979,'Only generation')])
R([('ford:m335',1977,179,329,'Continental Mark V / Designer Series','400 V8, two-barrel'),('ford:v460',1977,208,356,'Continental Mark V / Designer Series','460 V8, four-barrel (not sold in California)')])
tr([('Designer Series',1977,1979,'Color and trim packages named for fashion designers, including Bill Blass and Givenchy.'),('Luxury Group',1977,1979,'Matched color and trim packages without a designer name.'),('Diamond Jubilee Edition',1978,1978,'Made for Ford Motor Company\'s 75th anniversary.'),("Collector's Series",1979,1979,'The special edition for the last year.')])
tm([(BS,'Landau roof','A vinyl covering over the rear part of the roof only.')])
veh(LI+'Versailles','','Lincoln_Versailles',"Lincoln's answer to the Cadillac Seville, sold from 1977 to 1980. It was a mid-size luxury sedan built on the Ford Granada and Mercury Monarch, and the smallest Lincoln up to then. The Seville outsold it by three to one in its first year.",
 "Wikipedia gives the two engines without a year for each. The 351 came first and the 302 took over.",[(1977,1980,'Only generation','A more upright roofline from 1979.')])
R([('ford:windsor58',1977,135,275,'Versailles','351 Windsor V8'),('ford:windsor302',(1978,1980),133,243,'Versailles','302 V8','The article does not say exactly when the 302 replaced the 351.')])
tm([(PB,'Clearcoat paint','A clear layer over the color. The Versailles was the first North American car sold with it, and also the first with halogen headlights.'),(BS,'Coach roof','The 1979 padded roof: a fiberglass cap over the original steel, covered in vinyl.')])
yn(1979,1979,'New roofline with a more upright rear window. Sales more than doubled.')

# ---- Plymouth and Dodge
veh(PL+'Gran Fury','','Plymouth_Gran_Fury',"Plymouth's full-size car from 1975, when the plain Fury name moved to the mid-size line. It came back twice in smaller form: on the R-body for 1980 and 1981, and on the Dodge Diplomat's M-body from 1982 to 1989. The later cars were far more popular with police departments and other fleets than with private buyers.",
 None,[(1975,1977,'First generation','Full-size C-body.'),(1980,1981,'Second generation','R-body, shared with the Dodge St. Regis.'),(1982,1989,'Third generation','Mid-size M-body, shared with the Diplomat.')])
C1='Gran Fury / Custom / Brougham'
for e,l,L in(('atlas18','318 V8',[((1975,1976),150),(1977,145)]),('la360','360 V8',[(1975,180),(1975,190),((1976,1977),170),(1976,175),(1977,155)]),('b400','400 V8',[((1975,1976),175),(1975,195),(1977,190)]),('rb440','440 V8',[(1975,210),(1975,215),(1976,200),(1976,205),(1977,185),(1977,195)])):
    for y,h in L: R([('stellantis:'+e,y,h,0,C1 if h in(150,145) else 'Gran Fury / Brougham',l)])
C2='Gran Fury / Salon'
R([('stellantis:atlas16',1980,90,160,C2,'225 Slant Six'),('stellantis:atlas16',1981,85,165,C2,'225 Slant Six'),('stellantis:atlas18',1980,120,245,C2,'318 V8, two-barrel'),('stellantis:atlas18',1981,130,230,C2,'318 V8, two-barrel'),
   ('stellantis:atlas18',1980,155,240,C2,'318 V8, high-output version'),('stellantis:atlas18',1981,165,240,C2,'318 V8, high-output version'),('stellantis:la360',1980,130,255,C2,'360 V8'),
   ('stellantis:atlas16',(1982,1983),90,165,C2,'225 Slant Six'),('stellantis:atlas18',(1982,1984),130,230,C2,'318 V8'),('stellantis:atlas18',(1985,1989),140,265,C2,'318 V8'),
   ('stellantis:atlas18',(1982,1984),165,240,'Police Package','318 V8, police version'),('stellantis:atlas18',(1985,1989),175,250,'Police Package','318 V8, police version')])
tr([('Custom',1975,1977,'The middle trim, and in 1975 the only one offered in every body style.'),('Brougham',1975,1977,'The top trim, with its own grille and single headlights in 1975.'),('Salon',1980,1989,'The better-equipped version, with a vinyl roof and nicer cloth. The base car was aimed at fleets.'),('Police Package (A38)',1980,1989,'The order code for police cars, which made up a large part of sales.')])
tm([(DT,'R-body','Chrysler\'s 1979 to 1981 full-size platform, adapted from the older mid-size B-body.'),(DT,'M-body','The mid-size platform shared with the Dodge Diplomat and Chrysler Fifth Avenue. These were Chrysler\'s last rear-drive cars of the era.')])
yn(1975,1975,'The full-size Fury became the Gran Fury.');yn(1982,1982,'Moved to the mid-size M-body.')
veh(DD+'St. Regis','','Dodge_St._Regis',"Dodge's full-size sedan for 1979 to 1981, and the replacement for the Monaco. It used Chrysler's R-body with the Plymouth Gran Fury and Chrysler Newport. The 1979 fuel crisis hit within months of its launch, and it was used heavily as a police car. 64,502 were built.",
 "Horsepower comes from Wikipedia's table of police-car test results.",[(1979,1981,'Only generation','R-body, 118.5-inch wheelbase.')])
R([('stellantis:la360',1979,195,0,'St. Regis police car','360 V8, four-barrel'),('stellantis:la360',1980,185,0,'St. Regis police car','360 V8','As listed in the table of tested police cars.'),('stellantis:atlas18',1981,165,0,'St. Regis police car','318 V8, four-barrel'),('stellantis:atlas16',1981,85,0,'St. Regis','225 Slant Six')])
tr([('Police Package (A38)',1979,1981,'The police version. Outside California it could have the 195 hp 360 V8.')])
tm([(NH,'St. Regis','A name first used for a Chrysler trim package in the 1950s.'),(DT,'R-body','Chrysler\'s 1979 to 1981 full-size platform, adapted from the mid-size B-body.')])
yn(1980,1980,'The four-barrel 360 V8 was dropped from the regular lineup.')
veh(DD+'Mirada','','Dodge_Mirada',"Dodge's personal luxury coupe for 1980 to 1983, a sister of the second Chrysler Cordoba and the Imperial. It rode on a modified Aspen and Volaré platform and changed little in four years. Just under 53,000 were built.",
 None,[(1980,1983,'Only generation','Chrysler J platform.')])
MI='Mirada / Mirada CMX'
R([('stellantis:atlas16',1980,90,160,'Mirada','225 Slant Six'),('stellantis:atlas16',(1981,1983),85,165,'Mirada','225 Slant Six'),('stellantis:atlas18',1980,120,245,MI,'318 V8, two-barrel'),('stellantis:atlas18',(1981,1983),130,230,MI,'318 V8, two-barrel'),('stellantis:la360',1980,185,275,'Mirada CMX','360 V8, four-barrel (E58)')])
tr([('CMX',1980,1983,'The dressier version, with a roof trimmed to look like a convertible top. For 1980 it could have the 360 V8.')])
tm([(EP,'E58','Chrysler\'s code for the four-barrel 360 V8, offered here for 1980 only.'),(DT,'J platform','The platform shared with the 1980 Cordoba and the Imperial.')])
veh(DD+'Monaco','','Dodge_Monaco',"Dodge's top full-size car, launched for 1965 as a rival to the Pontiac Grand Prix. The full-size car ended in 1977 as the Royal Monaco, while the plain Monaco name moved to a mid-size car for 1977 and 1978. Dodge used the name again from 1990 to 1992 on a front-drive sedan.",
 "Only years with a clear rating are listed. Some of the horsepower figures in Wikipedia's article do not fit Chrysler's other cars of the same year, and those are left out.",[(1965,1968,'First generation'),(1969,1973,'Second generation'),(1974,1977,'Third generation','The Royal Monaco name arrived for 1975.'),(1977,1978,'Fourth generation','Mid-size B-body.'),(1990,1992,'Fifth generation','Front-drive sedan.')])
R([('stellantis:atlas20',1965,325,0,'Monaco','383 V8, four-barrel'),('stellantis:atlas20',1969,330,0,'Monaco / Monaco 500 / Brougham','383 V8, four-barrel'),('stellantis:rb440',1969,375,0,'Monaco / Monaco 500 / Brougham','440 Magnum V8'),('stellantis:rb440',1969,350,0,'Monaco wagon','440 V8'),('stellantis:rb440',1970,350,0,'Monaco / Monaco 500 / Brougham','440 V8')],'g')
R([('stellantis:b400',1978,190,0,'Monaco police car','400 V8','From a table of tested police cars.',W+'Dodge_St._Regis')])
tr([('Monaco 500',1969,1970,'An option package with bucket seats.'),('Brougham',1969,1973,'A luxury option package with a vinyl roof and a split front bench seat. From 1974 Monaco Brougham was a trim of its own.'),('Royal Monaco',1975,1977,'The upper full-size trim at first, with hidden headlights, and the name of the whole full-size line for 1977.')])
tm([(NH,'"Man with unlimited taste"','The first Monaco was advertised as the "Limited Edition Dodge for the Man with Unlimited Taste".'),(DT,'C-body','Chrysler\'s full-size platform, used by the Monaco through 1977.')])
yn(1970,1970,'The 440 Magnum was dropped, leaving the 350 hp 440 as the largest engine.')
yn(1974,1974,'Completely redesigned. The oil crisis began within days of its introduction.')

# ---- GM
veh(BU+'Centurion','','Buick_Centurion',"Buick's mid-line full-size car for 1971 to 1973, in place of the Wildcat. It sat between the LeSabre and the Electra 225 and was sold as a more luxurious car than the Wildcat had been. It is close to a LeSabre with its own grille, less chrome and no VentiPorts.",
 None,[(1971,1973,'Only generation','Two-door and four-door hardtops and a convertible.')])
R([('gm:buickv8',1971,315,510,'Centurion','455 V8, four-barrel')],'g')
R([('gm:buickv8',1972,250,0,'Centurion','455 V8, four-barrel'),('gm:buickv8',1973,175,0,'Centurion','350 V8, four-barrel')])
tr([('455 Stage 1',1971,1971,'The high-performance 455, offered with a manual transmission early in the 1971 model year.')])
tm([(NH,'Centurion','A Roman army officer. The name came from a 1956 Buick show car with a clear bubble roof and the first backup camera.'),(BS,'VentiPorts','The row of small openings on the fenders of other full-size Buicks. The Centurion had none.')])
yn(1971,1971,'From March 1971 a three-speed automatic was standard.')
veh(BU+'Skyhawk','','Buick_Skyhawk',"Buick's smallest car, in two unrelated generations. The 1975 to 1980 Skyhawk was a rear-drive hatchback related to the Chevrolet Monza and always had a Buick V6. The 1982 to 1989 car was front-drive and shared its J platform with the Chevrolet Cavalier.",
 None,[(1975,1980,'First generation','Rear-drive H-body hatchback.'),(1982,1989,'Second generation','Front-drive J-car.')])
R([('gm:buick231',(1975,1980),110,0,'Skyhawk','231 V6, two-barrel'),('gm:j18',1982,88,0,'Custom / Limited','1.8L four'),('gm:bra18',1982,84,0,'Custom / Limited','1.8L overhead-cam four'),('gm:cav20',1982,90,0,'Custom / Limited','2.0L four, carbureted (midyear)'),
   ('gm:cav20',1983,86,0,'Custom / Limited','2.0L four'),('gm:cav20',1984,88,0,'Custom / Limited','2.0L four'),('gm:bra18t',(1984,1986),150,150,'T-Type','1.8L turbo four'),
   ('gm:cav20',1987,88,0,'Custom / Limited','2.0L four'),('gm:bra18',1987,96,0,'Custom / Limited','2.0L overhead-cam four'),('gm:turbo20',1987,165,0,'T-Type','2.0L turbo four'),('gm:cav20',1989,90,0,'Skyhawk','2.0L four')])
tr([('Road Hawk',1979,1980,'A handling package with larger stabilizer bars, bigger tires and special trim.'),("Designers' Accent Edition",1979,1979,'An exterior trim package in yellow or red with black.'),('Custom / Limited',1982,1987,'The two regular trims of the front-drive car.'),('T-Type',1984,1987,'The sporty version with the turbo engine and firmer suspension, sold as a coupe or hatchback.')])
tm([(DT,'H-body','GM\'s platform for the Vega, Monza, Skyhawk, Starfire and Sunbird.'),(DT,'J platform','The front-drive platform shared with the Cavalier, Cimarron, Firenza and Sunbird.')])
yn(1979,1979,'Facelift with single rectangular headlights.')
veh(OL+'Starfire','','Oldsmobile_Starfire',"First a show car in 1953, then a trim name, and from 1961 to 1966 Oldsmobile's sporty full-size luxury car with bucket seats and the strongest Rocket V8. The name returned from 1975 to 1980 on a small hatchback related to the Chevrolet Monza.",
 None,[(1961,1966,'First generation','Full-size convertible and hardtop.'),(1975,1980,'Second generation','Rear-drive H-body hatchback.')])
R([('gm:rocket303',1961,330,0,'Starfire convertible','394 Skyrocket V8, four-barrel'),('gm:rocket303',1962,345,0,'Starfire convertible / Starfire hardtop','394 V8, four-barrel'),('gm:rocket303',1964,345,0,'Starfire convertible / Starfire hardtop','394 V8, four-barrel'),('gm:oldsv8',(1965,1966),375,0,'Starfire','425 V8, four-barrel')],'g')
R([('gm:buick231',(1975,1976),110,0,'Starfire / Starfire SX','231 V6, two-barrel'),('gm:ironduke',1978,85,0,'Starfire / Starfire SX','151 Iron Duke four')])
tr([('Starfire SX',None,None,'A named version of the small hatchback.'),('Firenza',1978,1980,'A sports package with special suspension, a front air dam and a rear spoiler.')])
tm([(NH,'Starfire','Named after the Lockheed F-94 Starfire jet fighter.'),(NH,'Jetstar I','A cheaper sister hardtop of 1964 with the same 345 hp V8.')])
yn(1961,1961,'The first full-size American car with an automatic shifted from a floor console.')
yn(1966,1966,'Last year of the big Starfire, sold only as a coupe and moved downmarket.')
yn(1977,1977,'A four-cylinder engine became standard.')
veh(PO+'Sunbird','','Pontiac_Sunbird',"Pontiac's small car from 1976 to 1994. The first Sunbird was a rear-drive cousin of the Chevrolet Monza. The front-drive car that followed was called J2000 for 1982 and 2000 for 1983 before the Sunbird name came back. The Sunfire replaced it for 1995.",
 None,[(1976,1980,'First generation','Rear-drive H-body.'),(1982,1987,'Second generation','Front-drive J-car, first called J2000 and 2000.'),(1988,1994,'Third generation','Restyled J-car.')])
R([('gm:vega23',1976,78,0,'Sunbird','2.3L four, one-barrel'),('gm:vega23',1976,87,0,'Sunbird','2.3L four, two-barrel'),('gm:buick231',1976,110,0,'Sunbird','231 V6'),('gm:ironduke',1977,90,0,'Sunbird / Formula','151 Iron Duke four'),
   ('gm:j18',1982,88,0,'J2000','1.8L four'),('gm:bra18',1982,84,0,'J2000','1.8L overhead-cam four'),('gm:cav20',1983,88,0,'2000','2.0L four'),('gm:bra18t',(1984,1986),150,150,'LE / SE / GT','1.8L turbo four'),
   ('gm:bra18',(1987,1991),96,118,'LE / SE','2.0L overhead-cam four'),('gm:turbo20',(1987,1990),165,175,'GT','2.0L turbo four'),('gm:gm60v6',1991,140,185,'GT / SE','3.1L V6, multi-port injection'),('gm:bra18',1992,110,124,'LE / SE','2.0L overhead-cam four, multi-port injection')])
tr([('Formula',1977,1980,'A package with the handling suspension, a three-piece spoiler, decals and a Trans Am-style steering wheel.'),('GT',1986,1994,'The top model, with fender flares and hidden headlights. Fewer than 1,300 GT convertibles were sold.'),('Safari',None,None,'The name Pontiac used for the wagon. It was dropped after 1988.'),('LE',1989,1994,'The base model\'s new name from 1989.')])
tm([(NH,'J2000','The front-drive car\'s 1982 name. It became the 2000 for 1983 and the 2000 Sunbird for 1984.'),(DT,'J platform','The front-drive platform shared with the Cavalier, Skyhawk, Firenza and Cimarron.')])
yn(1983,1983,'Renamed Pontiac 2000. The overhead-cam engine from Brazil became standard.')
yn(1987,1987,'Both overhead-cam engines grew from 1.8L to 2.0L.')
yn(1991,1991,'A 140 hp 3.1L V6 with 185 lb-ft replaced the turbo.')
