# v240: research files job3 to job6 (every figure re-read on its page), plus matching rows on the same pages
import json
from core import *
import core
from hlp import tr,tm,T,E as EP,D as DT,N as NH,P as PB,BS,CB,C
SV='/tmp/claude-0/s/476234644542/scratchpad/v240/'
def on(k,wiki=None): core.cur=dict(key=k,kbb='',wiki=W+wiki if wiki else core.ABW.get(k))
BASE=json.load(open(SV+'base_pw.json'));FIX=[];SECOND=[]
def have(k,e,a,b,hp,tq=0): return [r for r in BASE if r[0]==k and r[1]==e and r[4]==hp and r[2]<=b and r[3]>=a and not(r[5] and tq and r[5]!=tq)]
def R(L,b='n'):
    for r in L:
        a,z=(r[1],r[1]) if isinstance(r[1],int) else r[1]
        if not(len(r)>9 and r[9]): assert not have(core.cur['key'],r[0],a,z,r[2],r[3]),(core.cur['key'],r[:4])
        o(r[0],r[1],r[2],r[3],r[4],r[5],r[8] if len(r)>8 and r[8] else b,r[6] if len(r)>6 else '',r[7] if len(r)>7 and r[7] else 'w')
def fill(e,y1,hp,tq,url,site): FIX.append([e,core.cur['key'],y1,hp,tq,'u'+url,site])
CARS='https://www.cars.com/research/'
def cc(s): return CARS+s+'/'
CC='Cars.com';WP='Wikipedia'
KB=lambda s,y:'https://www.kbb.com/%s/%d/specs/'%(s,y)
F='ford|Ford|';CH='gm|Chevrolet|'
# ================================================================ TRUCKS
# ---------------------------------------------------------------- Dodge Ram 2500 / 3500: the 2007 change from 5.9 to 6.7
c67='cummins:c67';c59='cummins:c59';CB_=W+'Cummins_B_Series_engine'
AU='Paired with the six-speed 68RFE automatic. The six-speed G56 manual cuts torque to 610 lb-ft.';MA='Paired with the six-speed G56 manual, which carries a lower torque rating than the automatic.'
for n in('2500','3500'):
    on('stellantis|Dodge|Ram '+n,'Ram_pickup')
    R([(c59,2007,325,610,'ST / SLT / Laramie','5.9L Cummins high-output turbo-diesel six','Fitted to trucks built before the 6.7L arrived in January 2007.'),
       (c67,(2007,2009) if n=='3500' else (2007,2008),350,650,'ST / SLT / Laramie','6.7L Cummins turbo-diesel six, automatic',AU,CB_),
       (c67,2007 if n=='3500' else (2007,2009),350,610,'ST / SLT / Laramie','6.7L Cummins turbo-diesel six, manual',MA,CB_)])
    tm([(EP,'68RFE and G56',"The two six-speed transmissions behind the 6.7L Cummins. The 68RFE automatic takes the full 650 lb-ft. The Mercedes-built G56 manual is rated at 610 lb-ft.",CB_)])
# ---------------------------------------------------------------- Suburban / Tahoe / Yukon 5.3L, 2009-14
v53='gm:gen4vortec53'
on(CH+'Suburban','Chevrolet_Suburban')
R([(v53,2009,310,335,'LS / LT / LTZ','5.3L flex-fuel V8',"Cars.com's 2009 page gives the same figures.",KB('chevrolet/suburban-1500',2009)),
   (v53,(2010,2014),320,335,'LS / LT / LTZ','5.3L flex-fuel V8',"Read on KBB's 2010 to 2013 pages. Cars.com's 2010, 2011 and 2012 pages agree.",KB('chevrolet/suburban-1500',2010),None,1)])
SB={2009:'2009',2010:'2010',2011:'2011',2012:'2012'}
tr([('75th Anniversary Edition',2010,2010,'An LTZ-based special for 75 years of the Suburban. 2,570 were built.')])
yn(2012,2012,'A heated steering wheel joins the LTZ.','https://www.carvana.com/buy/2012-chevrolet-suburban/')
on(CH+'Tahoe','Chevrolet_Tahoe')
R([(v53,2009,310,335,'LS / LT / LTZ','5.3L flex-fuel V8',"KBB's 2009 page prints this for some trims and 320 hp for others.",KB('chevrolet/tahoe',2009)),
   (v53,(2010,2014),320,335,'LS / LT / LTZ','5.3L flex-fuel V8',"Read on KBB's 2011 to 2014 pages. Cars.com's 2010, 2011 and 2012 pages agree. On E85 it makes 326 hp and 348 lb-ft.",KB('chevrolet/tahoe',2011),None,1)])
on('gm|GMC|Yukon','Chevrolet_Tahoe')
R([(v53,2009,310,335,'SLE / SLT','5.3L flex-fuel V8',"KBB's 2009 page prints this for some trims and 320 hp for others.",KB('gmc/yukon',2009)),
   (v53,(2010,2014),320,335,'SLE / SLT','5.3L flex-fuel V8',"Read on KBB's 2010 to 2014 pages.",KB('gmc/yukon',2010),None,1)])
yn(2012,2012,'Heated leather front seats become standard on the SLT.','https://www.carvana.com/buy/2012-gmc-yukon/')
# ---------------------------------------------------------------- Ford Ranger, Explorer
on(F+'Ranger')
differ('ford:lima',1983,73,"The Ranger Station's four-cylinder table gives the 2.0L 73 hp / 107 lb-ft for 1983 to 1986, then 80 hp / 106 lb-ft for 1987 and 1988. Wikipedia keeps 73 hp to the end.")
differ('ford:lima',1985,90,"Horsepower agrees, but The Ranger Station prints two torque figures: 134 lb-ft at 2,000 rpm in its engine ratings and 130 lb-ft at 1,800 rpm in its four-cylinder guide.")
differ('ford:cologne40ohv',1990,160,"The Ranger Station's engine table gives the 4.0L 155 hp / 220 lb-ft for 1990 and 1991, then 160 hp / 220 lb-ft from 1992. Wikipedia gives 160 hp from the start.")
on(F+'Explorer','Ford_Explorer');w50='ford:windsor302'
G98='https://www.fordservicecontent.com/Ford_Content/catalog/owner_guides/98expog1e.pdf';G99='https://www.fordservicecontent.com/Ford_Content/catalog/owner_guides/99expog1e.pdf'
R([(w50,1996,210,280,'XLT four-door, two-wheel drive','5.0L V8','First year for the V8.','w',None,1),
   (w50,1997,211,274,'XLT and up, not XL','5.0L V8, all-wheel drive available','',cc('ford-explorer-1997/specs/104772'),None,1),
   (w50,(1998,1999),215,288,'XLT and up, not XL','5.0L V8',"Read in Ford's 1998 and 1999 owner's guides.",G98,None,1),
   (w50,(2000,2001),215,0,'XLT and up, not XL','5.0L V8',"The article says output rose to 215 hp, and gives no torque with it.",'w',None,1)])
differ(w50,1996,210,"Wikipedia's table prints 210 hp / 280 lb-ft for every year from 1996 to 2001. Its text says 215 hp from 1997, and Ford's 1998 and 1999 owner's guides print 215 hp / 288 lb-ft.")
differ(w50,1997,211,"Cars.com prints 211 hp / 274 lb-ft for 1997. Wikipedia's text says the V8 went to 215 hp that year.")
yn(1996,1996,'A 5.0L V8 becomes an option, at first only on the two-wheel-drive XLT four-door.');yn(1997,1997,'The V8 spreads to nearly every trim except the XL and can be had with all-wheel drive. The V6 trucks get a five-speed automatic.')
fill('ford:cologne40ohv',1997,160,225,G98,"Ford's 1998 owner's guide")
# ---------------------------------------------------------------- F-100
on(F+'F-100')
FV='https://www.fordification.info/tech/vin61-62.htm'
# ================================================================ CARS
# ---------------------------------------------------------------- Camaro 1973-81
on(CH+'Camaro','Chevrolet_Camaro_(second_generation)')
TE=lambda y:'https://www.teufert.net/camaro/%d.htm'%y
a14='gm:atlas14';a15='gm:atlas15';b305='gm:sbc305c'
CA="California cars: %s."
L=[(a14,1973,100,175,'Sport Coupe','250 six'),('gm:sbc307',1973,115,205,'Sport Coupe','307 V8, two-barrel'),(a15,1973,145,255,'Type LT (standard) / Sport Coupe','350 V8, two-barrel (L65)','The standard V8 with the Type LT.'),(a15,1973,175,260,'Sport Coupe / Type LT','350 V8, four-barrel (L48)'),
 (a14,1974,100,175,'Sport Coupe','250 six'),(a15,1974,145,250,'Sport Coupe / Type LT','350 V8, two-barrel (L65)','Not sold in California.'),(a15,1974,160,250,'Sport Coupe / Type LT','350 V8, four-barrel (LM1)','California only.'),(a15,1974,185,270,'Sport Coupe / Type LT','350 V8, four-barrel (L48)'),(a15,1974,245,280,'Z28','350 V8, four-barrel','Last Z28 until 1977.'),
 (a14,1975,105,185,'Sport Coupe','250 six'),(a14,1976,105,185,'Sport Coupe','250 six'),(b305,1976,140,245,'Sport Coupe / Type LT','305 V8, two-barrel (LG3)','First year for the 305.'),
 (a14,1977,110,195,'Sport Coupe / Type LT','250 six',CA%'90 hp and 180 lb-ft'),
 (a14,1978,110,195,'Sport Coupe / Rally Sport / Type LT','250 six',CA%'90 hp and 175 lb-ft'),(b305,1978,145,245,'Sport Coupe / Rally Sport / Type LT','305 V8, two-barrel (LG3)',CA%'135 hp and 240 lb-ft'),(a15,1978,170,270,'Sport Coupe / Rally Sport / Type LT','350 V8, four-barrel (LM1)',CA%'160 hp and 260 lb-ft'),
 (a14,1979,115,200,'Sport Coupe / Rally Sport / Berlinetta','250 six','Last year for the inline six. '+CA%'90 hp and 175 lb-ft'),(b305,1979,130,245,'Sport Coupe / Rally Sport / Berlinetta','305 V8, two-barrel (LG3)',CA%'125 hp and 235 lb-ft'),(a15,1979,170,270,'Sport Coupe / Rally Sport / Berlinetta','350 V8, four-barrel (LM1)',CA%'165 hp and 260 lb-ft'),(a15,1979,175,270,'Z28','350 V8, four-barrel',CA%'170 hp and 265 lb-ft'),
 ('gm:v6229',1980,115,175,'Sport Coupe / Rally Sport / Berlinetta','229 V6'),('gm:buick231',1980,110,190,'Sport Coupe / Rally Sport / Berlinetta','231 V6','California only.'),('gm:sbc267',1980,120,215,'Sport Coupe / Rally Sport / Berlinetta','267 V8, two-barrel'),(b305,1980,155,240,'Sport Coupe / Rally Sport / Berlinetta','305 V8, four-barrel (LG4)',CA%'155 hp and 230 lb-ft'),(b305,1980,165,245,'Z28 (California)','305 V8, four-barrel (LG4)','Standard in the California Z28 for the first time.'),(a15,1980,190,280,'Z28','350 V8, four-barrel (LM1)','The strongest since 1974.'),
 ('gm:v6229',1981,110,170,'Sport Coupe / Berlinetta','229 V6'),('gm:buick231',1981,110,190,'Sport Coupe / Berlinetta','231 V6','California only.'),('gm:sbc267',1981,115,200,'Sport Coupe / Berlinetta','267 V8, two-barrel'),(b305,1981,150,240,'Sport Coupe / Berlinetta','305 V8, four-barrel (LG4)')]
R([(r[0],r[1],r[2],r[3],r[4],r[5],r[6] if len(r)>6 else '',TE(r[1])) for r in L])
for e,y,h,t in((a15,1973,245,280),(a15,1975,145,250),(a15,1975,155,250),(a15,1981,175,275)): fill(e,y,h,t,TE(y),'Teufert.net')
P=lambda n:'{:,}'.format(n)
for y,n,x in((1973,96751,'32,327 of them were the new Type LT'),(1974,151008,'48,963 were the Type LT'),(1975,145770,'39,843 were the Type LT. There was no Z28'),(1976,182959,'52,421 were the Type LT'),(1977,218853,'14,349 were the returning Z28'),(1978,272631,'54,907 were the Z28 and 17,598 had the Rally Sport package'),(1979,282571,'84,877 were the Z28, 67,236 the new Berlinetta and 19,101 the Rally Sport'),(1980,152005,'45,137 were the Z28, 26,679 the Berlinetta and 12,015 the Rally Sport'),(1981,126139,'43,272 were the Z28 and 20,253 the Berlinetta')):
    yn(y,y,'%s Camaros were built. %s.'%(P(n),x),TE(y))
yn(1974,1974,'Larger bumpers take the length from 188.5 to 195.4 inches.',TE(1974))
yn(1980,1980,'California Z28s switch to a 165 hp 305, while the 350 elsewhere goes up to 190 hp.',TE(1980))
tr([('Rally Sport',1978,1980,'Offered on the Sport Coupe, and in 1978 on the Type LT too.',TE(1978))])
TG=lambda y:'https://www.thirdgen.org/%d-pontiac-firebird/'%y
C83='https://www.thirdgen.org/1983-chevy-camaro/'
on(CH+'Camaro','Chevrolet_Camaro_(third_generation)')
yn(1983,1983,'154,831 were built: 63,806 Sport Coupes, 27,925 Berlinettas and 62,650 Z28s.',C83)
tp='gm:tpi';l03='gm:l03';l69='gm:l69';v28='gm:gm60v6';id4='gm:ironduke'
fill(tp,1987,190,295,TG(1987),'ThirdGen.org');fill(tp,1987,215,295,TG(1987),'ThirdGen.org');fill(b305,1982,145,240,TG(1982),'ThirdGen.org')
IZ='Z28 / IROC-Z'
R([(b305,1986,155,245,'Sport Coupe / Berlinetta','5.0L V8, four-barrel (LG4)','',TG(1986)),(tp,1986,190,285,IZ,'5.0L TPI V8 (LB9), automatic','',TG(1986)),(b305,1987,165,245,'LT','5.0L V8, four-barrel (LG4), automatic','',TG(1987)),(b305,1987,170,250,IZ,'5.0L V8, four-barrel (LG4)','Last year for a carburetor.',TG(1987)),
   (tp,1989,195,295,'IROC-Z','5.0L TPI V8 (LB9), automatic','',TG(1989)),(tp,1989,220,290,'IROC-Z','5.0L TPI V8 (LB9), manual','',TG(1989)),(tp,1989,240,345,'IROC-Z','5.7L TPI V8 (L98), automatic, performance axle (G92)','',TG(1989)),(tp,1990,230,300,'IROC-Z','5.0L TPI V8 (LB9), manual, performance axle (G92)','',TG(1990)),(tp,1991,230,300,'Z28','5.0L TPI V8 (LB9), manual, performance axle (G92)','',TG(1991)),(tp,1992,230,300,'Z28','5.0L TPI V8 (LB9), manual, performance axle (G92)','',TG(1992))])
differ(tp,1986,190,"Wikipedia's text and ThirdGen.org's table both give the 1986 TPI 305 190 hp. Wikipedia's own table keeps the 1985 figure of 215 hp.")
tm([(EP,'TPI',"Tuned Port Injection: long intake runners and an injector for each cylinder. It came on the 305 (LB9) from 1985 and the 350 (L98) from 1987.",TG(1987)),
    (DT,'G92','The performance axle option. On 1989 and later five-speed TPI 305 cars it went with the freer-breathing 230 hp version.',TG(1989)),
    (EP,'LG4, L69, LB9, L98, L03',"The V8 order codes of 1982 to 1992. LG4 is the ordinary four-barrel 305, L69 the high-output 305, LB9 the injected 305, L98 the injected 350 and L03 the simpler throttle-body 305.",TG(1988)),
    (NH,'LT, LM1, L48, L65',"Second-generation names. Type LT was the luxury model of 1973 to 1978. L65 is the two-barrel 350, LM1 and L48 the four-barrel ones.",TE(1974))])
# ---------------------------------------------------------------- Firebird 1982-92
on('gm|Pontiac|Firebird','Pontiac_Firebird_(third_generation)')
TN="ThirdGen.org says of its 1992 table that these are Camaro ratings and that the Firebird's intake costs it about 5 to 10 hp."
F_='Firebird';FT='Formula / Trans Am';G3='Formula / Trans Am / GTA'
L=[(id4,1984,92,134,F_,'2.5L four'),(v28,1984,107,145,'Firebird / S/E','2.8L V6, two-barrel'),(b305,1984,150,240,'S/E / Trans Am','5.0L V8, four-barrel (LG4)'),
 (id4,1985,88,132,F_,'2.5L four','Last year for the four.'),(b305,1985,155,245,'Firebird / S/E / Trans Am','5.0L V8, four-barrel (LG4)'),(l69,1985,190,240,'Trans Am','5.0L H.O. V8 (L69), manual'),
 (v28,1986,135,160,'Firebird / S/E','2.8L V6, fuel injected (LB8)','Now the standard engine.'),(b305,1986,155,245,'Firebird / S/E','5.0L V8, four-barrel (LG4)'),(b305,1986,165,250,'Trans Am','5.0L V8, four-barrel (LG4)'),(l69,1986,190,240,'Trans Am','5.0L H.O. V8 (L69)','Only 26 were built.'),(tp,1986,190,285,'Trans Am','5.0L TPI V8 (LB9), automatic',TN),
 (v28,1987,135,160,F_,'2.8L V6, fuel injected (LB8)'),(b305,1987,165,245,F_,'5.0L V8, four-barrel (LG4), automatic'),(b305,1987,170,250,'Firebird / Formula / Trans Am','5.0L V8, four-barrel (LG4)','Last year for a carburetor.'),(tp,1987,190,295,G3,'5.0L TPI V8 (LB9), automatic',TN),(tp,1987,215,295,G3,'5.0L TPI V8 (LB9), manual',TN),(tp,1987,225,330,G3,'5.7L TPI V8 (L98), automatic',TN),
 (tp,1988,195,295,FT,'5.0L TPI V8 (LB9), automatic',TN),(tp,1988,220,290,G3,'5.0L TPI V8 (LB9), manual',TN),(tp,1988,230,330,G3,'5.7L TPI V8 (L98), automatic',TN),
 (v28,1989,135,160,F_,'2.8L V6, fuel injected (LB8)'),(l03,1989,170,255,'Firebird / Formula / Trans Am','5.0L V8, throttle-body injection (L03)'),(tp,1989,195,295,FT,'5.0L TPI V8 (LB9), automatic',TN),(tp,1989,220,290,FT,'5.0L TPI V8 (LB9), manual',TN),(tp,1989,230,300,G3,'5.0L TPI V8 (LB9), manual, performance axle (G92)',TN),(tp,1989,230,330,FT,'5.7L TPI V8 (L98), automatic',TN),(tp,1989,240,345,G3,'5.7L TPI V8 (L98), automatic, performance axle (G92)',TN),
 (v28,1990,140,180,F_,'3.1L V6 (LH0)'),(l03,1990,170,255,'Firebird / Formula','5.0L V8, throttle-body injection (L03)'),(tp,1990,210,285,G3,'5.0L TPI V8 (LB9)',TN),(tp,1990,230,300,FT,'5.0L TPI V8 (LB9), manual, performance axle (G92)',TN),(tp,1990,245,345,G3,'5.7L TPI V8 (L98), automatic',TN),
 (v28,1991,140,185,F_,'3.1L V6 (LH0)'),(l03,1991,170,255,'Firebird / Formula','5.0L V8, throttle-body injection (L03)'),(tp,1991,205,285,G3,'5.0L TPI V8 (LB9)',TN),(tp,1991,230,300,G3,'5.0L TPI V8 (LB9), manual, performance axle (G92)',TN),(tp,1991,245,345,G3,'5.7L TPI V8 (L98), automatic',TN),
 (l03,1992,170,255,'Firebird / Formula','5.0L V8, throttle-body injection (L03)'),(tp,1992,205,285,G3,'5.0L TPI V8 (LB9)',TN),(tp,1992,230,300,G3,'5.0L TPI V8 (LB9), manual, performance axle (G92)',TN),(tp,1992,245,345,G3,'5.7L TPI V8 (L98), automatic',TN)]
R([(r[0],r[1],r[2],r[3],r[4],r[5],r[6] if len(r)>6 else '',TG(r[1])) for r in L])
R([(tp,(1991,1992),350,390,'Formula Firehawk (built by SLP)','5.7L TPI V8, modified by SLP','')])
fill(v28,1982,102,142,TG(1982),'ThirdGen.org');fill(l03,1988,170,255,TG(1988),'ThirdGen.org')
fill(id4,1982,90,132,TG(1982),'ThirdGen.org');fill('gm:lu5',1982,165,240,TG(1982),'ThirdGen.org');fill(l69,1984,190,240,TG(1984),'ThirdGen.org');fill(v28,1985,135,165,TG(1985),'ThirdGen.org')
differ(tp,1985,210,"Wikipedia gives the Trans Am's TPI 305 210 hp. ThirdGen.org's text and table say 215 hp / 275 lb-ft, which is the Camaro rating.")
differ(tp,1986,190,"Wikipedia says sources split between 210 hp and 190 hp for 1986. ThirdGen.org's table gives 190 hp / 285 lb-ft.")
differ(tp,1987,215,"ThirdGen.org's table gives the manual TPI 305 215 hp and the automatic 190 hp. Wikipedia gives the engine 205 hp in the 1987 Firebird.")
differ(tp,1987,225,"ThirdGen.org gives the first TPI 350 225 hp / 330 lb-ft. Wikipedia gives it 215 hp in the Firebird.")
differ(tp,1989,230,"With the dual-converter exhaust (N10), Wikipedia gives the TPI 305 225 hp. ThirdGen.org's table gives 230 hp / 300 lb-ft.")
differ(tp,1989,240,"With the dual-converter exhaust (N10), Wikipedia gives the TPI 350 235 hp. ThirdGen.org's table gives 240 hp / 345 lb-ft.")
WT='w'
tr([('S/E',1982,1986,'The luxury Firebird of the early third generation. It could be loaded with nearly every Trans Am option.',TG(1982)),('GTA',1987,1992,'The top Trans Am, in full the Trans Am GTA. It added gold 16-inch diamond-spoke wheels, seats with inflatable lumbar and side bolsters and body-color ground effects.',TG(1987)),
    ('Recaro Trans Am',1982,1984,'Black and gold, with Recaro seats and WS6 suspension. 2,000 were built for 1982 and 1,321 for 1984.',TG(1984)),('15th Anniversary Trans Am',1984,1984,'1,500 built in white and blue, with the first 16-inch wheels on this generation, a gray and white leather Recaro interior and T-tops.',TG(1984)),
    ('GTA Notchback',1988,1988,'A GTA option that swaps the big glass hatch for a fiberglass lid with a small upright window. 718 were built for 1988.',TG(1988)),('1LE',1988,1992,'The factory road-racing package. Only a handful were built: 3 for 1988, 26 for 1989, 4 for 1990, 52 for 1991 and 31 for 1992.',TG(1989)),
    ('Firehawk',1991,1992,'A Formula rebuilt by SLP with a 350 hp TPI 350 and a six-speed ZF manual.',TG(1992)),('Convertible',1991,1992,'The factory convertible returned for 1991, converted by ASC.',TG(1991))])
for y,t in((1982,'116,364 were built: 41,683 base cars, 21,719 S/Es and 52,962 Trans Ams.'),(1984,'128,304 were built: 62,621 base cars, 10,309 S/Es and 55,374 Trans Ams.'),(1985,'95,880 were built, 44,028 of them Trans Ams. All get a new nose and dashboard.'),(1986,'110,465 were built, 48,870 of them Trans Ams. A center high brake lamp is added and the V6 becomes the standard engine.'),
 (1987,'88,612 were built, with 13,164 of the reborn Formula and 11,102 of the new Trans Am GTA. The 5.7L TPI V8 arrives.'),(1988,'62,445 were built. The throttle-body L03 replaces the last carbureted V8.'),(1989,'64,409 were built. Rear shoulder belts and a chip-in-key theft system are added. Four-wheel-disc cars get bigger rotors.'),(1990,'A short model year of 20,553 cars. A driver airbag becomes standard.'),
 (1991,'51,184 were built. The nose is restyled after the Banshee show car, and the convertible returns.'),(1992,'27,569 were built. Last year of the third generation.')): yn(y,y,t,TG(y))
tm([(EP,'TPI',"Tuned Port Injection: long intake runners and an injector for each cylinder. The 305 (LB9) had it from 1985 and the 350 (L98) from 1987.",TG(1987)),
    (DT,'WS6','The handling package: four-wheel disc brakes, stiffer springs, thicker sway bars and quicker steering. It began on the S/E and Trans Am.',TG(1982)),
    (DT,'G92 and N10','G92 is the performance axle. N10 is the dual-converter exhaust that freed up extra power on some TPI cars from 1989.',TG(1991)),
    (NH,'GTA','Short for Gran Turismo Americano, the top Trans Am from 1987.'),
    (EP,'LG4, L69, LB9, L98, L03',"The V8 order codes. LG4 is the ordinary four-barrel 305, L69 the high-output 305, LB9 the injected 305, L98 the injected 350 and L03 the throttle-body 305.",TG(1988))])
# ---------------------------------------------------------------- Buick Regal and Grand National
b38='gm:b38t'
RG=[(b38,(1984,1985),200,300,'Grand National / T-Type','3.8L turbo V6, sequential injection'),(b38,1986,235,330,'Grand National / T-Type','3.8L intercooled turbo V6'),(b38,1987,245,355,'Grand National / Turbo T / WE4 / Limited','3.8L intercooled turbo V6'),(b38,1987,276,360,'GNX','3.8L intercooled turbo V6, finished by McLaren/ASC','The article says the true output was closer to 300 hp and 420 lb-ft.')]
on('gm|Buick|Regal','Buick_Regal');R(RG)
fill('gm:buick231t',1983,180,280,W+'Buick_Regal',"Wikipedia's Buick Regal article")
fill('gm:l67',1997,240,280,cc('buick-regal-1997/specs/103484'),CC)
differ('gm:l36',1999,200,"KBB's 1999 and 2000 pages print 200 hp / 225 lb-ft for the LS. Cars.com's 1999 LS page prints 195 hp / 220 lb-ft, the 1998 figure.")
tr([('Grand National',1982,1987,'Named after the NASCAR series Buick had been winning. The 1982 cars were gray. From 1984 it came only in black, with a turbo V6. None for 1983.'),('T-Type',1983,1986,'The turbo Regal without the Grand National paint. It replaced the Sport Coupe.'),
    ('Turbo T',1987,1987,'The 1987 sport package that replaced the T-Type.'),('WE4',1987,1987,'A lighter Turbo T with aluminum rear drums and bumper supports. 1,547 were built.'),('GNX',1987,1987,'547 Grand Nationals reworked by McLaren and ASC, with a bigger turbocharger, a new rear axle setup, fender vents and black mesh wheels.')])
yn(1984,1984,'The Grand National returns in all-black paint with a sequentially injected turbo V6. 2,000 were built.');yn(1986,1986,'An air-to-air intercooler takes the turbo V6 to 235 hp. 5,512 Grand Nationals and 2,384 T-Types were built.')
yn(1987,1987,'Last rear-wheel-drive Regal. The turbo engine becomes available on any Regal, even the Limited, and 27,590 turbo cars were built.')
on('gm|Buick|Grand National','Buick_Regal');R([RG[0][:4]+('Grand National',RG[0][5])])
core.ABOUT['gm|Buick|Grand National']={'s':"The black turbocharged Regal of 1984 to 1987, and the 1982 special that came before it.",'note':"It was always a Regal, so the Regal page lists it too. (Wikipedia)",'g':[['1982','First cars','Charcoal and silver, most with a 4.1L V6'],['1984–1985','All black','200 hp turbo V6'],['1986–1987','Intercooled','235, then 245 hp; GNX 276 hp']]}
yn(1984,1984,'All-black paint and a fuel-injected turbo V6. 2,000 were built.');yn(1986,1986,'An intercooler adds 35 hp. 5,512 were built.');yn(1987,1987,'Up 10 hp again. 547 cars became the GNX.')
tr([('Grand National',1984,1987,'The regular model, in black only.'),('GNX',1987,1987,'547 cars reworked by McLaren and ASC, rated at 276 hp.')])
tm([(NH,'Grand National','Named after the NASCAR Winston Cup Grand National Series, where Buick won the Manufacturers Cup in 1981 and 1982.'),(NH,'GNX','Grand National Experimental, the last and quickest version.')])
# ---------------------------------------------------------------- other GM cars
on(CH+'Malibu','Chevrolet_Malibu')
R([('gm:v3100',(2000,2003),170,190,'Base / LS','3.1L V6','The stronger engine arrived during the 1999 model year and became the only one for 2000.')])
yn(2000,2000,'New grille with a chrome center bar. The V6 becomes the only engine.')
on(CH+'Impala');fill('gm:l36',2000,200,225,cc('chevrolet-impala-2000/specs/11070'),CC)
on(CH+'Monte Carlo');fill('gm:lq1',1997,215,220,cc('chevrolet-monte_carlo-1997/specs/103533'),CC);fill('gm:l36',2000,200,225,cc('chevrolet-monte_carlo-2000/specs/11068'),CC)
on('gm|Pontiac|Grand Prix');fill('gm:v3100',1997,160,185,cc('pontiac-grand_prix-1997/specs/104172'),CC)
NS=W+'Northstar_engine_series';NW="Wikipedia's Northstar engine article"
on('gm|Cadillac|Eldorado');fill('gm:ld8',1994,295,290,NS,NW);fill('gm:ld8',1995,300,295,NS,NW)
on('gm|Cadillac|Seville');fill('gm:ld8',1995,300,295,NS,NW)
on(CH+'Monza')
VG=W+'Chevrolet_Vega';VW_="Wikipedia's Chevrolet Vega article"
for y,h,t in((1975,78,120),(1975,87,122),(1976,70,120),(1976,84,122)): fill('gm:vega23',y,h,t,VG,VW_)
on(CH+'Caprice','Chevrolet_Caprice')
XG='The gross figure. 1971 was the one year Chevrolet quoted both ways.'
R([('gm:sbc400',1971,255,390,'Caprice','400 V8, two-barrel (gross)'),('gm:atlas16',1971,300,400,'Caprice','402 V8 (Turbo-Jet 400), four-barrel (gross)'),('gm:ls5c3',1971,365,465,'Caprice','454 V8, four-barrel (gross)')],b='g')
CW=W+'Chevrolet_Caprice';CN="Wikipedia's Chevrolet Caprice article"
fill('gm:sbc400',1972,170,325,CW,CN);fill('gm:atlas16',1972,210,320,CW,CN);fill('gm:ls5c3',1972,230,360,CW,CN)
eng('gm','saab900v6','2.5L V6 (Saab 900)','2.5 V6','V6','g','The V6 option in the second-generation Saab 900, sold with an automatic.')
on('gm|Saab|900');R([('gm:saab900v6',1997,170,167,'SE V6','2.5L V6, automatic','',cc('saab-900-1997/specs/104216'))])
fill('gm:saab20t',1994,185,194,cc('saab-900-1997/specs/104215'),CC)
on('checker|Checker|Marathon');fill(a14,1965,140,220,W+'Chevrolet_Turbo-Thrift_engine',"Wikipedia's Turbo-Thrift engine article")
on('stellantis|AMC|Javelin');fill('stellantis:amcv8',1970,325,425,W+'AMC_Javelin',"Wikipedia's AMC Javelin article")
# ---------------------------------------------------------------- Lincoln Continental
on('ford|Lincoln|Continental');mel='ford:mel430';CN6='https://carnut.com/specs/gen/linc60.html'
fill(mel,1961,300,465,'https://www.topspeed.com/cars/lincoln/1961-lincoln-continental-ar15800.html','TopSpeed')
for y,h,t in((1964,320,465),(1965,320,465),(1966,340,485),(1967,340,485),(1968,340,485)): fill(mel,y,h,t,CN6,'Carnut')
fill('ford:v460',1968,365,500,CN6,'Carnut');fill('ford:v460',1972,212,342,'https://www.jegs.com/tech-articles/the-ford-460-big-block-engine-guide-for-optimal-horsepower-torque/','JEGS')
R([('ford:v460',1969,365,500,'Sedan / Hardtop Coupe','460 V8, four-barrel','',CN6,'g')])
for y,h in((1961,300),(1962,300),(1963,320)): differ(mel,y,h,"ConceptCarz lists %d hp for %d. Carnut's table lists the 430 at 315 hp / 465 lb-ft for every year from 1960 to 1963%s."%(h,y,', while TopSpeed also gives the 1961 car 300 hp' if y==1961 else ''))
# ---------------------------------------------------------------- Ford cars
on(F+'Thunderbird','Ford_Thunderbird_(ninth_generation)')
R([('ford:essex38',1983,110,0,'Base / Heritage','3.8L V6'),(w50,1983,140,0,'Base / Heritage','5.0L V8'),('ford:lima23t',(1985,1986),155,0,'Turbo Coupe','2.3L turbo four'),('ford:lima23t',(1987,1988),150,0,'Turbo Coupe','2.3L intercooled turbo four, automatic','Turbo boost was cut to protect the transmission.')])
tr([('Turbo Coupe',1983,1988,'The performance Thunderbird, with a turbo four, a five-speed manual and a limited-slip differential.'),('Heritage',1983,1983,'The dressier version, renamed élan for 1984.'),('élan',1984,1986,'The dressier version, called Heritage in 1983.'),('Fila',1984,1984,'Two-tone white and gray with red and blue pinstripes, a white leather interior and Fila badges.'),('30th Anniversary Edition',1985,1985,'Unique blue paint and stripes on a loaded car. Most had the 5.0L V8.')])
yn(1983,1983,'Smooth new body, down in size. The Turbo Coupe brings the first manual transmission since 1960.');yn(1984,1984,'The Turbo Coupe can be had with a three-speed automatic. The Heritage becomes the élan.');yn(1985,1985,'New instrument panel, grille and taillamps. The Turbo Coupe goes up to 155 hp.')
yn(1987,1987,'The Turbo Coupe gains an intercooler, antilock disc brakes and automatic ride control. It was the Motor Trend Car of the Year.')
on(F+'Mustang','Ford_Mustang_(second_generation)')
tr([('King Cobra',1978,1978,'A V8-only limited edition of 4,313 cars, with a deep air dam, stripes and a cobra decal on the hood.')]);yn(1978,1978,'Last year of the Mustang II, marked by the King Cobra.')
on(F+'Falcon','Ford_Falcon_(North_America)');yn(1962,1962,'New grille, front bumper and taillights give it a more angular look.')
on('stellantis|Plymouth|Valiant','Plymouth_Valiant');yn(1962,1962,'The instrument cluster is new, with an asymmetric layout.')
on('gm|Buick|Skylark','Buick_Skylark')
yn(1962,1962,'The Skylark becomes a model of its own, as a convertible or a pillarless hardtop. Its 215 V8 makes 190 hp.');yn(1963,1963,'Boxier new sheet metal adds five inches of length. The 215 V8 rises to 200 hp.')
DA='stellantis|Dodge|Dart (classic A-body)';on(DA,'Dodge_Dart');a17='stellantis:atlas17'
R([(a17,(1964,1965),180,0,'Dart','273 V8, two-barrel'),(a17,1965,235,0,'Dart / GT / Charger 273','273 V8, four-barrel')],b='g')
tr([('Charger 273',1965,1965,'Yellow Dart GT hardtops with black interiors and the four-barrel 273. They were the first Dodges to wear the Charger name.'),('D-Dart',1966,1966,'A Dart GT built for D/Stock drag racing, with its 273 tuned to 275 hp.')])
yn(1964,1964,'The 273 V8 joins the two slant sixes, a little into the model year. Last year for the push-button automatic.');yn(1965,1965,'A 235 hp four-barrel version of the 273 is new.')
tm([(EP,'Commando and Charger 273','The same four-barrel 273 V8. Plymouth sold it as the Commando and Dodge as the Charger.')])
# ---------------------------------------------------------------- Honda, Mazda, Mitsubishi, Subaru, Suzuki, Toyota
HN='https://hondanews.com/en-US/honda-automobiles/releases/'
H4=HN+'release-5b0124065ec8cad213f5b7004c34c996-1998-honda-accord-sedan-specifications';H6=HN+'release-64e45b2dccf777411b57bd004c34c996-1998-honda-accord-v-6-sedan-specifications'
on('honda|Honda|Accord');R([('honda:f23',1998,150,152,'LX / EX','2.3L VTEC four','',H4)]);fill('honda:j30na',1998,200,195,H6,'Honda')
on('mazda|Mazda|MX-6');MX=W+'Mazda_MX-6'
for y in(1993,1997): fill('mazda:millenia25',y,164,160,MX,"Wikipedia's Mazda MX-6 article")
differ('mazda:millenia25',1996,160,"KBB's 1996 page prints 160 hp / 156 lb-ft. Wikipedia's table gives 164 hp / 160 lb-ft for 1993 to 1997, though its text says power fell to 160 hp after 1995.")
on('mazda|Mazda|626');differ('mazda:mazda20fs',1997,114,"KBB's 1997 page prints 114 hp for the 2.0L four. Cars.com's 1997 LX page prints 118 hp / 127 lb-ft.")
on('mitsubishi|Mitsubishi|Mirage');fill('mitsubishi:mir15',1998,92,93,cc('mitsubishi-mirage-1998/specs/105507'),CC)
on('suzuki|Suzuki|Sidekick');fill('suzuki:j18a',1996,120,114,cc('suzuki-sidekick-1997/specs/104283'),CC)
on('toyota|Toyota|Solara');fill('toyota:1mzfe',1999,200,214,cc('toyota-camry_solara-1999/specs/107345'),CC)
C1='https://www.cars101.com/'
on('subaru|Subaru|Legacy');fill('subaru:ej25',1996,155,140,C1+'subaru_legacy_archive95_97.html','Cars101');fill('subaru:ej25',1997,165,162,C1+'subaru_legacy_archive98_99.html','Cars101')
on('subaru|Subaru|Impreza');fill('subaru:ej22',1995,135,140,C1+'impreza_archive93_96.html','Cars101');fill('subaru:ej25',1998,165,162,C1+'impreza_archive97-99.html','Cars101')
R([('subaru:ej25',1999,165,166,'2.5 RS','2.5L Phase II boxer four','Shares its engine with the 1999 Forester.',C1+'impreza_archive97-99.html',None,1)])
yn(1999,1999,'The 2.5 RS moves to the Phase II engine shared with the Forester.',C1+'impreza_archive97-99.html')
# ---------------------------------------------------------------- Volkswagen
VK='vw|Volkswagen|';i4='vw:i420';td='vw:tdi19';t18='vw:ea113_18t';vr='vw:vr628'
def vc(m,y,i): return cc('volkswagen-%s-%d/specs/%d'%(m,y,i))
on(VK+'Golf');R([(i4,1997,115,122,'GL','2.0L four','',vc('golf',1997,104391)),(td,1999,90,155,'GL TDI','1.9L turbo-diesel four','',vc('golf',1999,107446))])
fill(td,2000,90,155,vc('golf',2000,7651),CC);fill(t18,2000,150,155,vc('golf',2000,7657),CC)
on(VK+'Jetta');R([(td,1997,90,149,'TDI','1.9L turbo-diesel four','',vc('jetta',1997,104424)),(i4,1999,115,122,'GL / Wolfsburg','2.0L four','',vc('jetta',1999,107427)),(vr,1999,174,181,'GLS V6','2.8L VR6','The new, fourth-generation body. The last GLX of the old body made 172 hp.',vc('jetta',1999,107440)),(t18,2000,150,155,'GLS Turbo','1.8L turbo four','',vc('jetta',2000,7685))])
fill(td,1998,90,149,vc('jetta',1998,105879),CC);fill(td,2000,90,155,vc('jetta',2000,7679),CC);fill(vr,1995,172,173,vc('jetta',1997,104419),CC)
differ(td,1999,90,"KBB's 1999 page prints 90 hp / 149 lb-ft, the older engine's figure. Cars.com's 1999 GL TDI page prints 90 hp / 155 lb-ft.")
on(VK+'Passat');fill(vr,1997,172,173,vc('passat',1997,104439),CC);fill('vw:v628',1998,190,206,vc('passat',1998,105891),CC);fill(td,1998,90,155,vc('passat',1998,105897),CC)
on(VK+'New Beetle');fill(td,1998,90,149,vc('new_beetle',1998,105848),CC);fill(t18,1999,150,162,vc('new_beetle',1999,107402),CC)
R([(td,1999,90,155,'GLS TDI','1.9L turbo-diesel four','',vc('new_beetle',1999,107395),None,1)])
