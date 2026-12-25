# v238: American cars of the 1970s to 1990s, then disagreements between sources
from g2 import *
import g2,g1
SKIPPED=[]
def Q(L,b='n'):
    """like R, but leaves out a rating the atlas already has for one of those years, and fills its torque when it had none"""
    for r in L:
        a,z=(r[1],r[1]) if isinstance(r[1],int) else r[1];k=core.cur['key'];d=have(k,r[0],a,z,r[2])
        if d:
            SKIPPED.append((k,r[0],a,z,r[2],[(q[2],q[3],q[5]) for q in d]))
            for q in d:
                if r[3] and not q[5]: FIX.append([r[0],k,q[2],r[2],r[3],'u'+core.cur['wiki'],"Wikipedia's "+core.cur['wiki'].split('/wiki/')[1].replace('_',' ')+' article'])
            continue
        R([r],b)
C='gm|Chevrolet|'
sb='gm:atlas15';s3='gm:sbc305c';pv='gm:pontiacv8';ov='gm:oldsv8';bv='gm:buickv8';b2='gm:buick231';od='gm:oldsdiesel';lk='gm:lk0six'
eng('ford','bmwm21','2.4L BMW turbodiesel I6','','I6','d',"A BMW-built turbodiesel six that Ford offered in the Lincoln Continental for 1984 and 1985, in answer to the diesels sold by Cadillac and European makers.")
eng('gm','buick30','3.0L Buick V6 (LK9)','','V6','g',"A short-stroke version of the Buick V6. It was the small engine of GM's front-drive full-size cars in the mid-1980s.")
eng('gm','sbc265c','265 cu in Pontiac V8','','V8','g',"A small-bore version of Pontiac's 301 V8, made for fuel economy in 1980 and 1981.")
eng('gm','l99g2','4.3L L99 V8 (Caprice)','','V8','g',"A 263 cu in V8 that shared the LT1's outer dimensions. It was the standard engine in the 1994 to 1996 Caprice sedan.")
# ---------------------------------------------------------------- Caprice 1979-96
on(C+'Caprice','Chevrolet_Caprice')
CC='Caprice Classic';C6='Caprice / Caprice Classic'
Q([('gm:atlas14',1978,110,0,CC,'250 inline-six'),(s3,1978,145,0,CC,'305 V8, two-barrel'),(sb,1978,170,0,CC,'350 V8, four-barrel'),('gm:v6229',1980,115,175,CC,'229 V6'),
   (b2,(1980,1984),110,0,CC,'231 Buick V6, California'),('gm:sbc267',(1980,1982),115,0,CC,'267 V8'),(s3,1980,155,0,CC,'305 V8, four-barrel'),(od,(1980,1985),105,205,CC,'350 diesel V8'),
   ('gm:v6229',(1981,1984),110,0,CC,'229 V6'),(s3,1981,150,0,CC,'305 V8, four-barrel'),(s3,(1982,1984),145,0,CC,'305 V8, four-barrel'),
   ('gm:lb4',1985,130,210,CC,'4.3L V6'),(s3,1985,165,0,CC,'305 V8, four-barrel'),('gm:lb4',(1986,1990),140,0,C6,'4.3L V6'),(s3,1986,165,0,C6,'305 V8, four-barrel'),
   ('gm:olds307',(1986,1990),140,255,'Wagon','307 Oldsmobile V8'),(s3,(1987,1988),170,250,C6,'305 V8, four-barrel'),('gm:l03',(1989,1990),170,255,C6,'305 V8, fuel-injected'),
   (sb,1987,180,0,'9C1 police','350 V8, four-barrel'),('gm:l05',1989,190,0,'9C1 police','350 V8, fuel-injected'),
   ('gm:l03',(1991,1993),170,255,C6,'305 V8, fuel-injected'),('gm:l05',1991,195,295,'9C1 police','350 V8, fuel-injected'),('gm:lb4',(1992,1993),145,220,'9C6 taxi','4.3L V6'),('gm:l05',(1992,1993),180,300,'LTZ / Wagon','350 V8, fuel-injected'),('gm:l05',(1992,1993),205,300,'9C1 police','350 V8, fuel-injected'),
   ('gm:l99g2',(1994,1996),200,240,C6,'4.3L L99 V8'),('gm:lt1gen2',(1994,1996),260,330,C6+' / 9C1 police','5.7L LT1 V8')])
tr([('9C1',1986,1996,'The police package. Chevrolet sold it on the base Caprice, with heavier-duty parts and stronger engines.'),('9C6',1992,1993,'The taxi package, listed with the 4.3L V6.'),('LTZ',1991,1993,'A sportier sedan, listed with the 180 hp 350 V8 for 1992 and 1993.')])
yn(1980,1980,'The 229 V6 replaces the inline-six, a 267 V8 joins, and the wagon can have a diesel V8.');yn(1983,1983,'Only the four-door sedan and the eight-passenger wagon are sold.')
yn(1985,1985,'A fuel-injected 4.3L V6 replaces both 3.8L V6s.');yn(1986,1986,'First big restyle since 1980. The Impala name is dropped and the car becomes the base Caprice.')
yn(1989,1989,'The 305 V8 gets throttle-body fuel injection.');yn(1994,1994,'Two new V8s arrive: a 200 hp 4.3L and a 260 hp LT1 related to the Corvette engine.')
# ---------------------------------------------------------------- Monte Carlo 1974-88
on(C+'Monte Carlo','Chevrolet_Monte_Carlo');MC='Monte Carlo / Landau'
Q([('gm:sbc400',1974,150,0,MC,'400 V8, two-barrel'),('gm:sbc400',1974,180,0,MC,'400 V8, four-barrel'),('gm:ls4bb',1974,235,0,MC,'454 V8'),(sb,1975,145,0,MC,'350 V8, two-barrel'),(sb,1975,155,0,MC,'350 V8, four-barrel, California'),('gm:sbc400',1975,175,0,MC,'400 V8'),('gm:ls4bb',1975,215,0,MC,'454 V8'),
   (sb,1976,145,0,MC,'350 V8, two-barrel'),(sb,1976,165,0,MC,'350 V8, four-barrel, California'),('gm:sbc400',1976,175,0,MC,'400 V8'),(sb,1977,170,0,MC,'350 V8, four-barrel'),(s3,1979,140,0,MC,'305 V8, two-barrel'),
   ('gm:buick231t',(1980,1981),170,0,'Monte Carlo Turbo','231 Buick turbo V6'),(s3,1980,155,0,MC,'305 V8, four-barrel'),(s3,1983,150,0,'Monte Carlo','305 V8, four-barrel'),('gm:l69',1983,175,0,'SS','305 high-output V8'),(s3,1985,165,0,'Monte Carlo','305 V8, four-barrel'),('gm:l69',(1984,1985),180,0,'SS','305 high-output V8'),('gm:lb4',1985,130,0,'Monte Carlo','4.3L V6')])
CZ('s27833',[(0,s3,MC,'305 V8, two-barrel')])
yn(1980,1980,"A turbocharged Buick V6 with 170 hp is a new option. Chevrolet built 13,839 turbo Monte Carlos that year.");yn(1983,1983,'The Monte Carlo SS returns after twelve years, with a 175 hp 305 V8.');yn(1985,1985,'The 4.3L V6 becomes the base engine, and the regular 305 V8 rises to 165 hp.')
# ---------------------------------------------------------------- Regal 1978-97
on(BU+'Regal','Buick_Regal')
Q([('gm:buick231t',1978,150,0,'Sport Coupe','231 turbo V6, two-barrel'),('gm:buick231t',1978,165,0,'Sport Coupe','231 turbo V6, four-barrel'),('gm:buick231t',(1979,1981),170,0,'Sport Coupe','231 turbo V6'),('gm:buick231t',1982,175,275,'Sport Coupe / Grand National','231 turbo V6'),('gm:buick252',1982,125,205,'Grand National','252 V6'),('gm:buick231t',1983,180,0,'T-Type','231 turbo V6'),
   ('gm:gm60v6',(1988,1989),125,160,'Custom / Limited / Gran Sport','2.8L V6'),('gm:gm60v6',(1989,1993),140,180,'Custom / Limited / Gran Sport','3.1L V6'),(('gm:l27'),(1990,1991),170,220,'Custom / Limited / Gran Sport','3.8L V6'),('gm:v3100',(1994,1996),160,185,'Custom / Limited / Gran Sport','3.1L V6')])
tm([(NH,'Turbo Regal timeline',"The turbo V6 began at 150 or 165 hp in 1978, then made 170 from 1979, 175 in 1982, 180 in 1983 and 200 in the 1984 Grand National. The 1986 and 1987 cars added an intercooler, for 235 and then 245 hp.")])
yn(1978,1978,'First turbocharged Regal, the Sport Coupe.');yn(1982,1982,'First Grand National. 215 were built, most with a 125 hp 4.1L V6 and at least 35 with the turbo engine.');yn(1983,1983,'The T-Type replaces the Sport Coupe.');yn(1988,1988,'New front-wheel-drive Regal, sold only as a coupe, with a 2.8L V6.')
# ---------------------------------------------------------------- Grand Prix 1978-96
on(PO+'Grand Prix','Pontiac_Grand_Prix');GP='Grand Prix / LJ'
Q([(pv,1978,135,0,'LJ','301 V8, two-barrel'),(pv,1978,150,0,'SJ','301 V8, four-barrel'),(pv,1979,135,0,GP,'301 V8, two-barrel'),(pv,1979,150,0,'SJ','301 V8, four-barrel'),('gm:sbc265c',1980,125,0,'Grand Prix / LJ','265 V8'),(s3,1983,150,0,'Grand Prix / LJ / Brougham','305 Chevrolet V8'),(b2,1985,110,0,'Grand Prix / LE / Brougham','231 V6'),(s3,1985,150,0,'Grand Prix / LE / Brougham','305 Chevrolet V8'),
   ('gm:gm60v6',1988,130,170,'Base / LE / SE','2.8L V6'),('gm:gm60v6',(1989,1991),140,0,'Base / LE / SE','3.1L V6'),('gm:gm60v6',1989,205,0,'ASC/McLaren Turbo Coupe','3.1L turbo V6'),
   ('gm:lq1',1991,210,0,'GTP','3.4L twin-cam V6, five-speed manual'),('gm:lq1',1991,200,0,'GTP','3.4L twin-cam V6, four-speed automatic'),('gm:lq1',(1994,1995),210,0,'GTP / GT','3.4L twin-cam V6')])
tr([('2+2',1986,1986,'Built so that its aerodynamic nose and sloping rear glass could be used in NASCAR racing. Only 1,118 were made for 1986.'),('ASC/McLaren Turbo Coupe',1989,1990,'A limited edition with a turbocharged 3.1L V6. 749 were built for 1989.'),('Richard Petty Edition',1992,1992,"1,000 cars in red, white or blue with the 3.4L twin-cam V6 and the driver's signature on the badges.")])
yn(1980,1980,'A 265 V8 replaces the two-barrel 301, and automatic transmission becomes standard.');yn(1983,1983,'The gasoline V8 returns after a year away, now a 150 hp Chevrolet 305.');yn(1988,1988,'New front-wheel-drive Grand Prix with a 2.8L V6.');yn(1989,1989,'The 3.1L V6 replaces the 2.8L partway through the year, and antilock brakes are first offered.');yn(1991,1991,'The GTP replaces the Turbo Coupe.')
# ---------------------------------------------------------------- Grand Am 1973-80, 1992-94
on(PO+'Grand Am','Pontiac_Grand_Am');GA='Grand Am'
Q([(pv,1973,170,0,GA,'400 V8, two-barrel, single exhaust'),(pv,1973,200,0,GA,'400 V8, four-barrel, single exhaust','It came only with the four-speed manual.'),(pv,1973,230,0,GA,'400 V8, four-barrel, dual exhaust'),(pv,1973,250,0,GA,'455 V8, four-barrel, dual exhaust'),
   (pv,1974,175,0,GA,'400 V8, two-barrel, single exhaust'),(pv,1974,190,0,GA,'400 V8, two-barrel, dual exhaust'),(pv,1974,225,0,GA,'400 V8, four-barrel, dual exhaust'),(pv,1974,250,0,GA,'455 V8, four-barrel, dual exhaust'),(pv,1975,170,0,GA,'400 V8, two-barrel'),(pv,1975,185,0,GA,'400 V8, four-barrel'),(pv,1975,200,0,GA,'455 V8, four-barrel'),
   (pv,1978,140,0,GA,'301 V8, two-barrel'),(pv,1978,155,0,GA,'301 V8, four-barrel'),(s3,1978,135,0,GA,'305 Chevrolet V8, two-barrel, California'),(s3,1978,145,0,GA,'305 Chevrolet V8, four-barrel, California'),(b2,1979,115,0,GA,'231 Buick V6'),(pv,1979,135,0,GA,'301 V8, two-barrel'),(pv,1979,150,0,GA,'301 V8, four-barrel'),(s3,(1979,1980),160,0,GA,'305 Chevrolet V8, California'),(pv,1980,170,0,GA,'301 V8, four-barrel'),
   ('gm:quad4',1992,160,155,'SE / GT','2.3L Quad 4'),('gm:quad4',(1993,1994),155,155,'SE / GT','2.3L Quad 4'),('gm:quad4',1992,180,160,'GT','2.3L Quad 4 high-output'),('gm:quad4',(1993,1994),175,160,'GT','2.3L Quad 4 high-output'),('gm:b33',(1992,1993),150,185,'SE','3.3L V6'),('gm:v3100',(1994,1998),155,185,'SE / GT','3.1L V6')])
yn(1973,1973,'First Grand Am, with a choice of 400 and 455 V8s.');yn(1978,1978,'The name returns after two years away, with a 301 V8.');yn(1980,1980,'Last year of the rear-drive Grand Am. The 170 hp 301 V8 is the only engine outside California.')
# ---------------------------------------------------------------- Skylark 1971-91
on(BU+'Skylark','Buick_Skylark');SK='Skylark / Skylark Custom';S8='Skylark / Limited / Sport'
Q([('gm:atlas14',1971,145,0,'Skylark','250 inline-six',"The article does not say if this is gross or net.",None,'g'),(bv,1971,230,0,'Skylark 350','350 V8, two-barrel','The article does not say if this is gross or net.',None,'g'),(bv,1972,145,0,SK,'350 V8, two-barrel'),
   (b2,(1975,1976),110,0,'Skylark / S/R','231 V6'),(ov,(1975,1976),110,0,'Skylark / S/R','260 Oldsmobile V8'),(pv,1977,135,0,'Skylark / S/R','301 Pontiac V8'),(s3,1977,145,0,'Skylark / S/R','305 Chevrolet V8'),(sb,(1978,1979),170,0,'Skylark / S/R','350 Chevrolet V8'),
   ('gm:ironduke',(1980,1981),90,0,S8,'2.5L four'),('gm:gm60v6',(1980,1981),115,0,S8,'2.8L V6'),('gm:gm60v6',1982,135,0,S8,'2.8L high-output V6'),('gm:ln7',1986,125,0,'Custom / Limited','3.0L V6'),('gm:quad4',1988,150,0,'Custom / Limited','2.3L Quad 4'),('gm:b33',(1989,1991),160,0,'Custom / Limited / Luxury Edition','3.3L V6')])
yn(1980,1980,'New front-wheel-drive Skylark with a 90 hp four or a 115 hp V6.');yn(1986,1986,'The Skylark moves to the smaller N-body, with a 125 hp 3.0L V6 as the option.');yn(1988,1988,'The Somerset name is dropped, so the coupe is a Skylark too. The Quad 4 joins the list.')
# ---------------------------------------------------------------- Riviera
on(BU+'Riviera','Buick_Riviera');RV='Riviera'
Q([(bv,1970,370,0,'Riviera / GS','455 V8','The article gives 245 hp for the same engine in net terms.',None,'g'),(bv,1972,225,0,'Riviera','455 V8'),(bv,(1972,1973),250,0,'Riviera / GS','455 V8','For 1972 this is the GS engine; for 1973 it is the standard one.'),(bv,1974,230,0,'Riviera','455 V8'),(bv,1974,245,0,'Stage One','455 Stage One V8'),(bv,1975,205,0,'Riviera / GS','455 V8'),(ov,1978,185,0,'Riviera / LXXV','403 Oldsmobile V8'),(bv,1978,155,0,'Riviera / LXXV','350 V8'),(ov,(1977,1978),170,0,'Riviera','350 Oldsmobile V8, California'),
   ('gm:buick231t',1979,185,0,'S-Type','231 turbo V6'),('gm:olds307',1981,140,0,'Riviera','307 Oldsmobile V8'),('gm:buick252',1981,125,0,'Riviera','252 V6'),(od,(1981,1985),105,0,'Riviera','350 diesel V8'),
   (lk,1986,140,200,RV,'3.8L V6'),(lk,1987,150,200,RV,'3.8L V6'),(lk,(1988,1990),165,210,'Riviera','3.8L V6 (LN3)'),('gm:l27',1991,170,220,'Riviera','3.8L V6 (L27)')])
# ---------------------------------------------------------------- LeSabre, Electra
on(BU+'LeSabre','Buick_LeSabre');LS_='LeSabre / LeSabre Custom'
Q([('gm:nailhead',1961,235,0,'LeSabre','364 V8, regular-fuel version',"",None,'g'),('gm:nailhead',1961,250,0,'LeSabre','364 V8, two-barrel',"",None,'g'),('gm:nailhead',1961,300,0,'LeSabre','364 V8, four-barrel',"",None,'g'),('gm:buick300',(1964,1965),250,0,LS_,'300 V8, four-barrel',"",None,'g'),
   (bv,1966,260,0,LS_,'340 V8, four-barrel',"",None,'g'),(bv,(1968,1969),280,0,'LeSabre 400','350 V8, four-barrel',"",None,'g'),(bv,1970,260,0,LS_,'350 V8, two-barrel',"",None,'g'),(bv,1970,315,0,LS_,'350 V8, four-barrel, premium fuel',"",None,'g'),(bv,1971,230,0,LS_,'350 V8',"",None,'g'),(bv,1971,315,0,LS_,'455 V8',"",None,'g'),(bv,1972,160,0,LS_,'350 V8'),(bv,1972,250,0,LS_,'455 V8'),
   (lk,(1986,1987),150,0,'LeSabre Custom / Limited / T-Type','3.8L V6'),(lk,(1988,1990),165,0,'LeSabre Custom / Limited / T-Type','3.8L V6 (3800)'),('gm:l27',1991,170,0,'LeSabre Custom / Limited','3.8L V6 (3800)')])
on(BU+'Electra','Buick_Electra');EL='Electra 225 / Limited'
Q([(bv,(1972,1973),250,0,EL,'455 V8'),(bv,1974,230,0,EL,'455 V8'),('gm:buick30',1985,110,145,'Electra 300','3.0L V6'),(lk,1985,125,0,'Electra 380','3.8L V6'),(lk,(1986,1987),150,0,'Electra T-Type / Park Avenue','3.8L V6'),(lk,(1988,1990),165,210,'Electra T-Type / Park Avenue / Ultra','3.8L V6 (LN3)')])
tm([(NH,'300, 380 and 430','Numbers used on the 1985 Electra for its engines: 3.0 and 3.8 liter gasoline V6s and a 4.3 liter diesel V6. Buick dropped them for 1986, when the 3.8 became the only engine.')])
# ---------------------------------------------------------------- Oldsmobile 98 and 88
on(OL+'Ninety-Eight','Oldsmobile_98');N8='Regency / Regency Brougham'
Q([(ov,1968,365,0,'Luxury Sedan / Holiday','455 V8',"",None,'g'),(ov,1971,320,0,'Luxury / Holiday','455 V8',"",None,'g'),('gm:buick30',1985,110,145,'Regency','3.0L V6'),(lk,1985,125,195,N8,'3.8L V6'),('gm:lt7d',1985,85,165,N8,'4.3L diesel V6'),(lk,1986,140,200,N8,'3.8L V6'),(lk,(1987,1989),150,200,N8+' / Touring Sedan','3.8L V6'),(lk,1990,165,210,N8+' / Touring Sedan','3.8L V6 (LN3)'),('gm:l27',1991,170,0,'Regency / Touring','3.8L V6 (3800)'),('gm:l67s1',1992,205,0,'Touring Sedan','3.8L supercharged V6')])

on(OL+'Eighty-Eight','Oldsmobile_88');D8='Dynamic 88';DL='Delta 88 / Delta 88 Royale';rk='gm:rocket303'
Q([(rk,1957,277,0,'Golden Rocket 88','371 V8',"",None,'g'),(rk,1958,265,0,D8,'371 V8, two-barrel',"",None,'g'),(rk,1958,300,0,'Super 88','371 V8, four-barrel',"",None,'g'),(rk,1958,310,0,'Super 88','371 V8, J-2 triple two-barrel',"",None,'g'),(rk,1959,265,0,D8,'371 V8, two-barrel',"",None,'g'),(rk,1959,300,0,D8,'371 V8, four-barrel',"",None,'g'),(rk,(1959,1960),315,0,'Super 88','394 V8',"",None,'g'),(rk,1960,240,0,D8,'371 V8, regular-fuel version',"",None,'g'),
   (rk,1961,250,0,D8,'394 V8, two-barrel',"",None,'g'),(rk,1961,325,0,'Super 88','394 V8, four-barrel',"",None,'g'),(rk,1962,280,0,D8,'394 V8, two-barrel',"",None,'g'),(rk,1962,330,0,'Super 88','394 V8, four-barrel',"",None,'g'),
   (ov,1968,250,0,'Delmont 88','350 V8, two-barrel',"",None,'g'),(ov,1968,310,0,'Delmont 88 / Delta 88','455 V8',"",None,'g'),(ov,1968,390,0,'W-33 police option','455 V8',"",None,'g'),(ov,1969,250,355,'Delta 88','350 V8, two-barrel',"",None,'g'),
   (ov,1972,155,0,DL,'350 V8, two-barrel'),(ov,1972,250,0,DL,'455 V8, four-barrel'),(ov,1973,150,0,DL,'350 V8, two-barrel'),(ov,1973,215,0,DL,'455 V8, single exhaust'),(ov,1973,250,0,DL,'455 V8, dual exhaust'),(ov,1974,175,0,DL,'350 V8, four-barrel'),(pv,1975,170,0,DL,'400 Pontiac V8, two-barrel'),
   ('gm:olds307',1980,150,0,DL,'307 V8, four-barrel'),('gm:buick30',1986,125,0,'Delta 88 Royale / Royale Brougham','3.0L V6'),(lk,(1986,1987),150,0,'Delta 88 Royale / Royale Brougham','3.8L V6'),(lk,(1988,1991),165,0,'88 Royale / 88 Royale Brougham','3.8L V6 (3800)'),('gm:l27',(1992,1993),170,0,'Eighty Eight Royale / Royale LS','3.8L V6 (3800)'),('gm:l36',1995,205,0,'Eighty Eight Royale / LSS','3.8L V6 (3800)')])
# ---------------------------------------------------------------- Bonneville
on(PO+'Bonneville','Pontiac_Bonneville')
Q([(pv,1971,280,0,'Bonneville','455 V8, two-barrel',"",None,'g'),(pv,1971,325,0,'Bonneville','455 V8, four-barrel',"",None,'g'),(pv,1972,185,0,'Bonneville','455 V8, two-barrel'),(pv,1972,250,0,'Bonneville','455 V8, four-barrel'),(pv,(1974,1976),170,0,'Bonneville','400 V8'),(pv,1974,250,0,'Bonneville','455 V8, four-barrel'),(pv,(1975,1976),200,0,'Bonneville','455 V8, four-barrel'),
   (pv,1978,135,0,'Bonneville / Brougham','301 V8'),(pv,1978,170,0,'Bonneville / Brougham','350 V8'),(pv,(1977,1978),180,0,'Bonneville / Brougham','400 V8'),(ov,(1977,1978),185,0,'Bonneville / Brougham','403 Oldsmobile V8'),
   (lk,1987,150,210,'Base / LE','3.8L V6 (LG3)'),(lk,(1988,1991),165,220,'LE / SE / SSE','3.8L V6 (LN3)',"The table prints 220 lb-ft; the article's text prints 210.")])
yn(1987,1987,'The Bonneville moves from rear-wheel drive and a V8 to front-wheel drive and a 3.8L V6, shared with the LeSabre and Oldsmobile 88.')
# ---------------------------------------------------------------- Seville
on(CA+'Seville','Cadillac_Seville')
Q([(ov,(1976,1979),180,0,'Seville / Elegante','5.7L Oldsmobile V8, fuel-injected'),(od,(1978,1985),105,0,'Seville / Elegante','5.7L diesel V8'),(ov,1980,180,0,'Seville / Elegante','5.7L Oldsmobile V8'),('gm:cad368',1981,145,0,'Seville / Elegante','6.0L V8-6-4'),('gm:buick252',(1981,1982),125,0,'Seville / Elegante','4.1L Buick V6'),('gm:ht41',1982,125,0,'Seville / Elegante','4.1L HT4100 V8'),('gm:ht41',(1986,1987),130,0,'Seville / Elegante','4.1L HT4100 V8')])
tr([('Elegante',1978,1987,'A package with two-tone paint, perforated leather seats and real wire wheels.'),('STS',1988,1991,'Seville Touring Sedan. The first version came in 1988 with a touring suspension and 15-inch alloy wheels.')])
# ---------------------------------------------------------------- Lincoln Continental
on(LI+'Continental','Lincoln_Continental')
Q([('ford:windsor302',1980,129,0,'Continental','5.0L V8, fuel-injected'),('ford:windsor302',1982,131,0,'Continental / Signature Series / Givenchy','5.0L V8'),('ford:essex38',1982,112,0,'Continental / Signature Series / Givenchy','3.8L V6'),('ford:bmwm21',(1984,1985),114,0,'Continental / Valentino / Givenchy','2.4L BMW turbodiesel six'),('ford:essex38',(1988,1990),140,0,'Continental / Signature Series','3.8L V6')])
tr([('Signature Series',1988,1994,'The upper of the two trims after the 1988 redesign.'),('Givenchy Designer Series',1982,1987,'A designer edition, offered from the first year of this Continental.'),('Valentino Designer Series',1983,1985,'A second designer edition, dropped for 1986.'),('50th Anniversary Edition',1990,1990,'A Signature Series with special badges, titanium paint, geometric spoked wheels and a two-tone interior.')])
yn(1982,1982,"New, smaller Continental. The 3.8L V6 is a no-cost option and the first engine other than a V8 in a Lincoln since 1948.");yn(1984,1984,'A BMW-built turbodiesel six joins the list.');yn(1988,1988,'New front-wheel-drive Continental with a 140 hp V6 and adaptive air suspension.')
# ---------------------------------------------------------------- Chrysler and Dodge
on(DD+'Omni','Dodge_Omni')
Q([('stellantis:vw17',1978,70,0,'Omni','1.7L Volkswagen four','The article lists both 70 and 75 hp for 1978.'),('stellantis:vw17',1979,77,0,'Omni','1.7L Volkswagen four'),('stellantis:vw17',1980,68,0,'Omni','1.7L Volkswagen four')])
on(DD+'Daytona','Dodge_Daytona')
Q([('stellantis:k22',1984,93,0,'Daytona','2.2L four'),('stellantis:k22',1988,174,200,'Shelby Z','2.2L Turbo II four'),('stellantis:k22',1990,174,0,'Shelby','2.2L Turbo IV four, variable-nozzle'),('stellantis:k25',1990,150,180,'ES','2.5L Turbo I four')])
on(CH+'New Yorker','Chrysler_New_Yorker')
Q([('stellantis:rb440',1966,350,0,'New Yorker','440 V8',"",None,'g'),('stellantis:rb440',1966,365,0,'New Yorker','440 TNT V8',"",None,'g'),('stellantis:k22',1984,140,0,'New Yorker','2.2L turbo four'),('stellantis:k25',1986,100,0,'New Yorker','2.5L four'),('stellantis:k22',1986,146,0,'New Yorker','2.2L turbo four')])
CZ('s29805',[(0,'stellantis:rb440','New Yorker Brougham','440 V8')])
on(DD+'Colt','Dodge_Colt')
m='stellantis:coltsat'
eng('stellantis','coltsat','1.4L / 1.6L Mitsubishi I4 (Colt)','','I4','g',"The small Mitsubishi fours in the Dodge and Plymouth Colt of the 1970s and 1980s.")
Q([(m,1971,100,0,'Colt','1.6L four','The article says this is the gross figure for the engine rated at 83 hp net in 1972.',None,'g'),(m,1972,83,0,'Colt','1.6L four')])
# ---------------------------------------------------------------- Chevrolet Malibu
on(C+'Malibu','Chevrolet_Malibu');ML='Malibu / Malibu Classic'
Q([('gm:v6200',1978,95,0,ML,'200 V6'),(b2,1978,105,0,ML,'231 V6'),(s3,1978,140,0,ML,'305 V8'),(sb,(1978,1979),165,0,ML,'350 V8'),(b2,1979,115,0,ML,'231 V6'),(s3,(1979,1981),140,0,ML,'305 V8'),('gm:v6229',(1980,1983),110,0,ML,'229 V6'),(b2,(1980,1983),110,0,ML,'231 V6'),('gm:sbc267',(1980,1981),115,0,ML,'267 V8'),(sb,(1980,1981),170,0,ML,'350 V8'),(od,(1982,1983),105,0,ML,'350 diesel V8'),
   ('gm:v3100',(1997,1999),155,185,'Base / LS','3.1L V6'),('gm:twincam24',(1997,1999),150,155,'Base / LS','2.4L Twin Cam four')])
CZ('s27847',[(1,'gm:lt7d',ML,'4.3L diesel V6'),(2,'gm:sbc267',ML,'267 V8'),(3,s3,ML,'305 V8')])
CZ('s7072',[(2,s3,ML,'305 V8'),(3,sb,ML,'350 V8')])
# ---------------------------------------------------------------- ConceptCarz pages
on(LI+'Continental','Lincoln_Continental')
CZ('s11747',[(0,'ford:mel430','Continental','430 V8')]);CZ('s13478',[(0,'ford:mel430','Continental','430 V8')]);CZ('s14461',[(0,'ford:mel430','Continental','430 V8')]);CZ('s20497',[(0,'ford:v460','Continental','460 V8')])
on(LI+'Continental Mark III');CZ('s10204',[(0,'ford:v460','Mark III','460 V8')]);CZ('s7059',[(1,'ford:v460','Mark III','460 V8')])
on(LI+'Continental Mark IV');CZ('s31150',[(0,'ford:v460','Mark IV','460 V8')]);CZ('s32876',[(0,'ford:v460','Mark IV','460 V8')])
MO=M+'Montego'
on(MO);CZ('s11648',[(0,'ford:thrift6','Montego','250 inline-six')])
CZ('s30959',[(0,'ford:thrift6','Montego','250 inline-six'),(1,'ford:windsor302','Montego','302 V8'),(2,'ford:windsor58','Montego','351 V8, two-barrel'),(3,'ford:windsor58','Montego','351 V8, four-barrel'),(4,'ford:v460','Montego','429 V8, two-barrel'),(6,'ford:v460','Montego','429 V8, four-barrel')])
CZ('s30934',[(0,'ford:thrift6','Montego','250 inline-six'),(1,'ford:windsor302','Montego','302 V8'),(2,'ford:boss351','Montego','351 V8, two-barrel'),(5,'ford:boss351','Montego','351 V8, four-barrel'),(3,'ford:m335','Montego','400 V8'),(4,'ford:v460','Montego','429 V8')])
on(F+'Thunderbird','Ford_Thunderbird');CZ('s16326',[(0,'ford:v460','Hardtop','429 V8'),(1,'ford:v460','Hardtop','460 V8')])
on(DD+'Monaco');CZ('s16331',[(0,'stellantis:atlas18','Monaco','318 V8'),(1,'stellantis:la360','Monaco','360 V8, 170 hp version'),(2,'stellantis:la360','Monaco','360 V8, 175 hp version'),(3,'stellantis:b400','Monaco','400 V8, 175 hp version'),(4,'stellantis:b400','Monaco','400 V8, 185 hp version'),(6,'stellantis:b400','Monaco','400 V8, 210 hp version'),(5,'stellantis:rb440','Monaco','440 V8, 205 hp version')])
on(DD+'Aspen');CZ('s19001',[(0,'stellantis:atlas16','Aspen / Custom / SE','225 slant six'),(1,'stellantis:atlas18','Aspen / Custom / SE','318 V8'),(2,'stellantis:la360','Aspen / Custom / SE','360 V8')])
CZ('s25595',[(0,'stellantis:atlas16','Aspen / Custom / SE','225 slant six, one-barrel'),(1,'stellantis:atlas16','Aspen / Custom / SE','225 slant six, 110 hp version'),(2,'stellantis:atlas18','Aspen / Custom / SE','318 V8'),(3,'stellantis:la360','Aspen / Custom / SE','360 V8, 155 hp version'),(4,'stellantis:la360','Aspen / Custom / SE','360 V8, 175 hp version')])
on(AM+'Matador');CZ('s26227',[(0,'stellantis:amcsix','Matador','232 inline-six'),(1,'stellantis:amcsix','Matador','258 inline-six'),(2,'stellantis:amcv8','Matador','304 V8')])
CZ('s20473',[(0,'stellantis:amcsix','Matador','258 inline-six'),(1,'stellantis:amcv8','Matador','304 V8, 121 hp version'),(2,'stellantis:amcv8','Matador','304 V8, 126 hp version'),(3,'stellantis:amcv8','Matador','360 V8')])
on(AM+'Hornet');CZ('s25405',[(0,'stellantis:amcsix','Hornet','232 inline-six'),(1,'stellantis:amcv8','SC/360','360 V8')])
CZ('s29806',[(0,'stellantis:amcsix','Hornet','232 inline-six'),(1,'stellantis:amcsix','Hornet','258 inline-six'),(2,'stellantis:amcv8','Hornet','304 V8')])
on(AM+'Ambassador');CZ('s7828',[(0,'stellantis:amcsix','Ambassador / DPL / SST','232 inline-six'),(1,'stellantis:amcv8','Ambassador / DPL / SST','290 V8'),(2,'stellantis:amcv8','Ambassador / DPL / SST','343 V8')])
on('gm|Chevrolet|Caprice');CZ('s24587',[(0,sb,CC,'350 V8, two-barrel'),(2,'gm:sbc400',CC,'400 V8'),(3,'gm:ls4bb',CC,'454 V8')])
on('gm|Chevrolet|Chevy II / Nova')
NV='Nova'
CZ('s15417',[(0,'gm:atlas14',NV,'250 inline-six'),(1,'gm:sbc307',NV,'307 V8'),(2,sb,'Nova SS','350 V8')])
CZ('s9872',[(0,'gm:atlas14',NV,'250 inline-six'),(1,'gm:sbc307',NV,'307 V8'),(2,sb,NV,'350 V8, two-barrel'),(3,sb,NV,'350 V8, 175 hp version'),(4,sb,'Nova SS','350 V8, 200 hp version')])
CZ('s1642',[(0,'gm:atlas14',NV,'250 inline-six'),(1,'gm:sbc307',NV,'307 V8')])
on('gm|Chevrolet|Impala')
CZ('s1644',[(0,'gm:atlas14','Impala','230 inline-six'),(1,'gm:atlas14','Impala','250 inline-six'),(2,'gm:sbc283','Impala','283 V8, two-barrel'),(3,'gm:sbc283','Impala','283 V8, four-barrel'),(4,'gm:sbc327','Impala','327 V8, 250 hp version'),(5,'gm:sbc327','Impala','327 V8, 300 hp version'),(6,'gm:atlas16','Impala','396 V8')])
on(CH+'300');CZ('s25146',[(0,'stellantis:atlas20','300','383 V8')])
on(CH+'Newport');CZ('s7311',[(0,'stellantis:atlas20','Newport','383 V8')])
on(CH+'Cordoba');CZ('s18040',[(0,'stellantis:atlas18','Cordoba','318 V8')])
# ================================================================ disagreements
def nd(e,k,y,hp,t): on(k);differ(e,y,hp,t)
FIX+=g1.KFIX

# ---------------------------------------------------------------- years filled from the same articles
on(F+'Explorer','Ford_Explorer');Q([('ford:cologne40ohv',(1991,1992),155,220,'XL / Sport / XLT / Eddie Bauer','4.0L V6')])
on(LI+'Continental','Lincoln_Continental');Q([('ford:essex38',(1991,1992),155,0,'Executive / Signature Series','3.8L V6')])
# ---------------------------------------------------------------- new "sources differ" notes
for g in (C,'gm|GMC|'): nd('gm:sbc283',g+'Suburban',1960,160,"Wikipedia's C/K table gives the 283 V8 160 hp for all of 1960 to 1966. The article's text says it was retuned to 175 hp for 1963.")
nd('gm:oldsv8',OL+'Eighty-Eight',1974,175,"Wikipedia's text gives the 1974 350 four-barrel 175 hp. ConceptCarz lists 180 hp and 275 lb-ft.")
nd('gm:buickv8',BU+'LeSabre',1972,160,"Wikipedia's text gives the 1972 350 two-barrel 160 net hp. ConceptCarz lists 150 hp.")
nd('ford:essex38',LI+'Continental',1991,155,"Wikipedia dates the 160 hp rating to 1993. KBB's 1992 page already prints 160 hp and 225 lb-ft.")
nd('ford:cologne40ohv',F+'Explorer',1991,155,"Wikipedia gives 155 hp for 1991 and 1992. KBB's 1992 page prints 145 hp.")
nd('ford:vulcan30',F+'Aerostar',1986,145,"Wikipedia's Aerostar table gives 145 hp and 165 lb-ft, and KBB's 1992 page also prints 145 hp. KBB's 1993 to 1995 pages print 135 hp and 160 lb-ft.")
nd('gm:b33',PO+'Grand Am',1992,150,"Wikipedia's engine list gives the 3300 V6 150 hp and 185 lb-ft. Its text says 160 hp for 1992.")
nd('gm:lb4',C+'S-10',1993,165,"Wikipedia's engine table gives the 1993 4.3 V6 165 hp and 235 lb-ft. KBB's 1993 page prints 160 hp and 230 lb-ft.")
nd('gm:ht41',CA+'Seville',1982,125,"Wikipedia's Seville table lists the HT-4100 V8 at both 125 hp (1982) and 135 hp (1982 to 1985).")
nd('gm:ht41',CA+'Seville',1986,130,"Wikipedia's Seville table gives 130 hp for 1986 and 1987. Its engine article gives the HT-4100 V8 135 hp.")
nd('gm:v6200',C+'Malibu',1978,95,"Wikipedia gives the 200 V6 95 hp. ConceptCarz lists 94 hp and 154 lb-ft for 1979.")
nd('gm:sbc305c',C+'Malibu',1978,140,"Wikipedia gives the 1978 305 V8 140 hp. ConceptCarz lists 145 hp and 245 lb-ft.")
nd('gm:atlas15',C+'Malibu',1978,165,"Wikipedia gives the 350 V8 165 hp. ConceptCarz lists 170 hp and 270 lb-ft for 1978.")
nd('gm:sbc267',C+'El Camino',1980,125,"Wikipedia's El Camino article gives the 1980 267 V8 125 hp. Its Caprice and Malibu articles give the same engine 115 hp for 1980.")
nd('gm:sbc305c',C+'Monte Carlo',1977,145,"ConceptCarz lists the 1977 305 V8 at 145 hp and 245 lb-ft. Wikipedia gives 140 hp.")
nd('gm:sbc400',C+'Caprice',1976,175,"ConceptCarz lists the 1976 400 V8 at 175 hp and 305 lb-ft. Wikipedia gives 180 hp.")
nd('gm:ls4bb',C+'Caprice',1976,235,"ConceptCarz lists the 1976 454 V8 at 235 hp and 360 lb-ft. Wikipedia gives 225 hp.")
nd('stellantis:vw17',DD+'Omni',1978,70,"Wikipedia's Omni article lists the 1978 1.7L four at 70 or 75 hp without saying which cars had which.")
nd('gm:lb4',C+'S-10',1995,155,"Consumer Guide gives the 1995 4.3 V6 155 hp. KBB's 1995 page prints 165 hp.")
FIX+=json.load(open(SV+'sib_ok.json'))
json.dump(FIX,open(SV+'tqfix.json','w'));json.dump(DUP,open(SV+'dup.json','w'))
print('ConceptCarz figures already in the atlas',len(DUP),'torque fills',len(FIX))

if __name__=='__main__':
    for x in SKIPPED: print('SKIP',x)
