# v236: GMC and International pickups, F-100 1957-60, Task Force V8s, Cadillacs of 1961-92, last sister cars
from core import *
import core
from hlp import tr,tm,T,E as EP,D as DT,N as NH,P as PB,BS,CB
def on(k,wiki=None): core.cur=dict(key=k,kbb='',wiki=W+wiki if wiki else core.ABW.get(k))
def R(L,b='n'):
    for r in L: o(r[0],r[1],r[2],r[3],r[4],r[5],r[8] if len(r)>8 else b,r[6] if len(r)>6 else '',r[7] if len(r)>7 and r[7] else 'w')
G='gm|Chevrolet|';GC='gm|GMC|';CA='gm|Cadillac|';BU='gm|Buick|';F='ford|Ford|';M='ford|Mercury|';PL='stellantis|Plymouth|';DD='stellantis|Dodge|';ST='independents|Studebaker|';IH='vw|International|'
eng('gm','gmcsix','228 to 302 cu in GMC inline-six','228 · 248 · 270 · 302','I6','g',"GMC's own overhead-valve six for light and medium trucks, introduced in 1939. It is a different design from Chevrolet's Stovebolt six.")
eng('gm','gmcbig','308 to 503 cu in GMC heavy-truck six','Group 2 · Group 3','I6','g',"The two larger sizes of GMC's overhead-valve six, used in bigger GMC trucks until the V6 arrived for 1960.")
eng('gm','cad368','368 cu in Cadillac V8','L61 · L62 V8-6-4','V8','g',"The 425 with a smaller bore. The 1981 V8-6-4 version could shut off two or four cylinders to save fuel, but its electronics were troublesome.")
eng('gm','buick252','4.1L / 252 cu in Buick V6','252 four-barrel','V6','g',"An enlarged version of Buick's 3.8L V6, built from 1980 to 1984 as an alternative to a V8.")
eng('vw','ih240','3.9L International 240 inline-six','Silver Diamond 240 · BD-240','I6','g',"The larger light-truck six from International, offered from the L Series onward.")
eng('vw','ihbd','269 / 282 cu in International truck six','Super Blue Diamond · Super Black Diamond','I6','g',"International's overhead-valve sixes for medium-duty trucks.")
eng('vw','ih266','4.4L International 266 V8','SV-266','V8','g',"The smallest of International's own truck V8s.")
eng('vw','ihd301','4.9L International D301 diesel','D301','I6','d',"A naturally aspirated diesel six for light trucks. It was a special order, and only a few hundred were built.")
eng('independents','stude185','164 / 185 cu in Studebaker Champion six','Champion six','I6','g',"The first and last sizes of the Champion's side-valve six. The 170 cu in version came between them.")

# ======== trucks ========
AD='https://www.auto-data.net/en/ford-f-series-f-100-iii-';ADG=AD+'generation-7817'
on(F+'F-100','Ford_F-Series_(third_generation)')
R([('ford:mileage6',(1957,1960),139,207,'F-100','223 six','',AD+'3.6-223-six-139hp-40323'),('ford:yblock',(1957,1958),171,260,'F-100','272 Y-block V8','',AD+'4.5-272-v8-171hp-40325'),('ford:yblock',1958,181,0,'F-100','272 Y-block V8, higher rating','',ADG),
   ('ford:yblock',(1958,1960),186,269,'F-100','292 Y-block V8','',AD+'4.8-292-v8-186hp-40329'),('ford:yblock',(1959,1960),172,270,'F-100 4x4','292 Y-block V8, four-wheel drive','',AD+'4.8-292-v8-172hp-4wd-40332')],'g')

CZ='https://www.conceptcarz.com/z23623/news.aspx'
on(G+'Task Force','Chevrolet_Task_Force')
R([('gm:sbc265',1955,162,257,'3100 / 3600 / 3800','265 V8','','https://www.slashgear.com/1671852/chevrolet-task-force-trucks-trucks-explained-years-made/'),('gm:sbc283',1958,160,270,'Apache','283 V8','','https://www.conceptcarz.com/s23623/chevrolet-apache.aspx')],'g')
yn(1957,1957,'The four-wheel-drive Powr-Pak became a factory option.','https://www.slashgear.com/1671852/chevrolet-task-force-trucks-trucks-explained-years-made/')
yn(1955,1955,'The first Chevrolet pickups with an optional V8.')

I55='https://itstillruns.com/specifications-manufacture-1955-gmc-pickup-7691561.html';OR='https://www.oldride.com/library/1956_gmc_1500.html';S6=W+'GMC_straight-6_engine';V8=W+'GMC_V8_engine'
veh(GC+'New Design','','GMC_New_Design',"GMC's version of the Chevrolet Advance-Design, sold from 1947 to early 1955. It used GMC's own sixes instead of Chevrolet's. The name covered pickups and heavier trucks, including the medium and heavy HC-Series.",
 "Most of the ratings are for larger trucks. The source prints no power for the 228 six in earlier light trucks.",[(1947,1953,'Early trucks',''),(1954,1955,'Restyled','Sold until the new design arrived on March 25, 1955.')])
R([('gm:gmcsix',1955,125,214,'100 / 150 / 250','248 six','',I55),('gm:gmcbig',(1947,1949),122,241,'Larger trucks','308 six','',S6),('gm:gmcbig',(1950,1954),136,245,'Larger trucks','318 six','',S6),('gm:gmcbig',(1947,1949),136,273,'Larger trucks','361 six','',S6),
   ('gm:gmcbig',(1950,1955),127,289,'Larger trucks','360 six','',S6),('gm:gmcbig',(1947,1949),154,385,'Largest trucks','477 six','',S6),('gm:gmcbig',1955,190,350,'Largest trucks','426 six','',S6)],'u')
tr([('100',None,None,'Half-ton.'),('150',None,None,'Three-quarter-ton.'),('250',None,None,'One-ton.'),('HC-Series',None,None,'Medium and heavy trucks with a narrower hood and fenders than the light trucks.')],)
tm([(NH,'HC-Series','The medium and heavy version. It mated the pickup cab with a heavier chassis and air brakes.'),(NH,'Cannonball','A popular nickname for the cab-over HF-Series, taken from a TV series that featured it.'),(NH,'First Series','The early 1955 trucks, which kept the old design until late March.',I55)])
yn(1955,1955,'Two different designs were sold this year. This one ended in March, and the Blue Chip followed.',I55)

veh(GC+'Blue Chip','','Chevrolet_Task_Force',"GMC's version of the Chevrolet Task Force, sold from March 1955 to 1959. Light trucks used GMC's own six or a Pontiac V8 with lower compression. The larger trucks could have an Oldsmobile V8. Blue Chip was short for Blue Chip Money Makers.",
 "No source read so far prints power for the 347 V8 of 1957 or the 336 V8 of 1958 and 1959.",[(1955,1957,'Single headlights',''),(1958,1959,'Four headlights','A smooth-sided Wideside bed replaced the Suburban Pickup.')])
R([('gm:gmcsix',1955,125,214,'100 / 150 / 250','248 six','',I55),('gm:pontiacv8',1955,155,246,'100 / 150 / 250','288 V8, Pontiac-built','Pontiac called the same engine the 287.',I55),('gm:gmcsix',1956,130,0,'100 to 300 series','270 six','',OR),('gm:gmcsix',1956,120,0,'PM150 / PM250','270 six','',OR),
   ('gm:pontiacv8',1956,180,0,'100 to 300 series','316 V8, Pontiac-built','',OR),('gm:rocket303',1956,210,305,'550 / 600 heavy trucks','324 V8, Oldsmobile-built','',V8),('gm:rocket303',(1957,1959),232,355,'Heavy trucks','370 V8, Oldsmobile-built','',V8),
   ('gm:gmcsix',1959,160,268,'Larger trucks','302 six','',S6),('gm:gmcbig',(1957,1959),225,436,'630 / 660 / 720 / 750','503 six','',S6)],'u')
tr([('100',None,None,'Half-ton.'),('150',None,None,'Three-quarter-ton.'),('250',None,None,'One-ton.'),('Suburban Pickup',1955,1958,"GMC's counterpart to the Chevrolet Cameo Carrier, without the trim along the bed."),('Wideside',1958,1959,'The smooth-sided all-steel bed. Chevrolet called it Fleetside.'),('Palomino',1957,1957,'A show truck built for the national car shows, with a 347 Pontiac V8.')])
tm([(NH,'Blue Chip','Short for Blue Chip Money Makers, the GMC name for this design.'),(EP,'GMC 288 and 316',"Pontiac V8s with lower compression. GMC used its own names for them."),(DT,'Hydra-Matic',"GM's automatic transmission, optional on these trucks.")])
yn(1958,1959,'The Pontiac V8 was narrowed to 336 cu in for GMC.',V8)
yn(1955,1955,'The six kept 6-volt electrics for this year only.')

L68='https://itstillruns.com/1968-international-pickup-truck-specifications-7545898.html';OC='https://www.oldcarsweekly.com/car-of-the-week-1950-international-harvester-l110'
veh(IH+'L Series','','International_L_series',"International's first new postwar truck, introduced in fall 1949. The range ran from light pickups to full-size tractor-trailers. It brought the overhead-valve Silver Diamond six and was replaced by the R Series in 1953.",
 "Heavy models from the L-190 up are not listed, because the source prints no power for them.",[(1950,1952,'L Series','')])
R([('vw:ihsd',(1950,1952),100,174,'L-110 / L-120 / L-130 / L-150','Silver Diamond 220 six','Torque is printed as 173.5 lb-ft.',OC),('vw:ih240',(1950,1952),108,192,'LB-140 / L-150 / L-160','Silver Diamond 240 six'),('vw:ihbd',(1950,1952),100,222,'L-170 / L-180','Super Blue Diamond 269 six')],'u')
tr([('L-110',None,None,'The light pickup, with a 115 or 127 in wheelbase.'),('L-120',None,None,'A heavier light truck. A Metro delivery van shared its number.'),('L-130',None,None,'The heaviest light model. It could carry a 9.5 ft bed and dual rear wheels.'),('L-150 to L-180',None,None,'Taller medium-duty trucks with an extra chrome grille bar.')])
tm([(EP,'Silver Diamond','The new overhead-valve six for light trucks.'),(NH,'Loadstar','First used here, for the heaviest-capacity model in each series.'),(NH,'Roadliner','The top tractor truck in each series.'),(NH,'Schoolmaster','The school bus chassis.')])
veh(IH+'R Series','','International_R_series',"The 1953 development of the L Series, with the same cab and a simpler grille. It was the first International with the tractor-shaped IH emblem and the first with factory-built four-wheel drive. The light and medium trucks became the S Series during 1955, while heavy R models continued to 1972.",
 "Only light and medium trucks are listed.",[(1953,1955,'Light and medium trucks','')])
R([('vw:ihsd',(1953,1955),100,0,'R-110 / R-120 / R-130','Silver Diamond 220 six'),('vw:ihsd',(1954,1955),104,0,'R-100','Silver Diamond 220 six, retuned'),('vw:ih240',(1953,1955),108,0,'R-160','Silver Diamond 240 six'),('vw:ihbd',(1953,1955),101,0,'R-170','Super Blue Diamond 269 six'),('vw:ihbd',(1953,1955),130,0,'R-170 / R-180','Super Black Diamond 282 six','Optional in the R-170 and standard in the R-180.')],'u')
tr([('R-100',1954,1955,'A lower-priced pickup, $60 less than the R-110, with its own brakes and suspension tuning.'),('R-110',1953,1955,'The best seller of 1954 and 1955.'),('R-130',1953,1955,'The heaviest light truck, also sold as a chassis cab.'),('R-140 to R-180',1953,1955,'Medium-duty chassis cabs.')])
tm([(NH,'S Series','The 1955 to 1957 successor. It brought four-wheel drive to the light trucks.'),(EP,'Super Black Diamond','The 282 cu in six in the larger medium-duty trucks.'),(DT,'Hydra-Matic',"GM's automatic transmission. International offered a version of it as an option.")])
yn(1954,1954,'The lower-priced R-100 joined the range. Overdrive, an automatic transmission and power steering became options.')
veh(IH+'C Series','','International_C_series',"International's 1961 to 1968 pickup. A new chassis with independent torsion-bar front suspension let the cab sit four inches lower. The Travelette crew cab of 1961 was the first American-made four-door four-wheel-drive production pickup. Later trucks were called the D series and then used numbers such as 1100A.",
 "Ratings are complete for 1968 only. Earlier rows cover the engines the source prints.",[(1961,1962,'C-100 to C-130','Twin headlights side by side.'),(1963,1964,'C-900 to C-1500','Single headlights.'),(1965,1965,'D series',''),(1966,1968,'900A to 1500C','The letter changed every year.')])
R([('vw:ih152',(1964,1966),93,0,'900','152 four'),('vw:ih266',1967,155,0,'908B','266 V8','Printed as 154.8 hp.'),('vw:ihd301',(1963,1968),113,228,'Special order','301 diesel six','Printed as 112.5 hp gross.'),
   ('vw:ih152',1968,93,143,'Light trucks','152 four','',L68),('vw:ih196',1968,111,180,'Light trucks','196 four','',L68),('vw:ihsd',1968,113,194,'Light trucks','220 six','Printed as 112.5 hp and 194.4 lb-ft.',L68),('vw:ih240',1968,141,224,'Light trucks','240 six','Printed as 140.8 hp and 223.5 lb-ft.',L68),('vw:ih266',1968,155,227,'Light trucks','266 V8','',L68)],'g')
tr([('900',1964,1966,'A small, basic half-ton with a 107 in wheelbase and the four-cylinder engine from the Scout.'),('908',1967,1968,'The 900 with a V8, a longer wheelbase and a longer bed.'),('1000C and 1100C',1968,1968,'Half-ton trucks.'),('1200C',1968,1968,'Three-quarter-ton.'),('1300C',1968,1968,'One-ton.'),('Travelette',1961,1968,'The four-door crew cab.')])
tm([(CB,'Travelette',"International's four-door crew cab."),(CB,'Bonus-Load','The straight-sided bed, wider than the standard one.'),(EP,'D301 diesel','A rare special-order diesel. At most a few hundred were built.')])
yn(1967,1967,'The V8 908B was advertised as the lowest priced V-8 pickup truck in the field.');yn(1968,1968,"AMC's 232 six became an option.")
on(IH+'Travelall','International_Harvester_Travelall')
R([('vw:ihsd',(1957,1958),113,0,'A-100 / A-110 / A-120','220 six','The article says output ranged from 113 to 154 hp in these years.'),('vw:ihsd',1968,113,194,'1000C / 1100C / 1200C','220 six','Printed as 112.5 hp and 194.4 lb-ft.',L68),('vw:ih240',1968,141,224,'1000C / 1100C / 1200C','240 six','Printed as 140.8 hp and 223.5 lb-ft.',L68),('vw:ih266',1968,155,227,'1000C / 1100C / 1200C','266 V8','',L68)],'g')
yn(1956,1956,'Four-wheel drive became a factory option.');yn(1957,1957,'A second passenger-side door was added.');yn(1959,1959,'V8 engines, power steering and power brakes became available.');yn(1961,1961,'A new chassis with independent torsion-bar front suspension and a 119 in wheelbase.');yn(1973,1974,"AMC's 401 V8 was offered while International's own V8s were in short supply.");yn(1975,1975,'The final year. Net ratings ran from 141 to 172 hp.')
tr([('Wagonmaster',1973,1974,'A pickup version with a 5 ft bed built into the body, aimed at owners of fifth-wheel trailers.')])
tm([(DT,'Adaptive Braking System','A Bendix anti-lock brake option from late 1971, one of the first on any vehicle.')])

CG='https://blog.consumerguide.com/photo-feature-1953-dodge-b-4-b-116/'
on(DD+'B Series','Dodge_B_series')
R([('stellantis:flatsix',(1951,1952),97,0,'B-3-B','218 flathead six','','https://autorestorer.com/articles/1952_dodge_b_series_series_pickup-1824'),('stellantis:flatsix',1953,100,177,'B-4-B / B-4-C','218 flathead six','',CG)],'g')
tm([(DT,'Truck-O-Matic','A semi-automatic transmission new for 1953, paired with Fluid Drive on half-ton and three-quarter-ton trucks.',CG)])
E7='https://blog.consumerguide.com/photo-feature-1955-studebaker-e7/'
on(ST+'E-Series trucks','Studebaker_E-series_truck')
R([('independents:stude224',1955,160,0,'E7','224 V8, four-barrel','',E7),('independents:stude185',1955,92,0,'E5','Champion six','',E7)],'g')

# ======== Cadillac ========
HT=W+'Cadillac_High_Technology_engine';CV=W+'Cadillac_V8_engine';DV=W+'Cadillac_de_Ville_series';FW=W+'Cadillac_Fleetwood'
C1='472 cu in (7.7L) V8';C5='500 cu in (8.2L) V8';C4='425 cu in (7.0L) V8';a_='Series 60 Special / Series 75';b_='Sixty Special / Brougham / Series 75';c_='Sixty Special Brougham / Series 75';d_='Fleetwood Brougham / Fleetwood Limousine'
on(CA+'Fleetwood','Cadillac_V8_engine')
R([('gm:cad331',(1961,1963),325,430,a_,'390 V8, four-barrel'),('gm:cad429',1964,340,480,a_,'429 cu in (7.0L) V8'),('gm:cad429',(1965,1967),340,480,b_,'429 cu in (7.0L) V8'),('gm:cad472500',(1968,1970),375,525,b_,C1),('gm:cad472500',1971,345,500,c_,C1)],'g')
R([('gm:cad472500',(1972,1973),220,365,c_,C1),('gm:cad472500',1974,205,380,c_,C1),('gm:cad472500',1975,210,380,c_,C5),('gm:cad472500',1976,190,360,c_,C5),('gm:cad425',(1977,1979),180,320,d_,C4+', four-barrel'),('gm:cad425',(1977,1979),195,320,'Fleetwood Brougham',C4+', fuel injection, optional'),
   ('gm:cad368',1980,150,0,d_,'368 cu in (6.0L) V8, four-barrel'),('gm:cad368',1981,145,270,d_,'368 cu in (6.0L) V8-6-4','',DV),('gm:ht41',(1982,1984),135,190,'Fleetwood Brougham','4.1L HT-4100 V8','',HT),('gm:ht41',1985,135,190,'Fleetwood / Fleetwood Brougham','4.1L HT-4100 V8','',HT),('gm:ht41',(1986,1987),135,190,'Fleetwood','4.1L HT-4100 V8','',HT),
   ('gm:ht41',(1988,1989),155,0,'Fleetwood / Fleetwood Sixty Special','4.5L V8','',HT),('gm:ht41',1990,180,245,'Fleetwood / Fleetwood Sixty Special','4.5L V8, port fuel injection','',HT),('gm:ht4900',(1991,1992),200,275,'Fleetwood / Fleetwood Sixty Special','4.9L V8 (L26)','',HT),('gm:lt7d',1985,85,165,'Fleetwood','4.3L diesel V6 (LS2)','',FW)])
SX=W+'Cadillac_Sixty_Special'
tr([('Sixty Special',1965,1970,'The owner-driven Fleetwood sedan on its own 133 in wheelbase. The plain metal-roofed car ended after 1970.',SX),('Brougham',1965,1970,'First an option package with a padded vinyl roof, then a separate model from 1966 with walnut trim, writing tables and foot rests.',SX),('Sixty Special Brougham',1971,1976,'The only Sixty Special from 1971.',SX),("d'Elegance",1973,1976,'A $750 package with pillow-style velour seats and thicker carpet.',SX),('Talisman',1974,1976,'The most exclusive package, with crushed velour or leather and a padded roof. The 1974 car had a full-length console and seated four.',SX),
    ('Fleetwood Brougham',1977,1986,'The rear-wheel-drive sedan that replaced the Sixty Special. It became simply the Brougham for 1987.',W+'Cadillac_Brougham'),('Fleetwood Limousine',1977,1984,'The long car that replaced the Series 75, on a 144.5 in wheelbase.',W+'Cadillac_Series_70'),('Fleetwood Sixty Special',1987,1992,'A front-wheel-drive Fleetwood. The 1987 and 1988 cars were lengthened by the coachbuilder Hess and Eisenhardt.',SX)])
for t in [(BS,'Series 75','The long sedan and limousine. The number returned for 1985 to 1987 on a stretched front-drive car.',W+'Cadillac_Series_70'),(EP,'V8-6-4','A 1981 engine that could shut off two or four cylinders. Limousines kept it through 1984.',HT),(EP,'HT-4100','High Technology, an aluminum 4.1L V8 rushed into production for 1982.',HT)]: term(*t)
for y1,y2,t,s in [(1965,1965,'A new 133 in wheelbase. The Brougham option added $194.',SX),(1971,1971,'A new body, with only the Sixty Special Brougham left beside the Series 75.',SX),(1975,1975,'The 500 V8 replaced the 472, and rectangular headlamps arrived. Fuel injection followed during the year.',SX),(1977,1977,'The cars were downsized and renamed Fleetwood Brougham and Fleetwood Limousine.',FW),(1985,1985,'Fleetwood became a front-wheel-drive car related to the DeVille. The rear-drive Fleetwood Brougham continued beside it.',FW),(1988,1988,'The 4.5L V8 replaced the 4.1L.',FW),(1991,1991,'The 4.9L V8 replaced the 4.5L.',FW)]: yn(y1,y2,t,s)
on(CA+'DeVille','Cadillac_de_Ville_series');V='Coupe de Ville / Sedan de Ville'
R([('gm:cad368',1980,150,0,V,'368 cu in (6.0L) V8'),('gm:cad368',1981,145,270,V,'368 cu in (6.0L) V8-6-4'),('gm:buick252',(1981,1982),125,205,V,'4.1L (252) Buick V6, credit option'),('gm:oldsdiesel',(1980,1984),105,205,V,'5.7L diesel V8 (LF9)'),('gm:ht41',(1982,1985),135,190,V,'4.1L HT-4100 V8','',HT),('gm:ht41',(1986,1987),135,200,V,'4.1L HT-4100 V8'),
   ('gm:ht41',(1988,1989),155,0,V,'4.5L V8'),('gm:ht41',1990,180,245,V,'4.5L V8, port fuel injection','',HT),('gm:lt7d',1985,85,165,V,'4.3L diesel V6 (LS2)','',FW)])
tr([('Touring Sedan and Touring Coupe',1986,1988,'A $2,880 package with a rear spoiler, fog lamps, leather and a performance enhancement package.'),('Touring Sedan',1991,1992,'A limited edition with larger forged wheels, quicker steering and a tan leather interior. The first 1,500 went on sale in April 1991.')])
yn(1981,1981,'The V8-6-4 could shut off two or four cylinders.');yn(1982,1982,'An aluminum 4.1L V8 replaced the V8-6-4.');yn(1985,1985,'The DeVille became front-wheel drive.');yn(1988,1988,'A 155 hp 4.5L V8 replaced the 4.1L.');yn(1990,1990,'Port fuel injection added 25 hp.')
for k,last in (('Eldorado',1993),('Seville',1991)):
    on(CA+k,'Cadillac_High_Technology_engine')
    R([('gm:cad368',1980,145,270,k,'368 cu in (6.0L) V8, fuel injection'+(', optional' if k=='Seville' else ''),'',CV),('gm:ht41',(1982,1987),135,190,k,'4.1L HT-4100 V8'),('gm:ht41',(1988,1989),155,0,k,'4.5L V8'),('gm:ht41',1990,180,245,k,'4.5L V8, port fuel injection'),('gm:ht4900',(1991,last),200,275,k,'4.9L V8 (L26)')])
veh(CA+'Brougham','','Cadillac_Brougham',"Cadillac's traditional rear-wheel-drive sedan, sold from 1987 to 1992. It was the former Fleetwood Brougham with a shorter name, because Fleetwood now meant a front-wheel-drive car. The new Fleetwood replaced it for 1993.",
 "The source prints no torque.",[(1987,1989,'Early cars',''),(1990,1992,'Facelift','Composite headlamps, flush bumper moldings and a digital instrument cluster.')])
R([('gm:olds307',(1987,1990),140,0,'Brougham','5.0L (307) V8 (LV2)'),('gm:l05',1990,175,0,'Brougham','5.7L (350) V8, optional'),('gm:l03',(1991,1992),170,0,'Brougham','5.0L (305) V8'),('gm:l05',(1991,1992),185,0,'Brougham','5.7L (350) V8, optional')])
tr([("d'Elegance",1987,1992,'An option package with button-tufted seats and rear reading lamps.')])
tm([(BS,'Premier Formal Vinyl Roof','A $1,095 padded roof for 1988 and 1989 that also covered the rear window surround. A variation became standard for 1990.'),(PB,"d'Elegance",'A luxury interior package that began on the 1970s Fleetwood.')])
yn(1990,1990,'A facelift, and an optional Chevrolet 350 V8.');yn(1991,1991,'A fuel-injected Chevrolet V8 replaced the Oldsmobile 307.')

# ======== other cars ========
CM='https://www.conceptcarz.com/s10223/mercury-monarch.aspx'
veh(M+'Monarch','','Mercury_Monarch',"Mercury's version of the Ford Granada, sold from 1975 to 1980. It was planned as the new Comet and marketed as a compact luxury car. Ford built 575,567. The Lincoln Versailles was developed from its top model.",
 "Ratings are listed for 1977 only.",[(1975,1977,'Early cars','Round headlamps.'),(1978,1980,'Facelift','Rectangular headlamps.')])
R([('ford:thrift6',1977,96,151,'Monarch / Ghia','200 six','',CM),('ford:thrift6',1977,98,182,'Monarch / Ghia','250 six','',CM),('ford:windsor302',1977,122,237,'Monarch / Ghia','302 V8','',CM),('ford:windsor58',1977,135,275,'Monarch / Ghia','351 Windsor V8','',CM),('ford:windsor58',1977,161,285,'Monarch / Ghia','351 Windsor V8, higher rating','',CM)])
tr([('Ghia',1975,1980,'The better-equipped trim beside the base car.'),('Grand Monarch Ghia',1975,1976,'The top car, with four-wheel disc brakes, leather, an LCD clock and cast-aluminum wheels.'),('S',1977,1977,'The Sports Coupe.'),('ESS',1978,1979,'European Sports Sedan, with blacked-out trim.')])
tm([(PB,'ESS','European Sports Sedan.'),(DT,'Central hydraulic system','Fluid power for the brakes of the Grand Monarch Ghia. The regular Monarch did not have it.')])
yn(1977,1977,'The Grand Monarch Ghia became the Lincoln Versailles.');yn(1978,1978,'A facelift with rectangular headlamps.')

veh(PL+'Caravelle','','Plymouth_Caravelle',"Plymouth's mid-size car. In Canada the name was used from 1978, first on a twin of the Dodge Diplomat. A front-wheel-drive Caravelle, related to the Dodge 600, followed for 1983 in Canada and 1985 in the United States. The Acclaim replaced it for 1989.",
 "Ratings cover the front-wheel-drive car. Those for 1983 and 1984 are Canadian, because the American car began in 1985.",[(1978,1982,'First generation','Canada only, on the rear-drive M platform.'),(1983,1988,'Second generation','Front-wheel drive. The older car continued in Canada as the Caravelle Salon.')])
K_='Caravelle';R([('stellantis:k22',(1983,1984),97,117,K_,'2.2L four'),('stellantis:k22',(1984,1985),99,121,K_,'2.2L four, fuel injection'),('stellantis:k22',(1986,1987),97,122,K_,'2.2L four, fuel injection'),('stellantis:k22',1988,93,122,K_,'2.2L four, fuel injection'),('stellantis:k22',1984,142,160,K_,'2.2L turbo four'),('stellantis:k22',(1985,1988),146,168,K_,'2.2L turbo four'),
   ('stellantis:k25',(1986,1987),101,136,K_,'2.5L four, fuel injection'),('stellantis:k25',1988,96,133,K_,'2.5L four, fuel injection'),('stellantis:mit26',1983,95,138,K_,'2.6L Mitsubishi four'),('stellantis:mit26',(1984,1985),105,142,K_,'2.6L Mitsubishi four'),('stellantis:mit26',1985,101,140,K_,'2.6L Mitsubishi four, lower rating')])
tr([('SE',1985,1988,'The only American trim in 1985, with power windows and locks, cruise control and air conditioning.'),('Base',1986,1988,'A lower-priced model below the SE.'),('Caravelle Salon',1983,1989,'The Canadian name for the older rear-wheel-drive car.')])
tm([(NH,'E platform','A longer mid-size version of the K-car platform, shared with the Dodge 600 and Chrysler E-Class.'),(NH,'M platform','The rear-wheel-drive design of the first Canadian Caravelle and the Dodge Diplomat.')])
yn(1985,1985,'The Caravelle came to the United States as an SE sedan.');yn(1986,1986,'A facelift, and a base model below the SE.')

TT='https://www.thetruthaboutcars.com/2016/03/junkyard-find-1986-buick-somerset-custom/';ID=W+'Iron_Duke_engine'
veh(BU+'Somerset','','Buick_Somerset',"Buick's small personal luxury coupe, sold from 1985 to 1987. It shared GM's N-body platform with the Pontiac Grand Am and Oldsmobile Calais. The first cars were called Somerset Regal, after a trim package on the Regal.",
 None,[(1985,1987,'N-body','')])
R([('gm:ironduke',1987,98,0,'Custom / Limited','2.5L Tech IV four','',ID),('gm:ln7',(1985,1987),125,150,'Custom / Limited','3.0L Buick V6 (LN7), optional','',W+'Buick_V6_engine')])
for t in [('Custom',None,None,'The standard car, with cloth seats.',TT),('Limited',None,None,'The better trim, with velour seats.',TT)]: trim(*t)
term(NH,'N-body',"GM's compact front-drive platform, shared with the Pontiac Grand Am and Oldsmobile Calais.",TT);term(EP,'Tech IV',"Pontiac's 2.5L four with throttle-body fuel injection.",ID)
yn(1987,1987,'A new cylinder head, manifold and injection raised the four to 98 hp.',ID)

veh(ST+'Champion','','Studebaker_Champion',"Studebaker's lower-priced car, sold from 1939 to 1958. It was a clean-sheet design kept as light as possible, with styling by Raymond Loewy's studio. The Lark replaced it for 1959.",
 "Power is listed where the source prints it, so 1940 to 1946 are missing.",[(1939,1941,'First generation',''),(1942,1946,'Second generation','Called Skyway Champion in 1946.'),(1947,1952,'Third generation','One of the first all-new cars after the war.'),(1953,1956,'Fourth generation','The low Loewy coupes.'),(1957,1958,'Fifth generation','')])
R([('independents:stude185',1939,78,0,'Champion','164 six'),('independents:stude170',(1947,1949),80,0,'Champion','170 flathead six'),('independents:stude170',(1950,1954),85,0,'Champion','170 flathead six'),('independents:stude185',(1955,1958),101,0,'Champion','185 flathead six'),('independents:stude289',(1957,1958),210,0,'Champion','289 V8, optional')],'g')
tr([('Skyway Champion',1946,1946,'The only car Studebaker sold in 1946, built in small numbers.'),('Starlight',1947,1954,'The coupe with a wraparound rear window, named in 1949. From 1953 it was the coupe with a center pillar.'),('Starliner',1953,1954,'The hardtop coupe without a center pillar.'),('Conestoga',1954,1954,'A new two-door station wagon.'),('Champion Scotsman',1957,1957,'A stripped-down car for the low-price field, soon renamed Studebaker Scotsman.')])
tm([(BS,'Starlight','The coupe whose rear window wrapped around the cabin.'),(BS,'Loewy Coupe',"The low 1953 two-door from Raymond Loewy's studio.")])
yn(1950,1950,'The spinner grille arrived, along with an automatic transmission.');yn(1955,1955,'A larger 101 hp six and a wraparound windshield.')
