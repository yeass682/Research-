# v242: Jobs 11, 12 and 13 (truck trims and year changes, car torque, cars with missing years), with every quote and figure re-read on its page
import json
from core import *
import core
from hlp import tr,tm,T,E as EP,D as DT,N as NH,P as PB,BS,CB,C
SV='/tmp/claude-0/s/476234644542/scratchpad/v242/'
def on(k,wiki=None): core.cur=dict(key=k,kbb='',wiki=W+wiki if wiki else core.ABW.get(k))
BASE=json.load(open(SV+'base_pw.json'));FIX=[]
def have(k,e,a,b,hp,tq=0): return [r for r in BASE if r[0]==k and r[1]==e and r[4]==hp and r[2]<=b and r[3]>=a and not(r[5] and tq and r[5]!=tq)]
def R(L,b='n',site=None):
    for r in L:
        a,z=(r[1],r[1]) if isinstance(r[1],int) else r[1]
        if not(len(r)>9 and r[9]): assert not have(core.cur['key'],r[0],a,z,r[2],r[3]),(core.cur['key'],r[:4])
        o(r[0],r[1],r[2],r[3],r[4],r[5],r[8] if len(r)>8 and r[8] else b,r[6] if len(r)>6 else '',r[7] if len(r)>7 and r[7] else 'w')
        if site:
            n=core.ROWS[r[0]][-1][7];n['note']=n['note'].replace('(v242). '+core.cur['key'].split('|')[2]+' article','(v242). '+site) if 'article:' in n['note'] else n['note'];n['note']=__import__('re').sub(r"Wikipedia's [^:]*? article:",site+':',n['note'])
def fill(e,y1,hp,tq,url,site): FIX.append([e,core.cur['key'],y1,hp,tq,'u'+url,site])
def Y(L,src='w'):
    for q in L: yn(q[0],q[1] if len(q)>2 and isinstance(q[1],int) else q[0],q[-1] if not str(q[-1]).startswith('http') else q[-2],q[-1] if str(q[-1]).startswith('http') else src)
X='https://xr793.com/wp-content/uploads/';OD='https://over-drive-magazine.com/wp-content/uploads/';CS='https://carsandracingstuff.com/library/a/'
A70,A71,A72=X+'2019/02/1970-AMC-Full-Line.pdf',CS+'amc003.pdf',CS+'amc004.pdf'
M64,M66,M71=X+'2016/11/1964-Mercury.pdf',X+'2025/06/1966-Mercury-Mercury-Comet.pdf',X+'2018/08/1971-Mercury-Full-Line-Prestige-Rev.pdf'
O66,V66,D69,C92=OD+'2023/12/1966-Olds-Brochure-Large-1-26C.pdf',X+'2018/11/1966-Plymouth-Valiant.pdf',OD+'2024/12/1969-Dodge-Combined-Brochure-1-20C.pdf',X+'2019/06/1992-Chevrolet-Trucks-R.pdf'
CI='https://news.classicindustries.com/1960-1972-chevy-truck-history?hs_amp=true';CG='https://news.classicindustries.com/chevy-truck-generations'
STD='https://www.steeda.com/fox-body-horsepower-torque';MS='https://www.mustangspecs.com/'
TQDEL=[]
CK1,CK2,CK3,CK4=[W+'Chevrolet_C/K_(%s_generation)'%g for g in('first','second','third','fourth')]
# ================================================================ CHEVROLET AND GMC C/K
CHV,GMC='gm|Chevrolet|C/K (1960–91)','gm|GMC|C/K (1960–91)'
BOTH=[(1960,'New truck line with independent front suspension on two-wheel-drive models, in place of the solid beam axle. C means two-wheel drive and K means four-wheel drive.',CK1),
 (1963,'Coil springs replace the torsion bars in front. New 230 and 292 cu in sixes arrive for Chevrolet, along with a new grille.',CK1),
 (1964,'The cab is redesigned with a flatter windshield.',CK1),
 (1967,'Redesigned from the ground up, with trim closer to a passenger car. Chevrolet called it the Action Line.',CK2),
 (1973,'Redesigned again as the Rounded Line. The first four-door crew cab and the first dual-rear-wheel "Big Dooley" pickup arrive.',CK3),
 (1977,'New one-ton K30 with four-wheel drive. The 305 V8 becomes available in half-ton two-wheel-drive trucks.',CK3),
 (1978,"The 350 Oldsmobile diesel is the first diesel in a light-duty pickup from a major US maker.",CK3),
 (1980,'Full-time four-wheel drive is gone, so every 4x4 has a part-time system. The 454 V8 is dropped from trucks rated under 8,501 lb.',CK3),
 (1981,'Mid-life redesign that makes the trucks nearly 300 lb lighter. The new NP208 transfer case can be shifted into four-wheel drive on the move.',CK3),
 (1982,'The 6.2L diesel V8 replaces the 350 diesel.',CK3),
 (1985,'The 4.3L V6 replaces the 250 inline-six.',CK3),
 (1987,'Renamed: two-wheel-drive trucks become R and four-wheel-drive ones V, to free the C/K name for the next truck. Gasoline engines get throttle-body fuel injection.',CK3),
 (1989,'Last facelift of the square-body trucks.',CK3),
 (1991,'Last year, after 18 years of the same basic truck.',CK3)]
on(CHV,'Chevrolet_C/K_(third_generation)')
Y(BOTH)
Y([(1961,'The lower grille bar is smooth and carries the CHEVROLET letters.',CI),(1962,'New hood without the large oval air intakes, single headlights, and turn signals as standard.',CI),
 (1965,'A 220 hp 327 V8 joins the option list. Air conditioning is offered.',CK1),(1966,'The 155 hp 250 six replaces the 230. The Turbo-Hydramatic automatic appears for the first time, and this is the last year of the body.',CI),
 (1968,'The 307 V8 replaces the 283 and the 396 big-block arrives. A gold-and-white package marks 50 years of Chevrolet trucks.',CI),
 (1969,'New grille, foot-operated parking brake and the first 350 V8.',CI),(1971,'New front end and front disc brakes. The base truck takes the Custom name, the CST becomes the Cheyenne, and the Cheyenne Super joins during the year.',CK2),
 (1972,'Last year of the Action Line. Molded door panels, and the mirror is glued to the windshield.',CI),
 (1975,'Scottsdale and Silverado are new trims. Trucks rated under 6,000 lb get catalytic converters, and four-wheel-drive trucks can have the 400 V8.',CK3),
 (1976,'A voltmeter replaces the ammeter. The Big 10 is a half-ton with a higher weight rating.',CK3),
 (1984,'The two-headlight front returns on the base trucks.',CK3)])
tr([('Apache',1960,1961,'Name for the light-duty 10 to 40 series trucks. Viking and Spartan were the bigger ones.',CK1),('50th Anniversary package',1968,1968,'White, gold and white paint for the 50th year of Chevrolet trucks.',CK2)])
on(GMC,'Chevrolet_C/K_(third_generation)')
Y(BOTH)
Y([(1970,'GMC drops its own V6 engines from light-duty trucks.',CK2),(1971,'New front end and front disc brakes.',CK2),(1972,'Last year of this body. Sierra and Sierra Grande become separate trims.',CK2),(1975,'All of the trims now use the Sierra name.',CK3)])
# ---------------------------------------------------------------- GMT400
c4='Chevrolet_C/K_(fourth_generation)'
CGU='https://consumerguide.com/used/1990-98-chevrolet-ck-pickup/';DOR='https://shoppress.dormanproducts.com/chevrolet-454-ss-muscle-truck/'
CREW='The regular C/K crew cab arrives, as a 3500 only. Until 1991 the crew cab was still the older square-body truck.'
G4=[(1994,'New grille, a center high-mounted brake light and side guard beams in the doors.',CGU),
    (1998,'Driver and passenger airbags are standard, with a new steering wheel.')]
T4=lambda sc:[('Cheyenne',1988,1998,'The base trim, in place of the older Custom Deluxe. Two sealed-beam headlights; most went to fleets and work use.'),
    ('Scottsdale',1988,sc,"The middle trim: more interior trim, cloth seats with a bucket-seat option, and four headlights. Wikipedia says it was dropped for 1992, but Chevrolet's 1992 brochure still lists it."),
    ('Silverado',1988,1998,'The top trim, with the most chrome outside and full carpet inside.')]
on('gm|Chevrolet|C/K 1500',c4)
tr(T4(1992));tr([('W/T 1500',1990,1998,'The work truck: black plastic grille, steel wheels and the 4.3L V6. At first it had no air conditioning, radio choice or carpet.'),
    ('454 SS',1990,1993,'Half-ton regular cab with the 454 V8, a sport suspension and high-back cloth bucket seats. Black only at first; white and red joined for 1992. 230 hp for 1990, then 255 hp.',DOR),
    ('Sport Equipment Package',1989,1997,'Body-color bumpers, black grille and "Sport" decals on a 6½-foot bed. It moved to the Sportside bed for 1993.'),
    ('Z71 Off-Road Chassis Package',1989,1999,'For the K1500: skid plates and Bilstein shocks.')])
Y([(1989,'Short-bed extended cab, the Z71 off-road package and the Sport Equipment Package are new.'),(1990,'Upper trims get composite headlights. The W/T 1500 work truck and the 454 SS arrive.'),
   (1991,'Analog gauges with an optional tachometer. The 454 SS goes from 230 to 255 hp and gets a 4.10 axle.'),
   (1992,'Fresh interiors, and the four-speed manual is gone.',CGU),(1993,'The electronic 4L60-E automatic arrives. Last year of the 454 SS.'),(1995,'New interior, four-wheel antilock brakes and a leather option.')]+G4)
yn(1992,1992,"Towing: Chevrolet's 1992 buyer's guide lists 7,500 lb for a short regular cab or a Sportside, and 10,000 lb for a long regular cab or a Fleetside extended cab. These are the highest figures for each body, not for every engine.",C92)
tm([(BS,'Fleetside and Sportside','Fleetside is the smooth-sided bed. Sportside has separate rear fenders and a step in front of the wheels.',C92),(NH,'GMT400',"GM's code for the 1988 to 2000 C/K trucks. They were sold beside the older square-body R/V trucks at first."),
    (NH,'C and K','C means two-wheel drive and K means four-wheel drive. The number is the size: 1500 half-ton, 2500 three-quarter-ton, 3500 one-ton.'),(PB,'Z71','An off-road chassis package for K1500 pickups, first offered for 1989, with skid plates and Bilstein shocks.')])
on('gm|Chevrolet|C/K 2500',c4)
tr(T4(1992))
Y([(1991,'The 4L80-E electronic automatic arrives for the heavier trucks.'),(1992,'The 6.5L turbodiesel joins the 2500 and 3500. Wikipedia lists 180 hp; Consumer Guide says 190 hp.',CGU),(1994,'The 6.5L diesel reaches trucks with lower weight ratings.'),(1999,'A short-bed crew cab joins the 2500.')]+G4[:1])
yn(1992,1992,"Towing: Chevrolet's 1992 buyer's guide lists up to 10,000 lb for a long regular cab or a Fleetside extended cab, the highest figure for each body.",C92)
tm([(NH,'C and K','C means two-wheel drive and K means four-wheel drive. The number is the size: 2500 is the three-quarter-ton.'),(NH,'GMT400',"GM's code for the 1988 to 2000 C/K trucks."),(EP,'6.5 turbodiesel','A turbocharged 6.5L V8 diesel, first offered for 1992 in trucks rated over 8,500 lb.')])
on('gm|Chevrolet|C/K 3500',c4)
tr([(a,b,c,d+(' The 1992 crew cab came as a Cheyenne or Silverado only.' if a=='Scottsdale' else '')) for a,b,c,d in T4(1992)]);tr([('C3500HD',1991,2002,'A chassis cab with a higher weight rating, first sold for 1991. It outlived the pickups by two years.')])
Y([(1991,'The heavier C3500HD chassis cab arrives, along with the 4L80-E automatic.'),(1992,CREW),(1994,G4[0][1],CGU),(1999,'A short-bed crew cab is added.')])
yn(1992,1992,"Towing: Chevrolet's 1992 buyer's guide lists 13,000 lb for the crew cab, the highest figure in the C/K line, with a payload of up to 4,452 lb.",C92)
tm([(NH,'C and K','C means two-wheel drive and K means four-wheel drive. The number is the size: 3500 is the one-ton.'),(CB,'Crew cab','Four full doors. In this body it was a 3500 only from 1992 until short-bed versions arrived for 1999.'),(NH,'C3500HD','A heavier chassis cab for bodies such as wreckers and dump beds. It is not the same truck as the 3500 pickup.')])
for k,sz in(('Sierra 1500 (C/K)','1500'),('Sierra 2500 (C/K)','2500'),('Sierra 3500 (C/K)','3500')):
    on('gm|GMC|'+k,c4)
    tr([('SL',None,None,"The base trim, GMC's match for the Chevrolet Cheyenne."),('SLX',1988,1991,"The middle trim, GMC's match for the Scottsdale. Dropped for 1992."),('SLE',None,None,"GMC's match for the Silverado.")])
    yn(1988,1988,'New GMT400 body, sold beside the older square-body trucks at first. The trims are SL, SLX and SLE.');yn(1995,1995,'New interior, a driver airbag and four-wheel antilock brakes.')
    if sz=='1500': yn(1989,1989,'A short-bed extended cab joins the range.');yn(1993,1993,'The electronic 4L60-E automatic arrives.')
    if sz!='1500': yn(1991,1991,'The 4L80-E electronic automatic arrives for the heavier trucks.')
    if sz=='3500': yn(1992,1992,'The crew cab moves to this body, as a 3500 only.')
    if sz=='2500': yn(1992,1992,'The 6.5L turbodiesel arrives for trucks rated over 8,500 lb.')
    tm([(NH,'Sierra and C/K','The same truck as the Chevrolet C/K, with a GMC grille and trim names. C means two-wheel drive and K means four-wheel drive.')])
on('gm|Chevrolet|S-10','Chevrolet_S-10')
Y([(1983,'The extended "Maxi-Cab" and Insta-Trac four-wheel drive arrive, with a 2.0L four and a 2.2L diesel as new engine choices.'),(1994,'Redesigned from the ground up.')])
# ================================================================ FORD F-SERIES
g=lambda n:W+'Ford_F-Series_(%s_generation)'%n
f4,f5,f6,f7,f8,f9=[g(n) for n in('fourth','fifth','sixth','seventh','eighth','ninth')]
F=lambda m:on('ford|Ford|'+m,'Ford_F-Series_(sixth_generation)')
for m in('F-100','F-150','F-250','F-350'):
    F(m);old=m!='F-150';hd=m in('F-250','F-350')
    if m in('F-100','F-250'): Y([(1963,'The one-piece cab and bed is dropped during the year. A separate Styleside bed takes its place.',f4)])
    if old:
        Y([(1968,'Factory air conditioning for the first time, and side markers. New 360 and 390 V8s.',f5),(1970,'New grille with turn signals that wrap around the corners. The trims are now Custom, Sport Custom and Ranger, with the new Ranger XLT on top.',f5),
           (1973,'New generation.'+(' The regular-cab F-350 can have the wide Styleside bed for the first time.' if m=='F-350' else '')),
           (1974,'The SuperCab extended cab arrives.' if m!='F-350' else 'The SuperCab extended cab joins the F-Series, along with an Explorer package.')])
    if m=='F-150': Y([(1975,'First year. A heavier-rated half-ton, sold beside the F-100.')])
    if m=='F-250': Y([(1976,'Four-wheel-drive trucks get front disc brakes.')])
    Y([(1977,'The 351M and 400 V8s replace the 360 and 390.'),(1978,'One-piece grille, and rectangular headlights on the upper trims. The Ranger Lariat trim and a four-wheel-drive SuperCab are new.'),
       (1979,'Every truck now has rectangular headlights.'+(' The F-350 can have four-wheel drive for the first time.' if m=='F-350' else '')),
       (1980,'The first complete redesign since 1965.',f7)])
    if m=='F-100': Y([(1981,'A 115 hp 4.2L V8 becomes the smallest V8.',f7),(1982,'A 3.8L V6 with 110 hp becomes the standard engine.',f7),(1983,'Last year of the F-100. The F-150 becomes the lightest F-Series.',f7)])
    if hd: Y([(1983,'The 6.9L diesel V8 arrives.'+(' The crew cab returns.' if m=='F-350' else ''),f7)])
    if m=='F-350': Y([(1985,'The crew cab can have dual rear wheels. A Dana 60 solid front axle arrives for four-wheel drive during the year.',f7)])
    if m=='F-150': Y([(1985,'The 5.0L V8 gets electronic fuel injection.',f7)])
    if old and m=='F-100': continue
    Y([(1987,'Rounder front end. The 4.9L six gets fuel injection.',f8),
       (1988,'The 5.8L V8 gets fuel injection'+(', as does the 7.5L. The diesel grows from 6.9L to 7.3L.' if hd else '.')+' A five-speed manual is new.',f8),
       (1992,'The hood, front fenders and grille are rounded off.'+(' The Flareside bed returns.' if m=='F-150' else ''),f9),(1993,'The Custom trim is dropped, so the XL is the base truck.',f9)])
    if m!='F-350': Y([(1994,'A driver airbag is added'+(' to the light-duty F-250.' if m=='F-250' else '.')+(' The Power Stroke turbodiesel replaces the older diesel during the year.' if hd else ''),f9)])
    else: Y([(1994,'The Power Stroke turbodiesel replaces the older diesel during the year.',f9)])
    if m=='F-250': Y([(1996,'The F-250 HD SuperCab and crew cab can have the short bed.',f9)])
SDW='Ford_Super_Duty'
for m in('F-350','F-450','F-550'):
    on('ford|Ford|'+m+' Chassis Cab',SDW)
    if m!='F-350': Y([(2005,'Four-wheel-drive trucks get coil springs in front in place of leaf springs, and the stronger Dana Super 60 front axle.')])
    Y([(2011,'New bodywork, shared with the Super Duty pickups.')])
on('ford|Ford|F-650 / F-750','Ford_F-Series_(medium_duty_truck)')
Y([(2000,'New F-650 and F-750, sold as part of the Super Duty range.'),(2004,'New three-slot grille. The 6.0L Power Stroke replaces the 7.3L.'),(2007,'The Cummins diesel grows to 6.7L, with ten horsepower and torque ratings to choose from.'),
   (2010,'Caterpillar engines are gone, leaving only Cummins diesels.'),(2012,'New interior, and gasoline and propane engines join the diesels.')])
# ================================================================ DODGE, JEEP, INTERNATIONAL
on('stellantis|Dodge|D Series','Dodge_D_series')
Y([(1963,'A four-door crew cab, the first from one of the Big Three.'),(1965,'New single-headlight front in the spring, and the LA-series V8s arrive.'),(1967,'The 383 V8 becomes available.'),(1968,'New grille.'),(1970,'New four-section grille, and three Adventurer packages.'),
   (1972,'Redesigned, with independent front suspension on two-wheel-drive trucks.'),(1973,'The Club Cab arrives, with room behind the seat. Two-wheel-drive trucks get front disc brakes.'),(1974,'The D300 can have dual rear wheels, sold as Dyna-Trac. The 440 V8 is a new option and electronic ignition becomes standard.'),
   (1975,'New instrument panel and side moldings. Four-wheel-drive trucks get front disc brakes and softer springs.'),(1977,'Facelift. The heavier-rated D150 half-ton arrives during the year.'),(1978,'A tilt steering wheel and a factory hitch are new options, and a Mitsubishi diesel is offered.'),(1979,'New hood and grille. Higher trims get four rectangular headlights.'),(1980,'Black grille openings. The three-speed manual is dropped.')])
on('stellantis|Dodge|Ramcharger','Dodge_Ramcharger')
Y([(1986,'New crosshair grille.'),(1988,'The 318 V8 gets throttle-body fuel injection, and the clutch becomes hydraulic.'),(1989,'The 360 V8 gets throttle-body fuel injection.'),(1991,'New grille, and a four-speed automatic.'),(1992,'The 318 Magnum V8 is standard and a five-speed manual arrives.'),(1993,'Last year in the US.')])
on('stellantis|Jeep|CJ','Jeep_CJ')
Y([(1976,'The CJ-7 arrives, and the CJ-5 gets a modified body and a mostly boxed frame.'),(1977,'The frame is now fully boxed. Power front disc brakes and air conditioning become options.'),(1979,'The 258 six is standard.'),(1980,"GM's 2.5L Iron Duke four becomes the standard engine in the CJ-5."),(1986,'Last year, before the Wrangler took over.')])
on('vw|International|Scout','International_Harvester_Scout')
Y([(1961,'First year, as the Scout 80, with a removable hardtop.'),(1966,'The Scout 800 has INTERNATIONAL across the grille. A 196 four is offered from August.'),(1970,'The Scout 800B, built from August 1970 to March 1971.'),(1971,'The larger Scout II goes into production in April.'),(1976,'Two longer models join: the Terra pickup and the Traveler with a longer body.')])
on('ford|Ford|Bronco II','Ford_Bronco_II')
Y([(1984,'First year, with a 115 hp 2.8L V6 and four-wheel drive only.'),(1986,'Rear-wheel drive becomes the standard layout. A 140 hp 2.9L V6 replaces the 2.8L, and a turbodiesel is offered for two years.'),(1989,'New front end, dashboard and gauges.'),(1990,'Last year. The front axle was changed to a Dana 35 during late 1989.')])
# ================================================================ CARS: AMC
S6,V8='stellantis:amcsix','stellantis:amcv8'
s70,s71,s72=["AMC's %d brochure"%y for y in(1970,1971,1972)]
A='stellantis|AMC|'
def an(k): on(A+k,'AMC_'+k)
an('Hornet')
fill(S6,1971,135,210,A71,s71)
R([(S6,1971,150,240,'Base / SST / Sportabout','258 inline-six','',A71,'g'),(V8,1971,210,300,'SST / Sportabout','304 V8','Automatic only.',A71,'g'),
   (S6,1972,100,185,'SST / Sportabout','232 inline-six','',A72,'n'),(S6,1972,110,195,'SST / Sportabout','258 inline-six','',A72,'n'),(V8,1972,150,245,'SST / Sportabout','304 V8','',A72,'n'),(V8,1972,175,285,'SST / Sportabout','360 V8, two-barrel','Automatic only.',A72,'n')],site="AMC's brochure")
tr([('Rallye',1972,1972,'Stripes, bucket seats, floor-shift three-speed manual, handling package, front disc brakes and quicker steering.')])
Y([(1971,'The four-door Sportabout and the V8-powered SC/360 arrive.'),(1972,'The base models are dropped, so every Hornet is an SST. AMC introduces its Buyer Protection Plan.'),(1973,"A hatchback joins the line, with a Levi's denim interior as an option."),(1974,'The front bumper loses its vinyl rub strip.')])
an('Gremlin');fill(S6,1971,135,210,A71,s71);fill(S6,1971,150,240,A71,s71);fill(S6,1972,100,185,A72,s72);fill(S6,1972,110,195,A72,s72)
an('Matador')
R([(S6,1971,135,210,'Matador','232 inline-six','',A71,'g'),(S6,1971,150,240,'Matador','258 inline-six','',A71,'g'),(V8,1971,210,300,'Matador','304 V8','',A71,'g'),(V8,1971,245,365,'Matador','360 V8, two-barrel','',A71,'g'),(V8,1971,285,0,'Matador','360 V8, four-barrel',"The torque figure in AMC's brochure is a misprint (330 at 5,000 rpm), so none is shown.",A71,'g'),(V8,1971,330,430,'Matador','401 V8, four-barrel','',A71,'g'),
   (S6,1972,100,185,'Sedan / hardtop','232 inline-six','',A72,'n')],site="AMC's brochure")
fill(S6,1972,110,195,A72,s72);fill(V8,1972,175,285,A72,s72);fill(V8,1972,195,295,A72,s72);fill(V8,1972,220,315,A72,s72);fill(V8,1972,255,345,A72,s72)
Y([(1971,'First year of the Matador name, on the former Rebel. The wheelbase grows by four inches.'),(1972,'Simpler grille and nine-section taillights.'),(1974,'New generation. The two-door becomes a fastback coupe with its own body.')])
an('Ambassador')
fill(S6,1970,155,222,A70,s70);fill(S6,1971,150,240,A71,s71);fill(V8,1971,210,300,A71,s71);fill(V8,1971,245,365,A71,s71)
R([(V8,1970,245,365,'Ambassador / DPL / SST','360 V8, two-barrel','',A70,'g'),(V8,1970,290,395,'Ambassador / DPL / SST','360 V8, four-barrel','',A70,'g'),
   (V8,1971,285,0,'SST / Brougham','360 V8, four-barrel',"The torque figure in AMC's brochure is a misprint (330 at 5,000 rpm), so none is shown.",A71,'g'),(V8,1971,330,430,'SST / Brougham','401 V8, four-barrel','Automatic only.',A71,'g'),
   (V8,1972,150,245,'SST / Brougham','304 V8','',A72,'n'),(V8,1972,175,285,'SST / Brougham','360 V8, two-barrel','',A72,'n'),(V8,1972,195,295,'SST / Brougham','360 V8, four-barrel, single exhaust','',A72,'n'),(V8,1972,220,315,'SST / Brougham','360 V8, four-barrel, dual exhaust','',A72,'n'),(V8,1972,255,345,'SST / Brougham','401 V8, four-barrel','',A72,'n')],site="AMC's brochure")
an('Javelin')
R([(S6,1970,145,215,'Base / SST','232 inline-six','',A70,'g'),(V8,1970,210,305,'Base / SST','304 V8','',A70,'g'),(S6,1972,110,195,'SST','258 inline-six','',A72,'n'),(V8,1972,220,315,'SST / AMX','360 V8, four-barrel, dual exhaust','',A72,'n')],site="AMC's brochure")
fill(S6,1971,135,210,A71,s71);fill(S6,1971,150,240,A71,s71);fill(V8,1971,210,300,A71,s71);fill(V8,1971,245,365,A71,s71)
fill(S6,1972,100,185,A72,s72);fill(V8,1972,175,285,A72,s72);fill(V8,1972,195,295,A72,s72);fill(V8,1972,255,345,A72,s72)
Y([(1970,'New front end, used for this year only. The 304 and 360 V8s replace the 290 and 343.')])
an('AMX');fill(V8,1970,290,395,A70,s70)
an('Rebel');fill(V8,1970,290,395,A70,s70)
# ================================================================ MERCURY
T6,W3,W5,C5,FE,V4,CJ,M4='ford:thrift6','ford:windsor302','ford:windsor58','ford:boss351','ford:fe','ford:v460','ford:cj429','ford:m335'
M='ford|Mercury|';MB="Mercury's brochure"
on(M+'Monterey','Mercury_Monterey')
R([(FE,1964,250,378,'Monterey','390 V8, two-barrel','',M64,'g'),(FE,1964,300,427,'Monterey','390 Super V8, four-barrel','',M64,'g'),(FE,1964,330,427,'Monterey','390 Interceptor V8, four-barrel','',M64,'g'),(FE,1964,410,476,'Monterey','427 V8, four-barrel','Four-speed manual only.',M64,'g'),(FE,1964,425,480,'Monterey','427 Super V8, two four-barrels','Four-speed manual only.',M64,'g'),
   (FE,1966,265,401,'Monterey','390 V8, two-barrel, manual','',M66,'g'),(FE,1966,275,405,'Monterey','390 V8, two-barrel, automatic','',M66,'g'),(FE,1966,330,444,'Monterey','410 V8, four-barrel','',M66,'g'),(FE,1966,345,462,'Monterey / S-55','428 V8, four-barrel','Standard in the S-55, optional in the others.',M66,'g'),
   (W5,1971,240,350,'Monterey','351 V8, two-barrel','Not sold in the Monterey Custom.',M71,'g'),(M4,1971,260,400,'Monterey / Monterey Custom','400 V8, two-barrel','Standard in the Custom. Automatic only.',M71,'g'),(V4,1971,320,460,'Monterey / Monterey Custom','429 V8, two-barrel','Automatic only.',M71,'g'),(V4,1971,360,480,'Monterey / Monterey Custom','429 V8, four-barrel','Automatic only.',M71,'g')],site=MB)
tr([('S-55',1966,1966,'The sporty full-size Mercury for 1966. The 428 V8 came as standard.',M66)])
Y([(1959,'New body on a 126-inch wheelbase.'),(1960,'Less exterior trim and smaller tailfins.'),(1961,'Shares its body with Ford and weighs over 300 lb less.'),(1962,'The only full-size Mercury this year.'),(1964,'The S-55 is dropped, and the Montclair and Park Lane return above the Monterey.'),(1965,'New body.'),(1966,'The lower lenses in the rear bumper are gone.'),
   (1967,'The Breezeway roof with its reverse-slant rear window is dropped.'),(1969,'New generation on a 124-inch wheelbase.'),(1970,'Wider taillamps. Last year for the convertible.'),(1971,'New dashboard vents force fresh air into the cabin.',M71),(1972,'New egg-crate grille.'),(1973,'New bumpers built to take a 5 mph hit.'),(1974,'Last year, until the name came back on the minivan.')])
on(M+'Montclair','Mercury_Montclair')
R([(FE,1964,250,378,'Montclair','390 V8, two-barrel, manual','',M64,'g'),(FE,1964,266,378,'Montclair','390 V8, two-barrel, automatic','',M64,'g'),(FE,1964,300,427,'Montclair','390 Super V8, four-barrel','',M64,'g'),(FE,1964,330,427,'Montclair','390 Interceptor V8, four-barrel','',M64,'g'),(FE,1964,410,476,'Montclair','427 V8, four-barrel','Four-speed manual only.',M64,'g'),(FE,1964,425,480,'Montclair','427 Super V8, two four-barrels','Four-speed manual only.',M64,'g'),
   (FE,1966,265,401,'Montclair','390 V8, two-barrel, manual','',M66,'g'),(FE,1966,275,405,'Montclair','390 V8, two-barrel, automatic','',M66,'g'),(FE,1966,330,444,'Montclair','410 V8, four-barrel','',M66,'g'),(FE,1966,345,462,'Montclair','428 V8, four-barrel','',M66,'g')],site=MB)
tm([(EP,'Marauder V8','The name Mercury printed on its big V8s in the 1960s. The 1964 brochure uses it for the 390 and 427.',M64),(DT,'Multi-Drive Merc-O-Matic',"Mercury's three-speed automatic. In 1964 and 1966 it came with a slightly stronger two-barrel 390 than the manual cars.",M66)])
on(M+'Comet','Mercury_Comet')
R([(T6,1964,116,185,'Comet','200 six, one-barrel','Sold with the two-speed automatic.',M64,'g'),(W3,1964,164,258,'Comet','260 V8, two-barrel','',M64,'g'),(W3,1964,210,300,'Comet','289 V8, four-barrel','',M64,'g'),(T6,1971,145,232,'Comet / GT','250 six','',M71,'g')],site=MB)
on(M+'Montego','Mercury_Montego')
R([(T6,1971,145,232,'Montego / MX / MX Brougham','250 six','',M71,'g'),(W3,1971,210,296,'Montego / MX / MX Brougham','302 V8, two-barrel','',M71,'g'),(C5,1971,240,350,'Montego / MX / MX Brougham','351 V8, two-barrel','',M71,'g'),(C5,1971,285,370,'Montego / MX / MX Brougham','351 V8, four-barrel','',M71,'g')],site=MB)
Y([(1971,'New egg-crate grille. The Brougham loses its hidden headlights.'),(1975,'A 351 V8 becomes standard, and the six and the 302 are gone.')])
on(M+'Cyclone','Mercury_Cyclone')
R([(C5,1971,240,350,'Cyclone GT','351 V8, two-barrel','',M71,'g'),(C5,1971,285,370,'Cyclone / Cyclone Spoiler','351 V8, four-barrel','',M71,'g'),(CJ,1971,370,450,'Cyclone / GT / Spoiler','429 Cobra Jet V8','',M71,'g')],site=MB)
on(M+'Cougar','Mercury_Cougar')
Y([(1973,'New bumpers built to take a 5 mph hit.'),(1974,'Third generation: larger, and moved to the mid-size platform.'),(1975,'The 351M replaces the 351 Cleveland.'),(1976,'A full-width bench seat becomes standard.')])
# ================================================================ OLDSMOBILE
O='gm:oldsv8';OB="Oldsmobile's 1966 brochure"
on('gm|Oldsmobile|Eighty-Eight','Oldsmobile_88')
R([(O,1966,260,355,'Jetstar 88','330 V8, premium fuel','',O66,'g'),(O,1966,310,450,'Dynamic 88 / Delta 88','425 V8, two-barrel','A 300 hp regular-fuel version was offered too.',O66,'g'),(O,1966,365,470,'Dynamic 88 / Delta 88','425 V8, four-barrel','',O66,'g'),(O,1966,375,470,'Delta 88','425 Starfire V8, four-barrel','',O66,'g')],site=OB)
tr([('Delmont 88',1967,1968,'The entry-level full-size Oldsmobile below the Delta 88.'),('Holiday 88',1978,1981,'A two-door with bucket seats, a console with a floor shifter, Super Stock wheels and two-tone paint.')])
Y([(1965,'New body, and the Delta 88 name appears on a dressed-up Dynamic 88.'),(1966,'The Delta 88 can be a convertible, and a tilt-and-telescope steering wheel is offered.'),(1967,'The Delmont 88 arrives at the bottom of the range.'),(1968,'Split grille and a new 455 V8.'),(1969,'Restyled, with the Delta 88 now the base car.'),(1971,'A larger body, and lower compression in every engine.'),(1977,'Downsized.'),(1978,'The Holiday 88 coupe and a 350 diesel V8 arrive.'),(1984,'New grille inserts.')])
on('gm|Oldsmobile|Ninety-Eight','Oldsmobile_98')
R([(O,1966,365,470,'98','425 V8, four-barrel','',O66,'g'),(O,1966,375,470,'98','425 Starfire V8, four-barrel','',O66,'g')],site=OB)
Y([(1965,'New body, a 425 V8 and the Turbo-Hydramatic automatic.'),(1967,'Split grille. Power steering, seats and windows and the Turbo-Hydramatic are standard.'),(1968,'A 365 hp 455 V8 replaces the 425.'),(1969,'The Luxury Sedan can also be had as a hardtop.')])
on('gm|Oldsmobile|Starfire','Oldsmobile_Starfire');fill(O,1965,375,470,O66,OB)
on('gm|Oldsmobile|Cutlass Supreme','Oldsmobile_Cutlass_Supreme')
tr([('W31',1968,1968,'A tuned small V8 with its own stripes and badges.')])
Y([(1966,'First year, as a four-door hardtop.'),(1967,'Now a full line of body styles.'),(1968,'New body.'),(1969,'New split grille and vertical taillights.'),(1970,'The Supreme coupe gets its own formal body, and the SX brings a 455 V8.'),(1972,'The Hurst/Olds returns as the Indianapolis 500 pace car.'),(1973,'New body.'),(1976,'Facelift.'),(1978,'Downsized.')])
# ================================================================ BUICK, CHEVROLET, PONTIAC
eng('gm','lg3','3.8L Buick V6, fuel-injected (LG3)','LG3','V6','g',"The 231 cu in Buick V6 with port fuel injection, used in front-wheel-drive cars such as the Century from 1984 to 1988.")
on('gm|Buick|Century','Buick_Century')
R([('gm:ironduke',(1982,1988),90,134,'Century','2.5L Tech IV four','Wikipedia notes that 92 hp is listed too.'),('gm:ironduke',(1989,1992),110,135,'Century','2.5L Tech IV four'),('gm:buick30',(1982,1985),110,145,'Century','3.0L V6'),('gm:lt7d',(1982,1985),85,165,'Century','4.3L diesel V6'),
   ('gm:lg3',(1984,1985),125,195,'Century','3.8L V6, multi-port injection'),('gm:lg3',(1986,1988),150,200,'Century','3.8L V6, sequential injection'),('gm:gm60v6',1986,112,145,'Century','2.8L V6'),('gm:gm60v6',(1987,1988),125,160,'Century','2.8L V6'),
   ('gm:b33',(1989,1991),160,185,'Century','3.3L V6'),('gm:cav22',1993,110,130,'Century','2.2L four'),('gm:cav22',(1994,1996),120,130,'Century','2.2L four')])
tr([('Olympic edition',1984,1984,'A sedan offered to mark the 1984 Los Angeles Olympics.')])
Y([(1976,'Rectangular headlights.'),(1977,'The V6 gets an even-firing crankshaft, which makes it smoother.'),(1980,'A regular notchback sedan replaces the slow-selling fastback.'),(1982,'All new and front-wheel drive, from January 1982.'),(1984,'Wagons join, and there is an Olympic edition.'),(1986,'More angular front end. The V6 gets a coil-pack ignition with no distributor.'),(1989,'Facelift. The 3.3L V6 replaces the 3.8L, with 10 more horsepower and 15 lb-ft less torque.'),(1991,'Larger grille.'),(1993,'A 2.2L four replaces the 2.5L.'),(1994,'The coupe is dropped. A driver airbag is standard and the 3.1L V6 arrives.')])
on('gm|Buick|Electra','Buick_Electra')
Y([(1971,'New body.'),(1972,'New egg-crate grille. The 455 V8 is rated at 250 net horsepower.'),(1974,'Last pillarless hardtop coupe.'),(1975,'Catalytic converters. At 233.4 inches, this is the longest Buick ever.'),(1977,'Downsized, with no more hardtops.'),(1980,'Slightly lower hood line.'),(1981,'The Oldsmobile 307 V8 replaces the Buick 350.'),(1985,'New front-wheel-drive body.'),(1987,'Flush headlights.')])
on('gm|Chevrolet|Impala','Chevrolet_Impala')
tr([('Spirit of America',1974,1974,'A Sport Coupe in white or blue, with a white vinyl roof and white upholstery trimmed in red or blue.'),('Landau',1975,1976,'Padded landau vinyl roof with a chrome band, special colors, sport mirrors, color-keyed wheel covers and pinstripes.')])
Y([(1971,'New body, and lower-compression engines.'),(1972,'Last Impala convertible.'),(1973,'New front bumper built to take a 5 mph hit. About 1,000 cars were built with airbags.'),(1974,'The Spirit of America Sport Coupe is sold for this year only.'),(1975,'Catalytic converters and electronic ignition.'),(1976,'The Impala S is the lowest-priced model.')])
on('gm|Chevrolet|Caprice','Chevrolet_Caprice');WC=W+'Chevrolet_Caprice'
for e,y,h,t in(('gm:ls4bb',1976,225,360),('gm:sbc305c',1977,145,245),('gm:buick231',1980,110,190),('gm:sbc267',1980,115,200),('gm:sbc305c',1980,155,240),('gm:sbc305c',1985,165,245),('gm:sbc305c',1986,165,245),('gm:lb4',1986,140,225),('gm:l05',1989,190,285)): fill(e,y,h,t,WC,'Wikipedia')
differ('gm:sbc305c',1982,145,"Wikipedia's text says the 305 dropped to 145 hp for 1982, but its engine table still lists 150 hp / 240 lb-ft for 1981 to 1984.")
on('gm|Pontiac|Grand Prix','Pontiac_Grand_Prix')
Y([(1986,'The 2+2 is a slippery fastback made for stock-car racing. 1,118 were built.'),(1987,'The 2+2 is gone. Last Grand Prix with rear-wheel drive and an optional V8 for years.')])
# ================================================================ FORD
on('ford|Ford|Falcon','Ford_Falcon_(North_America)')
Y([(1963,'A convertible joins, and the Sprint brings a 260 V8 from February.'),(1964,'Second generation, with squarer lines.'),(1965,'Simpler grille.'),(1966,'Third generation. The Futura Sports Coupe has chrome window frames.'),(1967,'Dual-circuit brakes.'),(1968,'Square taillights.'),(1969,'Cars built after January 1 have headrests.')])
on('ford|Ford|Mustang','Ford_Mustang_(third_generation)')
LT='ford:lima23t'
fill(LT,1983,145,180,STD,'Steeda')
RS='https://www.roushperformance.com/products/%d-roush-stage-3-mustang';CR='https://shelby.com/Vehicles/Shelby-GT500-Code-Red/'
eng('ford','roush3','5.0L supercharged V8 (Roush Stage 3 Mustang)','Coyote + Roush supercharger','V8','g',"Ford's 5.0L Coyote with a Roush supercharger, as sold in the Stage 3 Mustang. Output is Roush's advertised figure.")
eng('ford','codered','5.2L twin-turbo V8 (Shelby GT500 CODE RED)','GT500 + twin turbochargers','V8','g',"Shelby American's twin-turbo conversion of the GT500 engine. Shelby advertises 1,000 hp on pump fuel and 1,300 hp on E85.")
R([('ford:roush3',2019,710,610,'Roush Stage 3','supercharged 5.0L',"Roush's advertised figure.",RS%2019,'u'),('ford:roush3',2020,750,670,'Roush Stage 3','supercharged 5.0L',"Roush's advertised figure.",RS%2020,'u'),('ford:roush3',2021,750,0,'Roush Stage 3','supercharged 5.0L',"Roush's advertised figure. Its 2021 page does not print torque.",RS%2021,'u'),
   ('ford:codered',(2020,2022),1000,780,'Shelby GT500 CODE RED','twin-turbo 5.2L, 93-octane fuel',"Shelby American's advertised figure.",CR,'u'),('ford:codered',(2020,2022),1300,1000,'Shelby GT500 CODE RED','twin-turbo 5.2L, E85 fuel',"Shelby American's advertised figure.",CR,'u')])
tr([('Roush Stage 3',2019,2021,'A Mustang GT built by Roush with its own supercharger: 710 hp for 2019, then 750 hp.',RS%2020),('Shelby GT500 CODE RED',2020,2022,'A twin-turbo GT500 built in small numbers by Shelby American, with up to 1,300 hp on E85.',CR)])

differ('ford:lima',1975,83,"Wikipedia, used here, lists 83 hp. Mustang Specs lists 88 hp / 116 lb-ft, the same as 1974.")
differ('ford:cologne2829',1975,97,"Wikipedia, used here, lists 97 hp. Mustang Specs lists 105 hp / 140 lb-ft, the same as 1974.")
differ('ford:cologne2829',1976,102,"Wikipedia, used here, lists 102 hp. Mustang Specs lists 105 hp / 140 lb-ft.")
differ('ford:thrift6',1979,89,"Wikipedia, used here, lists 89 hp. Steeda's table lists 85 hp / 143 lb-ft.")
differ(LT,1979,131,"Wikipedia, used here, lists 131 hp. Steeda's table lists 132 hp / 143 lb-ft.")
differ('ford:v255',1980,118,"Wikipedia, used here, lists 118 hp. Steeda and Mustang Specs both list 119 hp, with 194 and 193 lb-ft.")
differ('ford:v255',1981,120,"Three sources, three figures: Wikipedia, used here, lists 120 hp, Steeda 119 hp / 194 lb-ft and Mustang Specs 115 hp / 193 lb-ft.")
differ(LT,1985,205,"Horsepower agrees, torque does not. Wikipedia, used here, lists 240 lb-ft. Steeda's table lists 248 lb-ft for the 205 hp engine and dates it to 1986.")
differ('ford:lima',1987,88,"Wikipedia, used here, lists 88 hp. Steeda's table lists 89 hp / 120 lb-ft, and Mustang Specs lists 90 hp / 130 lb-ft for 1987.")
on('ford|Ford|Thunderbird','Ford_Thunderbird_(tenth_generation)');WT=W+'Ford_Thunderbird_(tenth_generation)'
fill('ford:essex38',1992,140,215,WT,'Wikipedia');fill('ford:supercoupe38',1992,210,315,WT,'Wikipedia')
Y([(1989,"New body on a nine-inch-longer wheelbase, shared with the Mercury Cougar. The supercharged Super Coupe was Motor Trend's Car of the Year.")])
# ================================================================ CHRYSLER CORPORATION
on('stellantis|Chrysler|New Yorker','Chrysler_New_Yorker')
Y([(1967,'New sheet metal.'),(1969,'New "fuselage" body with rounded sides.'),(1970,'New grille, taillamps and trim.'),(1972,'New split grille. Horsepower ratings are lower.'),(1974,'The last all-new full-size design, with a New Yorker Brougham.')])
on('stellantis|Dodge|Colt','Dodge_Colt')
tr([('GTS Turbo',1984,1984,'A 102 hp turbocharged 1.6L four with vented front disc brakes.')])
Y([(1971,'First year, built by Mitsubishi.'),(1973,'A sporty GT hardtop joins.'),(1974,'Rounder body.'),(1977,'New Lancer-based cars, a five-speed manual and the "Silent Shaft" engine with balance shafts.'),(1978,'A larger wagon, based on the Mitsubishi Galant Sigma, joins the line.'),(1979,'New front-wheel-drive hatchback based on the Mitsubishi Mirage.'),(1982,'A five-door hatchback joins.'),(1984,'The GTS Turbo arrives.'),(1985,'A four-door sedan and the tall Colt Vista wagon are sold.')])
on('stellantis|Dodge|Dart (classic A-body)','Dodge_Dart')
Y([(1967,'New body.'),(1968,'The 318 V8 joins, and the GTS brings a 340 V8.'),(1969,'The Swinger name arrives on the two-door hardtop.'),(1970,'A 198 six becomes the base engine, and 14-inch wheels are standard.'),(1972,'The grille loses its center divider.'),(1973,'New fenders, grille and hood.'),(1974,'The Swinger and the sedans get larger rear bumpers.')])
on('stellantis|Dodge|Polara','Dodge_Polara')
tr([('Polara 500',1969,1969,'The sportier Polara. Deluxe wheel covers were standard.',D69)])
on('stellantis|Plymouth|Fury','Plymouth_Fury')
Y([(1965,'Moved up to the full-size body, as Fury I, Fury II, Fury III and Sport Fury.'),(1966,'Split grille and matching rear. A luxury VIP model joins.'),(1967,'Dual-circuit brakes.'),(1968,'Side marker lights.'),(1969,'New "fuselage" body with rounded sides.'),(1972,'New loop-shaped front bumper.'),(1973,'New bumpers built to take a 5 mph hit.'),(1974,'New full-size body.')])
on('stellantis|Plymouth|Valiant','Plymouth_Valiant')
R([('stellantis:atlas15',1966,101,155,'V-100 / V-200 / Signet','170 Slant Six','',V66,'g')],site="Plymouth's 1966 brochure")
tr([('Signet',1966,1966,'The top Valiant, with an all-vinyl interior.',V66),('Valiant 200',1966,1966,'The middle model. Cloth and vinyl seats, with all-vinyl as an option.',V66),('Valiant 100',1966,1966,'The base model, with a blue, tan or red interior.',V66)])
Y([(1963,'New body.'),(1966,'New split grille.'),(1967,'New body. Wagons, hardtops and convertibles are no longer made.'),(1968,'The center bar is gone from the grille.'),(1969,'One-piece grille across the full width.'),(1970,'Black plastic grille.'),(1973,'The Scamp loses its vent windows.'),(1974,'The sedan is now a rebadged Dodge Dart.')])
# more 1992 towing limits from the same Chevrolet guide
for k,w,t in(('Suburban','Chevrolet_Suburban','up to 10,000 lb for the Suburban, with a payload of 2,052 to 3,515 lb'),('S-10 Blazer','Chevrolet_S-10_Blazer','6,000 lb with two-wheel drive and 5,500 lb with four-wheel drive'),('S-10','Chevrolet_S-10','6,000 lb for every S-10 pickup, regular cab or Maxi-Cab'),('Astro','Chevrolet_Astro','6,000 lb for both body lengths'),('K5 Blazer','Chevrolet_K5_Blazer','7,000 lb for the full-size Blazer, with a payload of 1,574 lb'),('Chevy Van','Chevrolet_van','the passenger Sportvan at 2,000 lb for the G10, 7,500 lb for the G20 and 10,000 lb for the G30')):
    on('gm|Chevrolet|'+k,w);yn(1992,1992,"Towing: Chevrolet's 1992 buyer's guide lists "+t+'.',C92)
