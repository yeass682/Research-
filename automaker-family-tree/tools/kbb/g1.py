# v239: research files job1 and job2 (each figure re-read on its page), plus the matching rows on the same pages
import json
from core import *
import core
from hlp import tr,tm,T,E as EP,D as DT,N as NH,P as PB,BS,CB,C
SV='/tmp/claude-0/s/476234644542/scratchpad/v239/'
def on(k,wiki=None): core.cur=dict(key=k,kbb='',wiki=W+wiki if wiki else core.ABW.get(k))
BASE=json.load(open(SV+'base_pw.json'));FIX=[]
def have(k,e,a,b,hp): return [r for r in BASE if r[0]==k and r[1]==e and r[4]==hp and r[2]<=b and r[3]>=a]
def R(L,b='n'):
    for r in L:
        a,z=(r[1],r[1]) if isinstance(r[1],int) else r[1];assert not have(core.cur['key'],r[0],a,z,r[2]),(core.cur['key'],r[:4])
        o(r[0],r[1],r[2],r[3],r[4],r[5],r[8] if len(r)>8 else b,r[6] if len(r)>6 else '',r[7] if len(r)>7 and r[7] else 'w')
JP='stellantis|Jeep|';F='ford|Ford|';S3='https://s3.amazonaws.com/chryslermedia.iconicweb.com/mediasite/specs/'
R11='https://rvlife.com/wp-content/uploads/2012/11/RAM-Chassis-Specs-2.pdf';R12=S3+'2012_Ram_ChassisCab_Specs.pdf';R15=S3+'2015_RAM_4500_and_5500_CC_SP.pdf'
CG='https://consumerguide.com/used/1990-96-ford-bronco/';BH='https://www.ford.com/bronco/history/1987-1991/'
MOD=W+'Ford_Modular_engine';KX='https://www.kbb.com/ford/explorer/1999/specs/'
# ---------------------------------------------------------------- Ram 4500 / 5500 chassis cab
c67='cummins:c67';h64='stellantis:hemi64hd'
for n in('4500','5500'):
    on('stellantis|Ram|%s Chassis Cab'%n)
    R([(c67,2011,305,610,'ST / SLT / Laramie','6.7L Cummins','Peak power is at 2,900 rpm and peak torque at 1,600 rpm.',R11,'u'),
       (c67,2012,305,610,'Regular Cab / Crew Cab','6.7L Cummins High Output','Peak power is at 2,900 rpm and peak torque at 1,600 rpm.',R12,'n'),
       (h64,2015,370,429,'Regular Cab / Crew Cab','6.4L HEMI V8, standard','Ram labels this figure SAE gross.',R15,'g'),
       (c67,2015,320,650,'Regular Cab / Crew Cab','6.7L Cummins with the six-speed manual','Ram labels the horsepower SAE gross and the torque SAE net.',R15,'g'),
       (c67,2015,325,750,'Regular Cab / Crew Cab','6.7L Cummins High Output with the Aisin six-speed automatic','Ram labels this figure SAE gross.',R15,'g')])
    yn(2011,2011,'A crew cab joins the regular cab. The regular cab comes as ST or SLT, and the crew cab adds the Laramie.',R11)
    tr([('ST',2011,2011,'The base work trim, in regular and crew cab.',R11)])
# ---------------------------------------------------------------- Jeep Cherokee (XJ)
eng('renault','j8s21','2.1L J8S turbodiesel I4','J8S','I4','d',"A Renault-built 2.1L turbodiesel. Jeep offered it in North America in the Cherokee from 1985 to 1987 and in the Comanche pickup for 1986 and 1987, while Renault owned a stake in American Motors.")
on(JP+'Cherokee','Jeep_Cherokee_(XJ)')
a25='stellantis:amc25';a40='stellantis:amc40';v28='gm:gm60v6';dj='renault:j8s21'
X='Cherokee XJ'
R([(a25,(1984,1985),105,132,X,'2.5L four, one-barrel carburetor'),(a25,1986,117,135,X,'2.5L four, Renix throttle-body injection'),(a25,(1987,1990),121,141,X,'2.5L four, Renix throttle-body injection'),(a25,(1991,1996),130,149,X,'2.5L four, multi-port injection'),
   (v28,1984,110,145,X,'2.8L Chevrolet V6 (LR2), carburetor'),(v28,(1985,1986),115,150,X,'2.8L Chevrolet V6 (LR2), carburetor'),
   (dj,(1985,1987),85,132,X,'2.1L Renault turbodiesel','The article says the diesel lasted to 1994 elsewhere, but only 1985 to 1987 in North America.'),
   (a40,(1988,1990),177,224,X,'4.0L inline-six, Renix injection')])
yn(1984,1984,'The compact XJ Cherokee replaces the full-size SJ. It is the first Jeep with its frame and body built as one unit.');yn(1985,1985,'A two-wheel-drive Cherokee joins in mid-1985, the first two-wheel-drive Jeep since 1967. A Renault turbodiesel is offered too.')
yn(1987,1987,'The 4.0L inline-six arrives and replaces the 2.8L V6. Last year for the diesel in North America.');yn(1992,1992,'The AHB police package is introduced.');yn(2001,2001,'Last year of the XJ, which outlived its planned replacement, the 1993 Grand Cherokee.')
tm([(DT,'Uniframe',"Jeep's name for the XJ's construction, with a boxed frame welded into the body shell. It took about 3,200 welds."),(NH,'XJ Wagoneer',"A dressed-up Cherokee sold until 1990, with stacked headlamps from 1986 and vinyl wood trim on the Limited. It is not the full-size Grand Wagoneer.")]) if 1 else 0
core.ABOUT[JP+'Cherokee']={'s':"Jeep's compact SUV. The square-cut XJ of 1984 to 2001 made the name; it came back on a car-based crossover for 2014 to 2023.",'note':'The full-size Cherokee of 1974 to 1983 has its own page. (Wikipedia, KBB)','g':[['1984–2001','XJ','Two or four doors; fours, a V6 and the 4.0 six'],['2014–2023','Crossover','Four-cylinder and V6']]}
# ---------------------------------------------------------------- Jeep Comanche
on(JP+'Comanche','Jeep_Comanche')
R([(a25,1986,117,135,'Custom / X / XLS','2.5L four, Renix throttle-body injection'),(a25,(1987,1990),121,141,'Base / Pioneer','2.5L four, Renix throttle-body injection'),(a25,1991,130,149,'Base / Pioneer','2.5L four, multi-port injection'),
   (v28,1986,115,150,'Custom / X / XLS','2.8L Chevrolet V6 (LR2), two-barrel carburetor'),(dj,(1986,1987),85,132,'Comanche','2.1L Renault turbodiesel')])
WC=W+'Jeep_Comanche'
FIX+=[[a40,JP+'Comanche',1987,173,220,'u'+WC,"Wikipedia's Jeep Comanche article"],[a25,JP+'Comanche',1992,130,149,'u'+WC,"Wikipedia's Jeep Comanche article"]]
tr([('Custom',1986,1986,'The most basic Comanche of the first year.'),('X',1986,1986,'One of the more basic first-year trims.'),('XLS',1986,1986,'A step up from the basic trims.'),
    ('Base (SporTruck)',1987,1992,'The most basic trim after 1986.'),('Pioneer',1987,1992,'A step up from the base truck.'),('Chief',1987,1988,'Added more standard equipment to the base trims.'),('Laredo',1987,1990,'The top trim.'),
    ('Eliminator',1988,1992,'The sporty version.'),('Olympic Edition',1988,1988,'Based on the Pioneer, to mark the 1988 Summer Olympics.')])
yn(1986,1986,'First year, with the seven-foot bed only.');yn(1987,1987,'A shorter six-foot bed joins, and the 4.0L six replaces the V6.');yn(1988,1988,'The grille goes from ten slots to eight, to match the Cherokee.')
# ---------------------------------------------------------------- Ford Bronco 1990-96
on(F+'Bronco','Ford_Bronco');w58='ford:windsor58';w50='ford:windsor302'
NT="The page's engine table gives torque only as a range for 1990 to 1996: %s lb-ft."
R([('ford:i6300',(1990,1992),150,0,'Custom / XLT / Eddie Bauer','4.9L inline-six',"Consumer Guide calls it the base engine until 1993. Its table lists 145 to 150 hp and 260 to 265 lb-ft across those years.",CG),
   (w50,(1990,1993),185,0,'Custom / XLT / Eddie Bauer','5.0L V8','It was standard on the Eddie Bauer and became the base engine for 1993. '+NT%'270 to 275',CG),
   (w58,(1990,1991),210,0,'Custom / XLT / Eddie Bauer','5.8L V8','It came only with an automatic transmission. '+NT%'300 to 328',CG),
   (w50,(1994,1995),205,0,'XL / XLT / Eddie Bauer','5.0L V8, manual transmission','With the automatic it made 10 hp less. '+NT%'270 to 275',CG),
   (w50,1996,199,0,'XL / XLT / Eddie Bauer','5.0L V8','The page gives this figure for the manual and the automatic. '+NT%'270 to 275',CG)])
yn(1987,1987,'New aerodynamic front end, later nicknamed the "brick nose". Rear antilock brakes arrive, working in two-wheel drive only.',BH);yn(1987,1988,'The 300 six and the 5.8L V8 get electronic fuel injection.',BH)
yn(1988,1988,'A five-speed manual arrives, along with a new Borg-Warner 1345 transfer case and optional Touch Drive electric shift.',BH);yn(1990,1990,'A four-speed automatic starts to replace the three-speed during the year.',CG)
yn(1991,1991,'The three-speed automatic is gone, so every engine can have the four-speed.',CG);yn(1991,1991,'Two special editions appear: the Silver Anniversary Edition, for 25 years of the Bronco, and the Nite.',BH);yn(1992,1992,'Rounded front end with a new grille. The 5.8L V8 drops from 210 to 200 hp.',CG)
yn(1993,1993,'Four-wheel antilock brakes replace the rear-only system, and the 185 hp 5.0L V8 becomes the base engine.',CG);yn(1994,1994,'A driver airbag is added. The 5.0L V8 gains 20 hp and the 5.8L returns to 210 hp.',CG)
# ---------------------------------------------------------------- Ford E-Series, Explorer, F-450 / F-550
on(F+'E-Series','Ford_E-Series')
R([('ford:triton68',(1997,2004),305,420,'E-250 / E-350 / E-450','6.8L Triton V10','',MOD),('ford:triton542v',1997,235,330,'Econoline','5.4L Triton V8','',MOD),
   ('ford:triton68',(2005,2019),305,420,'E-350 / E-450','6.8L Triton V10','After 2015 the E-Series is sold only as a cutaway or stripped chassis.',MOD),
   ('ford:triton542v',(2001,2005),260,350,'E-Series','5.4L Triton V8','KBB prints 255 hp for the years around these.',MOD),('ford:triton542v',2007,260,350,'E-Series','5.4L Triton V8','KBB prints 255 hp for the years around this one.',MOD)])
for y in(1999,2000): differ('ford:triton542v',y,255,"KBB prints 255 hp and 350 lb-ft. Wikipedia's Modular engine article gives the E-Series 260 hp and 350 lb-ft from 1999.")
differ('ford:triton462v',1997,215,"KBB prints 215 hp and 290 lb-ft. Wikipedia's Modular engine article gives the E-Series 210 hp and 290 lb-ft for 1997 to 2000.")
yn(1975,1975,'New third-generation van, launched in September 1974 on its own frame.');yn(1978,1978,'The extended Super Van and Super Wagon arrive, with room for up to 15 people.');yn(1979,1979,'Small facelift with a new grille and rectangular headlights.')
yn(1983,1983,'A 6.9L International diesel V8 becomes available in the Econoline 350.');yn(1988,1988,'The diesel V8 grows to 7.3L, and a five-speed manual replaces the four-speed.');yn(1989,1989,'Last year for a manual transmission.')
yn(1996,1996,'The heavier E-Super Duty chassis joins, for cutaway and commercial bodies.');yn(1997,1997,'New gasoline engines: a 4.2L V6, 4.6L and 5.4L V8s and a 6.8L V10. Only the 7.3L diesel carries over.')
on(F+'Explorer','Ford_Explorer')
R([('ford:cologne40',1999,210,240,'Explorer','4.0L SOHC V6',"KBB's 1999 page prints this figure.",KX)])
for n in('F-450','F-550'):
    on(F+n+' Chassis Cab')
    R([('ford:triton68',1999,275,410,n,'6.8L Triton V10','',MOD),('ford:triton68',(2000,2004),310,425,n,'6.8L Triton V10','',MOD),('ford:triton68',(2005,2010),288,424,n,'6.8L Triton V10','The three-valve pickup version made 362 hp.',MOD),
       ('ford:triton68',(2011,2013),362,457,n,'6.8L Triton V10','',W+'Ford_Super_Duty')])
    differ('ford:triton68',1999,275,"Wikipedia's Modular engine article gives the 1999 V10 as 275 hp and 410 lb-ft, with 310 and 425 from 2000. The Super Duty article gives 310 and 425 for all of 1999 to 2004.")
    for y in(2011,2014): differ('ford:triton68',y,362,"Wikipedia's Super Duty article gives the F-450 and F-550 chassis cab V10 362 hp and 457 lb-ft for 2011 to 2016. Its Modular engine article gives 288 hp and 424 lb-ft for 2005 to 2019.")
# ---------------------------------------------------------------- vans, Ranchero, SJ Cherokee: what changed each year
on('stellantis|Dodge|Ram Van','Dodge_Ram_Van')
for y,t in[(1972,'Front disc brakes and chrome door handles are added.'),(1973,'Electronic ignition arrives and power brakes become standard. The Kary Van joins: a cutaway with a box body 10 or 12 feet long.'),(1974,'New plastic grille. A sliding side door is offered, first on the Maxivan and Maxiwagon.'),(1976,'The B200 and B300 can have a 400 or 440 cu in big-block V8. The factory Street Van package starts.'),(1979,'New front end with a taller hood and grille.'),(1980,'A four-speed overdrive manual with a floor shift replaces the three-speed with a column shift.'),
 (1981,'The Tradesman and Sportsman names give way to Ram Van and Ram Wagon, and the models become the B150, B250 and B350.'),(1986,'New grille and badges in line with the Ram pickup.'),(1988,'A 3.9L V6 replaces the slant six, the 5.2L V8 gets fuel injection, and a five-speed manual is standard with the V6.'),(1989,'The 5.9L V8 gets fuel injection.'),(1992,'A version running on compressed natural gas is built, about 2,000 in all and mostly for fleets.')]: yn(y,y,t)
tr([('Tradesman',1971,1980,'The cargo van, renamed Ram Van for 1981.'),('Sportsman',1971,1980,'The passenger van, renamed Ram Wagon for 1981.'),('Street Van',None,None,'A factory package for custom-van buyers, sold from 1976 into the early 1980s, with chrome trim and plans for building a custom interior.'),('Kary Van',1973,1979,'A cutaway with a box body.')])
on('gm|Chevrolet|Chevy Van','Chevrolet_van')
yn(1973,1973,'The bowtie badge changes from blue to gold.');yn(1976,1976,'The rear seats of passenger vans can now be taken out without tools.');yn(1982,1982,'The 6.2L diesel V8 becomes the first diesel in the van, on the 3/4-ton and 1-ton models.')
for k in('gm|Chevrolet|Astro','gm|GMC|Safari'):
    on(k,'Chevrolet_Astro');yn(1990,1990,'All-wheel drive becomes an option, the first on a minivan built in the US.')
on(F+'Ranchero','Ford_Ranchero');yn(1966,1966,'Sold simply as the Ford Ranchero, without Falcon badges.');yn(1973,1973,'New front end to meet federal impact rules.')
on(JP+'Cherokee (SJ)','Jeep_Wagoneer_(SJ)');yn(1974,1974,'First year. AMC brought back the two-door Wagoneer body with long rear side windows and called it the Cherokee.')
