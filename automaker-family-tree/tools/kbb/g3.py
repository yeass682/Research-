# v237: cars of the late 1960s and 1970s, then disagreements between sources
from g2 import *
import g2
# engine cards
eng('gm','v6200','200 cu in Chevrolet V6','','V6','g',"The first Chevrolet 90-degree V6, new for the 1978 Malibu.")
eng('gm','sbc267','267 cu in small-block V8','','V8','g',"A small version of the Chevrolet small-block V8, offered in the Malibu, Monte Carlo, El Camino and Caprice around 1979 to 1981.")
# ---- Thunderbird
on(F+'Thunderbird','Ford_Thunderbird')
T67='Hardtop / Landau / Landau sedan';T70='Hardtop / Landau / Landau sedan'
T6='Ford_Thunderbird_(sixth_generation)';T7='Ford_Thunderbird_(seventh_generation)';T5='Ford_Thunderbird_(fifth_generation)'
CZ('s8203',[(0,'ford:fe',T67,'390 V8, four-barrel')])
CZ('s14620',[(2,'ford:fe',T67,'390 V8, four-barrel'),(3,'ford:v460',T67,'429 V8, four-barrel')])
CZ('s5631',[(2,'ford:v460',T67,'429 V8, four-barrel')])
CZ('s9597',[(0,'ford:v460',T70,'429 V8, four-barrel')])
CZ('s9701',[(6,'ford:v460',T70,'429 V8, four-barrel')])
on(F+'Thunderbird',T6)
R([('ford:v460',1975,220,0,'Hardtop','460 V8, four-barrel')])
CZ('s10552',[(0,'ford:v460','Hardtop','460 V8, four-barrel')])
T77='Thunderbird / Town Landau'
CZ('s10551',[(0,'ford:windsor302',T77,'302 V8, two-barrel'),(1,'ford:windsor58',T77,'351 V8, two-barrel','The page does not say which of the two 351 V8s this is.'),(2,'ford:m335',T77,'400 V8, two-barrel')])
on(F+'Thunderbird',T7)
R([('ford:m335',1977,149,0,T77,'351M V8, two-barrel')])
T78='Thunderbird / Town Landau / Diamond Jubilee';T79='Thunderbird / Heritage'
CZ('s11631',[(0,'ford:windsor302',T78,'302 V8, two-barrel'),(1,'ford:m335',T78,'351M V8, two-barrel'),(2,'ford:m335',T78,'400 V8, two-barrel')])
CZ('s8913',[(0,'ford:windsor302',T79,'302 V8, two-barrel'),(1,'ford:windsor58',T79,'351 V8, two-barrel','The page does not say which of the two 351 V8s this is.')])
tr([('Diamond Jubilee Edition',1978,1978,"Marked Ford's 75th year. Nearly every option was included, and it came close to doubling the car's price to about $12,000."),
    ('Heritage',1979,1979,'Much the same equipment as the Diamond Jubilee, in maroon or light medium blue.')],W+T7)
tr([('Burgundy / White and Gold luxury groups',1974,1974,'The first special luxury groups, with matching paint and interior trim.'),
    ('Copper / Silver / Jade luxury groups',1975,1975,'Three new color-themed luxury groups for 1975.')],W+T6)
tr([('Landau sedan',1967,1971,'The only four-door Thunderbird, with rear-hinged back doors. It replaced the convertible.')],W+T5)
tm([(BS,'Four-door Thunderbird','From 1967 to 1971 Ford sold a four-door Thunderbird with rear-hinged back doors, like the Lincoln Continental of the time.',W+T5),
    (DT,'Shared with the Mark','The 1972 to 1976 Thunderbird shares its chassis with the Continental Mark IV. At more than 5,000 pounds it is the largest and heaviest Thunderbird.',W+T6)])
yn(1967,1967,'A larger, body-on-frame Thunderbird. The convertible is dropped and a four-door is added.',W+T5)
yn(1968,1968,'The 429 V8 is introduced.',W+T5)
yn(1972,1972,'Redesigned on the Continental Mark IV chassis, as a two-door hardtop only.',W+T6)
yn(1977,1977,"Moved to Ford's mid-size chassis. Nearly 10 inches shorter and 900 pounds lighter.",W+T7)
# ---- Torino, Elite
on(F+'Torino','Ford_Torino')
GT='Torino / Gran Torino / Gran Torino Brougham'
CZ('s11713',[(0,'ford:windsor302',GT,'302 V8, two-barrel'),(1,'ford:boss351',GT,'351 V8, two-barrel'),(2,'ford:m335',GT,'400 V8, two-barrel'),(3,'ford:v460',GT,'460 V8, four-barrel'),(5,'ford:boss351','Gran Torino Sport','351 Cobra Jet V8, four-barrel')])
CZ('s23974',[(1,'ford:m335',GT,'351 V8, two-barrel')])
CZ('s9606',[(0,'ford:m335',GT,'351 V8, two-barrel'),(1,'ford:m335',GT,'400 V8, two-barrel'),(2,'ford:v460',GT,'460 V8, four-barrel')])
yn(1972,1972,'Redesigned with a separate frame. Two-door cars ride on a 114-inch wheelbase, and sedans and wagons on 118 inches.',W+'Mercury_Montego')
# ---- Galaxie / LTD, Falcon, Maverick
on(F+'Galaxie','Ford_Galaxie')
G7='Custom / Galaxie 500 / XL / LTD'
CZ('s33421',[(0,'ford:six240','Custom / Galaxie 500','240 inline-six'),(1,'ford:windsor302',G7,'302 V8, two-barrel'),(2,'ford:windsor58',G7,'351 V8, two-barrel'),(3,'ford:fe',G7,'390 V8, two-barrel'),(7,'ford:cj429',G7,'429 V8, four-barrel')])
CZ('s30145',[(0,'ford:m335','Galaxie 500 / LTD / LTD Brougham','400 V8, two-barrel')])
on(F+'Falcon','Ford_Falcon_(North_America)')
CZ('s20689',[(0,'ford:thrift6','Falcon / Futura','170 inline-six')])
CZ('s18647',[(0,'ford:thrift6','Falcon / Futura','170 inline-six'),(1,'ford:thrift6','Falcon / Futura','200 inline-six')])
on(F+'Maverick (1970)','Ford_Maverick_(1970–1977)')
CZ('s8911',[(0,'ford:thrift6','Maverick','200 inline-six'),(1,'ford:windsor302','Maverick','302 V8, two-barrel')])
# ---- Mercury
on(M+'Cougar','Mercury_Cougar')
CZ('s14626',[(0,'ford:boss351','Cougar / XR-7','351 Cleveland V8, two-barrel'),(3,'ford:boss351','Cougar / XR-7','351 Cobra Jet V8, four-barrel')])
CG='Cougar / XR-7'
CZ('s8209',[(0,'ford:windsor302',CG,'302 V8, two-barrel'),(1,'ford:windsor58',CG,'351 Windsor V8, two-barrel'),(2,'ford:m335',CG,'351M V8, two-barrel'),(3,'ford:m335',CG,'400 V8, two-barrel')])
CZ('s26902',[(0,'ford:windsor302',CG,'302 V8, two-barrel'),(2,'ford:m335',CG,'351M V8, two-barrel')])
on(M+'Comet','Mercury_Comet')
CZ('s30933',[(0,'ford:thrift6','Comet','200 inline-six')])
on(M+'Montego','Mercury_Montego')
CZ('s27854',[(0,'ford:thrift6','Montego / Montego MX','250 inline-six'),(1,'ford:windsor302','Montego / Montego MX / MX Brougham','302 V8, two-barrel')])
tr([('Montego',1968,1976,'The base car, twin of the Ford Torino.'),('Montego MX',1968,1976,'The better-trimmed version. It took over from the Comet Caliente.'),
    ('MX Brougham',1968,1976,'The top trim. In 1970 it had hidden headlights.'),('MX Villager',None,None,'The wagon with wood-look side panels, added for 1970.'),
    ('Montego GT',1972,1973,'A two-door fastback, the counterpart of the Gran Torino SportsRoof.'),('Cyclone package',1972,1972,'The Cyclone had become an option on the Montego. Only 30 were built for 1972.')])
tm([(NH,'Montego and Comet','The Montego began in 1968 as the upper trim of the Comet line. By 1970 the Comet name was gone from the mid-size cars.'),
    (BS,'Pillared hardtop','A sedan with frameless door glass and a thin center pillar. It replaced the true four-door hardtop for 1972.')])
yn(1972,1972,'Redesigned with a separate frame and two wheelbases, 114 inches for two-doors and 118 for sedans and wagons.')
yn(1974,1974,'The 460 V8 becomes available, and the Cougar XR-7 moves onto the Montego two-door body.')
yn(1976,1976,'Last year. The Cougar name replaces Montego across the mid-size line for 1977.')
on(M+'Monterey','Mercury_Monterey')
CZ('s29800',[(0,'ford:fe','Monterey','390 V8, two-barrel'),(1,'ford:fe','Monterey','390 V8, four-barrel'),(2,'ford:fe','Monterey','427 V8')])
CZ('s32869',[(0,'ford:fe','Monterey','390 V8, two-barrel'),(1,'ford:fe','Monterey','428 V8, four-barrel')])
CZ('s31145',[(0,'ford:fe','Monterey / Monterey Custom','390 V8, two-barrel'),(3,'ford:v460','Monterey / Monterey Custom','429 V8, four-barrel')])
tr([('Monterey Custom',1969,1969,'A better-trimmed Monterey, sold as two- and four-door hardtops, a sedan and a wagon.')],IXU['s31145'])
on(M+'Marauder','Mercury_Marauder')
CZ('s17947',[(0,'ford:fe','Marauder','390 V8, two-barrel'),(1,'ford:v460','Marauder','429 V8, two-barrel'),(3,'ford:v460','Marauder','429 V8, four-barrel')])
# ---- Lincoln
on(LI+'Continental','Lincoln_Continental')
CZ('s7196',[(0,'ford:mel430','Sedan / Convertible','430 V8, four-barrel')])
CZ('s12731',[(0,'ford:mel430','Sedan / Convertible','430 V8, four-barrel')])
CZ('s16921',[(0,'ford:mel430','Sedan / Hardtop Coupe / Convertible','462 V8, four-barrel')])
CZ('s7534',[(0,'ford:mel430','Sedan / Hardtop Coupe / Convertible','462 V8, four-barrel')])
CZ('s22211',[(0,'ford:mel430','Sedan / Hardtop Coupe','462 V8, four-barrel'),(1,'ford:v460','Sedan / Hardtop Coupe','460 V8, four-barrel')])
CZ('s18603',[(0,'ford:v460','Sedan / Hardtop Coupe','460 V8, four-barrel'),(1,'ford:v460','Sedan / Hardtop Coupe','460 V8, four-barrel, second rating')])
CZ('s31365',[(0,'ford:v460','Sedan / Hardtop Coupe','460 V8, four-barrel')])
CZ('s14479',[(0,'ford:m335','Sedan / Hardtop Coupe','400 V8, two-barrel'),(1,'ford:v460','Sedan / Hardtop Coupe','460 V8, four-barrel')])
CZ('s27067',[(0,'ford:m335','Sedan / Hardtop Coupe','400 V8, two-barrel')])
CZ('s19002',[(0,'ford:m335','Sedan / Hardtop Coupe',"400 V8, two-barrel")])
tm([(BS,'Four-door convertible',"The Continental convertible of the 1960s had four doors. The 1967 model was the last four-door convertible built by an American maker."),
    (NH,'Continental Mark series','A separate line of two-door personal luxury cars: the Mark II of 1956 and 1957, then the Mark III of 1969 and its successors. They have their own entries.')])
yn(1961,1976,"The Continental is Lincoln's only model line in these years.")
yn(1981,1981,'Renamed Lincoln Town Car, freeing the Continental name for a smaller 1982 sedan.')
M3='Lincoln_Continental_Mark_III'
veh(LI+'Continental Mark III','',M3,
 "Lincoln's personal luxury coupe of 1969 to 1971, with hidden headlights, a Rolls-Royce style grille and a spare-tire shape on the trunk lid. It was built on the chassis of the four-door Thunderbird.",
 "It was shown at the 12 Hours of Sebring in March 1968 and went on sale as an early 1969 model. The Mark IV replaced it for 1972.",[[1969,1971,"Only generation","460 V8, rear-wheel drive"]])
R([('ford:v460',(1969,1971),365,0,'Mark III','460 V8, four-barrel')],'g')
tr([('Mark III',1969,1971,'Sold as one two-door hardtop. Power steering, brakes, windows and seats were standard.')])
tm([(NH,'Continental, not Lincoln',"In these years the Mark cars were badged and sold as Continentals through Lincoln-Mercury dealers. The Lincoln name came with the Mark VII."),
    (DT,'Thunderbird chassis',"Lee Iacocca, then a Ford vice president, asked for a Rolls-Royce style grille on a Thunderbird. The Mark III shares that car's side-rail frame.")])
yn(1970,1970,'A vinyl roof, Michelin radial tires, hidden wipers and a locking steering column become standard. Lincoln sold 21,432.')
on(LI+'Continental Mark IV','Lincoln_Continental_Mark_IV')
on(LI+'Continental Mark V','Lincoln_Continental_Mark_V')
M5='Mark V / Designer Series / Diamond Jubilee'
CZ('s14148',[(0,'ford:m335',M5,'400 V8, two-barrel'),(1,'ford:v460',M5,'460 V8, four-barrel')])
CZ('s24784',[(0,'ford:m335',"Mark V / Designer Series / Collector's Series",'400 V8, two-barrel')])
# ---- Chevrolet
on(G+'Impala','Chevrolet_Impala')
CZ('s24095',[(0,'gm:atlas14','Impala','250 inline-six'),(1,'gm:sbc307','Impala','307 V8, two-barrel')])
CZ('s20837',[(1,'gm:atlas15','Impala / Custom Coupe','350 V8, four-barrel'),(0,'gm:sbc400','Impala / Custom Coupe','400 V8, two-barrel'),(2,'gm:ls5c3','Impala / Custom Coupe','454 V8, four-barrel'),(3,'gm:ls5c3','Impala / Custom Coupe','454 V8, four-barrel, high output')])
CZ('s14473',[(0,'gm:atlas15','Impala / Custom Coupe','350 V8, two-barrel'),(1,'gm:atlas16','Impala / Custom Coupe','402 V8, four-barrel'),(2,'gm:ls5c3','Impala / Custom Coupe','454 V8, four-barrel')])
CZ('s22638',[(0,'gm:atlas15','Impala / Custom Coupe','350 V8, two-barrel'),(2,'gm:atlas15','Impala / Custom Coupe','350 V8, four-barrel'),(1,'gm:sbc400','Impala / Custom Coupe','400 V8, two-barrel'),(3,'gm:ls4bb','Impala / Custom Coupe','454 V8, four-barrel'),(4,'gm:ls4bb','Impala / Custom Coupe','454 V8, four-barrel, high output')])
tm([(EP,'Turbo-Jet',"Chevrolet's name for its big-block V8s, such as the 396, 402 and 454. Small-blocks were called Turbo-Fire.",W+'Chevrolet_Monte_Carlo')])
on(G+'Caprice','Chevrolet_Caprice')
CC2='Caprice Classic'
CZ('s32389',[(0,'gm:sbc400',CC2,'400 V8, two-barrel'),(1,'gm:ls4bb',CC2,'454 V8, four-barrel'),(2,'gm:ls4bb',CC2,'454 V8, four-barrel')])
CZ('s18999',[(0,'gm:sbc400',CC2,'400 V8, two-barrel'),(1,'gm:ls4bb',CC2,'454 V8, four-barrel')])
CZ('s12086',[(0,'gm:atlas15',CC2,'350 V8, two-barrel'),(1,'gm:atlas15',CC2,'350 V8, four-barrel'),(2,'gm:sbc400',CC2,'400 V8, four-barrel')])
on(G+'Monte Carlo','Chevrolet_Monte_Carlo')
R([('gm:atlas15',1970,250,345,'Monte Carlo','350 Turbo-Fire V8, two-barrel'),('gm:atlas15',1970,300,380,'Monte Carlo','350 Turbo-Fire V8, four-barrel'),
   ('gm:sbc400',1970,265,400,'Monte Carlo','400 Turbo-Fire V8, two-barrel'),('gm:atlas16',1970,330,410,'Monte Carlo','402 Turbo-Jet V8, four-barrel'),
   ('gm:ls5c3',1970,360,0,'SS 454','454 Turbo-Jet V8, four-barrel'),
   ('gm:atlas15',1971,245,0,'Monte Carlo','350 V8, two-barrel','The same table lists 165 net hp.'),('gm:atlas15',1971,270,0,'Monte Carlo','350 V8, four-barrel','The same table lists 175 net hp.'),
   ('gm:atlas16',1971,300,0,'Monte Carlo','402 V8, four-barrel','Sold as the Turbo-Jet 400. The same table lists 260 net hp.'),('gm:ls5c3',1971,365,0,'SS 454','454 V8, four-barrel','The same table lists 285 net hp.')],'g')
R([('gm:atlas15',1972,165,0,'Monte Carlo / Custom','350 V8, two-barrel'),('gm:atlas15',1972,175,0,'Monte Carlo / Custom','350 V8, four-barrel','The only engine offered in California that year.'),
   ('gm:atlas16',1972,240,0,'Monte Carlo / Custom','402 V8, four-barrel'),('gm:ls5c3',1972,270,0,'Monte Carlo / Custom','454 V8, four-barrel')],'n')
MC='Monte Carlo / S / Landau'
CZ('s33630',[(0,'gm:atlas15',MC,'350 V8, two-barrel'),(1,'gm:atlas15',MC,'350 V8, four-barrel'),(2,'gm:ls4bb',MC,'454 V8, four-barrel')])
CZ('s8910',[(0,'gm:atlas15',MC,'350 V8, two-barrel'),(1,'gm:atlas15',MC,'350 V8, four-barrel')])
CZ('s26884',[(0,'gm:sbc305c',MC,'305 V8, two-barrel')])
CZ('s8958',[(0,'gm:buick231','Monte Carlo / Landau','231 Buick V6'),(1,'gm:sbc305c','Monte Carlo / Landau','305 V8, two-barrel')])
ML='Monte Carlo / Landau'
CZ('s16334',[(0,'gm:v6200',ML,'200 V6'),(1,'gm:atlas14',ML,'250 inline-six'),(2,'gm:sbc267',ML,'267 V8'),(3,'gm:sbc305c',ML,'305 V8, four-barrel')])
tr([('SS 454',1970,1971,'The performance package, with a 454 V8, stiffer suspension and wider wheels. 3,823 were built for 1970 and 1,919 for 1971.'),
    ('Custom',1972,1972,'A one-year option with a special suspension, available with any engine.')])
tm([(EP,'Turbo-Jet 400','A 402 cu in big-block V8 sold under the 400 name. The Turbo-Fire 400 was a different engine, a true 400 cu in small-block.'),
    (BS,'Personal luxury coupe','A two-door built on a mid-size chassis but trimmed and styled like a bigger car. The 1970 Monte Carlo cost $218 more than a Chevelle Malibu.')])
yn(1970,1970,'First year. A strike cut early production, and 159,341 were sold.')
yn(1972,1972,'The SS and the four-speed manual are dropped. Production reaches a record 180,819.')
on(G+'Malibu','Chevrolet_Malibu')
MB='Malibu / Malibu Classic'
CZ('s9334',[(0,'gm:v6200',MB,'200 V6'),(1,'gm:sbc267',MB,'267 V8'),(2,'gm:sbc305c',MB,'305 V8, four-barrel')])
tr([('Malibu (1978–83)',1978,1983,'The base car of the first Malibu to be its own model line.'),('Malibu Classic',1974,1983,'The better-trimmed version. It began as the top Chevelle.'),
    ('Malibu Classic Landau',1978,1978,'Two-tone paint and a vinyl top.')])
tm([(NH,'Malibu and Chevelle','Malibu was a trim level of the Chevelle from 1964. For 1978 it replaced the Chevelle name altogether.')])
yn(1978,1978,'The Malibu becomes its own line, more than a foot shorter and 500 to 1,000 pounds lighter than before.')
on(G+'Chevy II / Nova','Chevrolet_Chevy_II_/_Nova')
CZ('s24030',[(0,'gm:atlas14','Nova / Nova Custom','250 inline-six'),(1,'gm:sbc307','Nova / Nova Custom','307 V8, two-barrel')])
# ---- Buick
on(BU+'Riviera','Buick_Riviera')
CZ('s14228',[(0,'gm:nailhead','Riviera','425 Nailhead V8, four-barrel'),(1,'gm:nailhead','Riviera Gran Sport','425 Nailhead V8')])
CZ('s24029',[(0,'gm:buickv8','Riviera / Gran Sport','430 V8, four-barrel')])
CZ('s19682',[(0,'gm:buickv8','Riviera / Gran Sport','430 V8, four-barrel')])
CZ('s32784',[(0,'gm:buickv8','Riviera','455 V8, four-barrel'),(1,'gm:buickv8','Riviera','455 V8, higher rating')])
CZ('s13844',[(0,'gm:buickv8','Riviera','455 V8, four-barrel'),(1,'gm:buickv8','Riviera','455 V8, higher rating')])
CZ('s16332',[(0,'gm:buickv8','Riviera','350 Buick V8, four-barrel'),(1,'gm:oldsv8','Riviera','403 Oldsmobile V8, four-barrel')])
CZ('s17183',[(0,'gm:oldsv8','Riviera','350 V8, four-barrel')])
yn(1966,1966,'New body, longer and wider and 200 pounds heavier. The headlights pivot behind the grille.')
yn(1967,1967,'A new 430 V8 replaces the 425 Nailhead.')
yn(1968,1968,'Restyled bumpers wrap around the grille and tail lamps. Sales reach a record 49,284.')
on(BU+'LeSabre','Buick_LeSabre')
CZ('s8909',[(0,'gm:buickv8','LeSabre / LeSabre Custom','350 V8, two-barrel')])
CZ('s22435',[(0,'gm:buickv8','LeSabre / LeSabre Custom','350 V8, two-barrel'),(1,'gm:buickv8','LeSabre / LeSabre Custom','350 V8, four-barrel')])
CZ('s9879',[(0,'gm:buick231','LeSabre','231 V6, two-barrel'),(1,'gm:buickv8','LeSabre / LeSabre Custom','350 V8, four-barrel'),(2,'gm:buickv8','LeSabre / LeSabre Custom','455 V8, four-barrel')])
on(BU+'Century','Buick_Century')
CE='Century / Luxus / Regal'
CZ('s28736',[(0,'gm:buickv8',CE,'350 V8, two-barrel'),(1,'gm:buickv8',CE,'350 V8, four-barrel'),(2,'gm:buickv8',CE,'455 V8, four-barrel')])
R([('gm:buickv8',1973,190,0,'Century Gran Sport','350 V8, four-barrel, dual exhaust'),('gm:buickv8',1973,270,390,'Century Gran Sport Stage 1','455 V8, four-barrel','Sold only with the Turbo-Hydramatic 400 automatic.')])
CZ('s29739',[(0,'gm:buick231','Century / Century Custom / Special','231 V6, two-barrel')])
CZ('s29823',[(0,'gm:buick231','Century / Century Custom / Special','231 V6, two-barrel'),(1,'gm:buickv8','Century / Century Custom','350 V8, four-barrel')])
tr([('Century 350',1973,1973,'The fastback coupe with large rear side glass.'),('Luxus',1973,1974,'The better-trimmed version, with a notchback roof and narrow opera windows. Renamed Century Custom for 1975.'),
    ('Century Regal',1973,1975,'The top coupe. It became a separate model, the Regal, for 1976.'),('Gran Sport',1973,1975,'An option package with firmer suspension, extra gauges and its own trim, offered with any engine.'),
    ('Special',1975,1976,'An economy coupe sold only with the V6.'),('Free Spirit',1975,1976,'Pace-car replicas. The 1975 has a 350 V8 and Hurst Hatch roof panels, and the 1976 has the 231 V6.')])
tm([(EP,'Stage 1',"Buick's strongest 455 V8. In the 1973 Century it was rated at 270 net hp and 390 lb-ft."),
    (NH,'Century and Skylark','The Century name came back for 1973 in place of Skylark on Buick\'s mid-size cars.')])
yn(1973,1973,'The Century returns as Buick\'s mid-size car, on the redesigned rear-drive A-body.')
yn(1975,1975,'The 231 V6 becomes standard on coupes and sedans, and the 455 is gone.')
on(BU+'Electra','Buick_Electra')
EL='Electra 225 / Limited'
CZ('s25377',[(0,'gm:buickv8',EL,'455 V8, four-barrel')])
CZ('s31140',[(0,'gm:buickv8','Electra 225 / Limited / Park Avenue','350 V8, four-barrel'),(1,'gm:oldsv8','Electra 225 / Limited / Park Avenue','403 Oldsmobile V8, four-barrel')])
# ---- Oldsmobile
on(OL+'Toronado','Oldsmobile_Toronado')
TO='Toronado / Brougham'
CZ('s32329',[(0,'gm:oldsv8',TO,'455 V8, four-barrel')]);CZ('s14477',[(0,'gm:oldsv8',TO,'455 V8, four-barrel')]);CZ('s26553',[(0,'gm:oldsv8',TO,'455 V8, four-barrel')])
on(OL+'Ninety-Eight','Oldsmobile_98')
CZ('s26824',[(0,'gm:oldsv8','Ninety-Eight','455 V8, four-barrel')])
on(OL+'Eighty-Eight','Oldsmobile_88')
D8='Delta 88 / Royale'
CZ('s22222',[(0,'gm:oldsv8',D8,'350 V8, four-barrel'),(1,'gm:oldsv8',D8,'455 V8, four-barrel')])
CZ('s26825',[(0,'gm:buick231',D8,'231 V6, two-barrel'),(1,'gm:oldsv8',D8,'260 V8, two-barrel'),(3,'gm:pontiacv8',D8,'301 Pontiac V8, two-barrel'),(4,'gm:oldsv8',D8,'350 V8, four-barrel'),(2,'gm:oldsdiesel',D8,'350 diesel V8')])
on(OL+'Cutlass','Oldsmobile_Cutlass')
CZ('s2102',[(0,'gm:atlas14','Cutlass S / Supreme','250 inline-six'),(1,'gm:oldsv8','Cutlass S / Supreme','260 V8, two-barrel'),(2,'gm:oldsv8','Cutlass S / Supreme','455 V8, four-barrel')])
CZ('s9899',[(0,'gm:buick231','Cutlass S / Supreme','231 V6, two-barrel'),(1,'gm:oldsv8','Cutlass S / Supreme','260 V8, two-barrel'),(2,'gm:oldsv8','Cutlass S / Supreme','350 V8, four-barrel'),(3,'gm:oldsv8','Cutlass S / Supreme','403 V8, four-barrel')])
CZ('s22359',[(0,'gm:buick231','Cutlass / Brougham / Supreme','231 V6, two-barrel')])
# ---- Pontiac
on(PO+'Bonneville','Pontiac_Bonneville')
CZ('s33422',[(0,'gm:pontiacv8','Bonneville','400 V8, two-barrel'),(1,'gm:pontiacv8','Bonneville','400 V8, two-barrel, higher rating'),(2,'gm:pontiacv8','Bonneville','400 V8, four-barrel'),(4,'gm:pontiacv8','Bonneville','400 V8, four-barrel, higher rating'),(3,'gm:pontiacv8','Bonneville','455 V8, four-barrel'),(5,'gm:pontiacv8','Bonneville','455 V8, higher rating','The 400 four-barrel is listed at the same 250 hp.')])
BV='Bonneville / Brougham'
CZ('s24037',[(0,'gm:pontiacv8',BV,'301 V8, two-barrel'),(1,'gm:pontiacv8',BV,'350 V8, four-barrel')])
CZ('s32351',[(0,'gm:pontiacv8',BV,'301 V8, two-barrel'),(1,'gm:pontiacv8',BV,'301 V8, four-barrel'),(2,'gm:buickv8',BV,'350 V8','Of the two 350 V8s listed, this one matches the Buick engine in the 1979 Electra.'),(3,'gm:oldsv8',BV,'350 V8, four-barrel','Of the two 350 V8s listed, this one matches the Oldsmobile engine in the 1979 Delta 88.')])
GV='Pontiac_Grand_Ville'
veh(PO+'Grand Ville','',GV,"Pontiac's top full-size car from 1971 to 1975, placed above the Bonneville. Its convertible was Pontiac's last until 1983.",
 "A 455 V8, automatic transmission, power steering and front disc brakes were standard. For 1975 the standard engine was a 400.",[[1971,1975,"Only generation","455 V8; 400 V8 standard for 1975"]])
CZ('s26297',[(0,'gm:pontiacv8','Grand Ville','455 V8, four-barrel')])
tr([('Grand Ville',1971,1974,'Hardtop coupe, hardtop sedan or convertible, with an upright rear roofline of its own.'),('Grand Ville Brougham',1975,1975,'The last-year name, with power windows and a carpeted trunk as standard.'),
    ('Grand Safari',1973,1975,'The station wagon.')])
tm([(BS,'Last big Pontiac convertible','Fewer than 5,000 Grand Ville convertibles were built each year. The 1971 is the rarest, at just under 1,800.'),
    (PB,'Adjustable pedals','A rare option on full-size Pontiacs from 1974 to 1976 that moved the brake and accelerator pedals.')])
yn(1973,1973,"From this year the Grand Ville is Pontiac's only full-size convertible.")
on(PO+'Catalina','Pontiac_Catalina')
R([('gm:pontiacv8',1969,330,0,'Catalina','400 V8, four-barrel'),('gm:pontiacv8',1969,370,0,'Catalina','428 V8, four-barrel'),
   ('gm:pontiacv8',1970,255,0,'Catalina','350 V8, two-barrel'),('gm:pontiacv8',1970,265,0,'Catalina','400 V8, two-barrel, regular fuel'),('gm:pontiacv8',1970,290,0,'Catalina / Safari','400 V8, two-barrel'),
   ('gm:pontiacv8',1970,330,0,'Catalina','400 V8, four-barrel'),('gm:pontiacv8',1970,360,0,'Catalina','455 V8, four-barrel'),('gm:pontiacv8',1970,370,0,'Catalina','455 HO V8, four-barrel'),
   ('gm:pontiacv8',1971,255,0,'Catalina','350 V8, two-barrel'),
   ('gm:pontiacv8',1971,265,0,'Catalina / Catalina Brougham / Safari','400 V8, two-barrel','The article gives this gross figure when comparing 1971 with 1972.')],'g')
R([('gm:pontiacv8',1972,175,0,'Catalina / Catalina Brougham / Safari','400 V8, two-barrel'),('gm:pontiacv8',1972,185,0,'Catalina / Catalina Brougham / Safari','455 V8, two-barrel'),('gm:pontiacv8',1972,250,0,'Catalina / Catalina Brougham / Safari','455 V8, four-barrel'),
   ('gm:pontiacv8',1973,150,0,'Catalina','350 V8, two-barrel'),('gm:pontiacv8',1973,170,0,'Catalina / Safari','400 V8, two-barrel'),('gm:pontiacv8',1973,230,0,'Catalina / Safari','400 V8, four-barrel'),('gm:pontiacv8',1973,250,0,'Catalina / Safari','455 V8, four-barrel')],'n')
tr([('Catalina Brougham',1971,1972,'A better-trimmed series above the regular Catalina.'),('Safari',1970,1973,'The station wagon. It came with the 400 V8 as standard.')])
yn(1970,1970,'A 350 V8 is the new standard engine on coupes and sedans, and a 455 replaces the 428.')
yn(1972,1972,'Last year for the Catalina convertible and the Catalina Brougham.')
on(PO+'Tempest / LeMans','Pontiac_LeMans')
LM='LeMans'
CZ('s18996',[(0,'gm:atlas14',LM,'250 inline-six')])
CZ('s19000',[(0,'gm:atlas14','LeMans / Grand LeMans','250 inline-six'),(1,'gm:pontiacv8','LeMans / Grand LeMans','350 V8, two-barrel'),(3,'gm:pontiacv8','LeMans / Grand LeMans','350 V8, four-barrel'),(2,'gm:pontiacv8','LeMans / Grand LeMans','400 V8, two-barrel'),(4,'gm:pontiacv8','LeMans / Grand LeMans','400 V8, four-barrel')])
GL='LeMans / Grand LeMans'
CZ('s10963',[(0,'gm:buick231',GL,'231 V6, two-barrel'),(1,'gm:pontiacv8',GL,'301 V8, two-barrel'),(2,'gm:pontiacv8',GL,'350 V8, four-barrel'),(6,'gm:oldsv8',GL,'403 Oldsmobile V8, four-barrel')])
CZ('s27813',[(0,'gm:buick231','LeMans / Grand LeMans','231 V6, two-barrel')])
tr([('Luxury LeMans',1972,1974,'The top version, with an upgraded interior. It became the Grand LeMans for 1975.'),
    ('LeMans GT',1972,1972,'An option for V8 coupes that replaced the GT-37 package.')])
yn(1972,1972,'Every mid-size Pontiac is now a LeMans, and the GTO goes back to being an option package.')
# ---- Chrysler, Dodge, Plymouth
on(CH+'Newport','Chrysler_Newport')
NP='Newport / Newport Custom'
CZ('s15356',[(0,'stellantis:atlas20','Newport','383 V8, two-barrel')])
CZ('s13711',[(0,'stellantis:atlas20',NP,'383 V8, two-barrel')]);CZ('s22225',[(0,'stellantis:atlas20',NP,'383 V8, two-barrel')])
CZ('s32874',[(0,'stellantis:la360',NP,'360 V8, two-barrel')])
on(CH+'300 Sport','Chrysler_300_non-letter_series')
CZ('s9536',[(0,'stellantis:atlas20','300','383 V8, four-barrel'),(1,'stellantis:rb440','300','440 V8, four-barrel')])
on(CH+'New Yorker','Chrysler_New_Yorker')
CZ('s25603',[(0,'stellantis:rb440','New Yorker','440 V8')])
NB='New Yorker Brougham'
CZ('s18994',[(1,'stellantis:b400',NB,'400 V8'),(2,'stellantis:b400',NB,'400 V8, four-barrel'),(0,'stellantis:rb440',NB,'440 V8, four-barrel')])
CZ('s27835',[(0,'stellantis:rb440',NB,'440 V8, four-barrel')])
on(CH+'Cordoba','Chrysler_Cordoba')
CZ('s15392',[(0,'stellantis:atlas18','Cordoba','318 V8, two-barrel')])
CZ('s7535',[(0,'stellantis:b400','Cordoba','400 V8, four-barrel','The page prints 240 lb-ft, which does not fit the 305 lb-ft it gives the same engine in the 1977 Monaco, so torque is left out here.','x')])
CZ('s9607',[(0,'stellantis:atlas18','Cordoba','318 V8, two-barrel'),(1,'stellantis:la360','Cordoba','360 V8, two-barrel'),(2,'stellantis:la360','Cordoba 300','360 V8, four-barrel')])
on(DD+'Charger','Dodge_Charger_(1966)')
CZ('s18539',[(0,'stellantis:atlas16','Charger','225 Slant Six'),(1,'stellantis:rb440','Charger / SE','440 V8')])
CZ('s21175',[(0,'stellantis:atlas16','Charger','225 Slant Six'),(1,'stellantis:atlas18','Charger / SE','318 V8, two-barrel'),(2,'stellantis:la360','Charger / SE','360 V8, four-barrel')])
CZ('s30179',[(0,'stellantis:la360','Charger SE','360 V8, two-barrel'),(2,'stellantis:la360','Charger SE','360 V8, four-barrel'),(1,'stellantis:b400','Charger SE','400 V8'),(3,'stellantis:rb440','Charger SE','440 V8')])
on(DD+'Monaco','Dodge_Monaco')
R([('stellantis:atlas20',1971,290,0,'Monaco / Brougham','383 V8, four-barrel'),('stellantis:rb440',1971,320,0,'Monaco / Brougham','440 V8, four-barrel')],'g')
R([('stellantis:la360',1972,210,0,'Monaco / Brougham','360 V8, two-barrel'),('stellantis:rb440',1972,275,0,'Monaco / Brougham','440 V8, four-barrel'),('stellantis:atlas18',1976,150,0,'Monaco','318 V8, two-barrel')],'n')
MN='Monaco / Monaco Brougham / Crestwood'
CZ('s14478',[(0,'stellantis:atlas16','Monaco','225 Super Six, two-barrel'),(1,'stellantis:atlas18',MN,'318 V8, two-barrel'),(2,'stellantis:la360',MN,'360 V8, two-barrel'),(3,'stellantis:la360',MN,'360 V8, four-barrel'),(4,'stellantis:b400',MN,'400 V8, four-barrel')])
yn(1977,1977,'The Monaco name moves to the smaller mid-size B-body. The big car carries on as the Royal Monaco for one more year.')
on(DD+'Polara','Dodge_Polara')
CZ('s12826',[(0,'stellantis:polya','Polara','318 V8, two-barrel'),(4,'stellantis:rb413','Polara','413 V8, four-barrel')])
CZ('s16344',[(4,'stellantis:atlas20','Polara / Polara 500','383 V8, two-barrel'),(5,'stellantis:atlas20','Polara / Polara 500','383 V8, four-barrel'),(6,'stellantis:rb440','Polara / Polara 500','440 V8, four-barrel')])
CZ('s16315',[(0,'stellantis:atlas16','Polara','225 Slant Six'),(1,'stellantis:atlas18','Polara / Polara Custom','318 V8, two-barrel'),(2,'stellantis:la360','Polara / Polara Custom','360 V8, two-barrel'),(3,'stellantis:rb440','Polara / Polara Custom','440 V8, four-barrel')])
on(DD+'Aspen','Dodge_Aspen')
AS='Aspen / Custom / SE'
CZ('s31139',[(0,'stellantis:atlas16',AS,'225 Slant Six, one-barrel'),(1,'stellantis:atlas16',AS,'225 Super Six, two-barrel'),(2,'stellantis:atlas18',AS,'318 V8, two-barrel'),(3,'stellantis:la360',AS,'360 V8, two-barrel'),(4,'stellantis:la360',AS,'360 V8, four-barrel')])
on(DD+'Dart (classic A-body)','Dodge_Dart')
CZ('s32873',[(0,'stellantis:atlas16','Dart / Custom / Swinger','225 Slant Six'),(1,'stellantis:atlas18','Dart / Custom / Swinger / Special Edition','318 V8, two-barrel')])
on(PL+'Fury','Plymouth_Fury')
CZ('s18652',[(0,'stellantis:atlas16','Fury I / Fury II / Fury III','225 Slant Six'),(1,'stellantis:atlas18','Fury I / Fury II / Fury III','318 V8, two-barrel')])
for s_,i_ in (('s24091',(0,1)),('s25986',(1,0)),('s25987',(0,1))):
    CZ(s_,[(i_[0],'stellantis:atlas16','Fury I / Fury II / Fury III','225 Slant Six'),(i_[1],'stellantis:atlas18','Fury I / Fury II / Fury III','318 V8, two-barrel')])
CZ('s29852',[(0,'stellantis:atlas16','Fury / Fury Sport','225 Super Six, two-barrel')])
on(PL+'Valiant','Plymouth_Valiant')
CZ('s28747',[(0,'stellantis:atlas16','Valiant / Custom / Brougham / Scamp','225 Slant Six')])
on(PL+'Duster','Plymouth_Duster')
CZ('s31942',[(0,'stellantis:slant198','Duster','198 Slant Six')])
# ---- AMC
on(AM+'Javelin','AMC_Javelin')
CZ('s13115',[(0,'stellantis:amcsix','Javelin SST','232 inline-six'),(1,'stellantis:amcv8','Javelin SST / AMX','304 V8, two-barrel')])
CZ('s2629',[(0,'stellantis:amcv8','Javelin / AMX','360 V8, two-barrel')])
on(AM+'Gremlin','AMC_Gremlin')
CZ('s25930',[(0,'stellantis:amcsix','Gremlin','232 inline-six'),(1,'stellantis:amcv8','Gremlin','304 V8, two-barrel')])
CZ('s1993',[(0,'stellantis:amcsix','Gremlin','258 inline-six')])
on(AM+'Hornet','AMC_Hornet')
HT='Hornet / Sportabout'
CZ('s30200',[(0,'stellantis:amcsix',HT,'232 inline-six'),(1,'stellantis:amcsix',HT,'258 inline-six'),(2,'stellantis:amcv8',HT,'304 V8, two-barrel')])
on(AM+'Matador','AMC_Matador')
CZ('s16973',[(0,'stellantis:amcsix','Matador','258 inline-six'),(1,'stellantis:amcv8','Matador','304 V8, two-barrel')])
on(AM+'Pacer','AMC_Pacer')
PA='Pacer / X / D/L'
CZ('s12841',[(0,'stellantis:amcsix',PA,'232 inline-six'),(1,'stellantis:amcsix',PA,'258 inline-six')])
on(AM+'Ambassador','AMC_Ambassador')
CZ('s28735',[(0,'stellantis:amcsix','880 / 990','232 inline-six, two-barrel'),(1,'stellantis:amc327','880 / 990','327 V8, two-barrel')])
AB='Ambassador / DPL / SST'
CZ('s31138',[(0,'stellantis:amcsix',AB,'232 inline-six, two-barrel'),(1,'stellantis:amcv8',AB,'304 V8, two-barrel'),(2,'stellantis:amcv8',AB,'390 V8, four-barrel')])
CZ('s14467',[(0,'stellantis:amcsix',AB,'258 inline-six'),(1,'stellantis:amcv8',AB,'304 V8, two-barrel'),(2,'stellantis:amcv8',AB,'360 V8, two-barrel')])
veh(AM+'Spirit','','AMC_Spirit',"AMC's small car of 1979 to 1983, a restyled Gremlin. It came as a short sedan and as a sloping-roof liftback, which was also the base for the last AMX.",
 "Two Spirit AMXs finished first and second in class in the 1979 Nürburgring 24 Hours, the first American team entry there.",[[1979,1979,"First year","Audi-built 2.0 four, AMC sixes and the 304 V8"],[1980,1983,"Later cars","Pontiac 2.5 four or AMC 4.2 six"]])
CZ('s31592',[(0,'stellantis:amcsix','AMX','258 inline-six'),(1,'stellantis:amcv8','AMX','304 V8, two-barrel')])
tr([('DL',1979,1983,'Better trim, with corduroy or sport vinyl bucket seats and a digital clock.'),('Limited',1979,1980,'The top model, with leather. It was dropped for 1981.'),
    ('GT',1979,1983,'A liftback package with blacked-out trim, styled wheels and extra gauges. It was a separate model in 1983.'),('AMX',1979,1980,'The performance liftback, with fiberglass wheel flares and a rear spoiler. The V8 was offered only in 1979.')])
tm([(BS,'Kammback and Liftback',"AMC's names for the two Spirit bodies. The Kammback, or sedan, is the restyled Gremlin, and the Liftback, or coupe, has a gentler sloping rear."),
    (EP,'304 V8 reprieve','1979 was the only year the Spirit could be had with a V8. The fuel-economy rules for 1980 ended it.')])
yn(1979,1979,'First year. The Spirit replaces the Gremlin, and the AMX moves to the Spirit liftback.')
yn(1980,1980,"The 304 V8 and 232 six are dropped, and a 2.5L Pontiac four replaces the Audi one. All AMCs get Ziebart rustproofing.")
yn(1983,1983,'Last year. Only liftbacks with the 4.2L six are sold, as the DL and GT.')
# ================================================================ disagreements
def nd(e,k,y,hp,t): on(k);differ(e,y,hp,t)
for k in('F-100','F-250','F-350'):
    nd('ford:mileage6',F+k,1961,114,"Wikipedia, used here, lists the 223 six at 114 hp. Auto-Data lists it at 135 hp and 200 lb-ft in the F-100, and ConceptCarz lists 137 hp for 1961. The lower figure may be a net rating.")
    nd('ford:mileage6',F+k,1961,132,"Wikipedia, used here, lists the 262 six at 132 hp for 1961 to 1964. Auto-Data lists it at 152 hp and 237 lb-ft, for 1964 only.")
    nd('ford:yblock',F+k,1961,170,"Wikipedia, used here, lists 170 hp for the 292 V8. Auto-Data lists 160 hp, and ConceptCarz lists 186 hp for 1961.")
nd('ford:windsor302',F+'Bronco',1976,138,"ConceptCarz, used here, lists 138 hp for the 1976 Bronco. The Ranger Station's history of the 302 lists 140 hp for 1975 and 1976.")
nd('ford:windsor302',F+'Bronco',1977,130,"ConceptCarz, used here, lists 130 hp for the 1977 Bronco. The Ranger Station's history of the 302 lists 134 hp.")
nd('ford:boss351',F+'Ranchero',1974,148,'ConceptCarz lists the 1974 351 two-barrel at 148 hp in the Ranchero but at 162 hp in the 1974 Torino it is based on.')
nd('ford:boss351',F+'Torino',1974,162,'ConceptCarz lists the 1974 351 two-barrel at 162 hp in the Torino but at 148 hp in the 1974 Ranchero built from it.')
nd('stellantis:atlas18',DD+'D Series',1974,160,"It Still Runs, used here, lists the 1974 318 at 160 hp. Wikipedia lists 150 hp for 1972 to 1977.")
nd('stellantis:la360',DD+'D Series',1974,180,"It Still Runs, used here, lists the 1974 360 at 180 hp. Wikipedia lists 170 hp.")
nd('stellantis:b400',DD+'D Series',1974,200,"It Still Runs, used here, lists the 1974 400 at 200 hp. Wikipedia lists 250 hp for 1972 to 1978.")
nd('stellantis:rb440',DD+'D Series',1974,235,"It Still Runs, used here, lists the 1974 440 at 235 hp. Wikipedia lists 225 hp for 1972 to 1978.")
nd('stellantis:polya',DD+'C Series',1959,205,"ConceptCarz, used here, lists the 1959 D100's 318 V8 at 205 hp. Wikipedia lists 200 hp.")
nd('stellantis:polya',DD+'C Series',1959,200,"Wikipedia, used here, lists the 1959 318 V8 at 200 hp. ConceptCarz lists 205 hp and 290 lb-ft for the D100.")
nd('stellantis:amcv8',JP+'CJ',1972,150,"Jeep Tech, used here, lists the 304 at 150 hp for 1972 to 1978. Wikipedia gives one figure without dates, 125 hp, for the CJ-7.")
nd('stellantis:amcv8',JP+'CJ',1976,125,"Wikipedia gives this 125 hp figure without dates. Jeep Tech lists 150 hp for 1972 to 1978, 130 hp for 1979 and 125 hp for 1980 and 1981.")
nd('stellantis:amc42',JP+'CJ',1980,110,"Jeep Tech, used here, lists the 258 at 110 hp and 195 lb-ft for 1980 and 1981. Wikipedia lists 98 hp and 193 lb-ft from a 1979 sheet.")
nd('stellantis:amcv8',JP+'Gladiator / J-Series',1972,175,"Wikipedia, used here, lists 245 lb-ft for the two-barrel 360. Jeep Tech lists the same 175 hp with 285 lb-ft.")
nd('independents:stude259',ST+'E-Series trucks',1955,180,"Cars.com, used here, gives the 259 V8 in a half-ton 1955 truck as 180 hp. Wikipedia says the 259 went only in the 1.5- and 2-ton trucks, at 156 or 175 hp.")
nd('vw:ihv392',IH+'Travelall',1974,194,"Hooniverse, used here, lists 194 hp and 308 lb-ft. Cars.com lists the same engine in the 1974 Travelette at 193 hp and 305 lb-ft, or 179 hp with a single exhaust.")
nd('ford:v460',LI+'Continental Mark IV',1972,212,'Wikipedia, used here, lists 212 net hp for 1972. ConceptCarz lists 224 hp.')
nd('ford:v460',LI+'Continental',1975,215,'ConceptCarz lists two ratings for the 1975 460, 215 hp and 220 hp, without saying how they differ.')
nd('ford:m335',F+'Thunderbird',1977,149,"Wikipedia, used here, lists 149 hp for the 351M. ConceptCarz lists a 351 V8 at 135 hp and 275 lb-ft for 1977 without saying which 351 it is.")
nd('ford:windsor58',F+'Thunderbird',1977,135,"ConceptCarz, used here, lists a 351 V8 at 135 hp. Wikipedia lists the 351M at 149 hp.")
nd('gm:sbc400',G+'Caprice',1974,150,"ConceptCarz, used here, lists the 1974 400 two-barrel at 150 hp. The other 1974 rating in the atlas for a 400 V8 is 180 hp.")
nd('gm:pontiacv8',PO+'Bonneville',1973,170,"ConceptCarz lists four ratings for the 1973 400 V8: 170 and 185 hp with a two-barrel carburetor, and 200 and 250 hp with a four-barrel. Wikipedia's Catalina article lists 170 and 230 hp.")
nd('stellantis:la360',DD+'Polara',1972,175,"ConceptCarz, used here, lists 175 hp for the 1972 360 V8. Wikipedia's article on the closely related Monaco lists 210 hp.")
nd('stellantis:la360',DD+'Monaco',1972,210,"Wikipedia, used here, lists 210 hp for the 1972 360 V8. ConceptCarz lists 175 hp for it in the closely related Polara.")
nd('stellantis:la360',DD+'Charger',1975,180,"ConceptCarz lists the 1975 360 at 180 hp with two barrels and 200 hp with four. Another rating in the atlas for 1975 is 225 hp.")
FIX+=json.load(open(SV+'sib_ok.json'))
json.dump(FIX,open(SV+'tqfix.json','w'));json.dump(DUP,open(SV+'dup.json','w'))
print('ConceptCarz figures already in the atlas',len(DUP),'torque fills',len(FIX))
