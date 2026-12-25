# v237: trucks and SUVs of the 1960s and 1970s
import json,re,sys
from core import *
import core
from hlp import tr,tm,T,E as EP,D as DT,N as NH,P as PB,BS,CB,C
SV='/tmp/claude-0/s/476234644542/scratchpad/v237/'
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
eng('vw','ihv392','304 / 345 / 392 cu in International V8','SV','V8','g',"International's own gasoline V8, shared by its pickups, the Travelall and the Scout II. It was a truck engine first: slow-turning, heavy and built with forged crankshafts. The 392 was the largest offered in the light trucks.")
eng('ford','courier20','2.0L Mazda I4 (Courier)','MA','I4','g',"The Mazda-built four that replaced the 1.8L as the Ford Courier's base engine for 1979.")
# ---------------------------------------------------------------- Ford F-Series 1961-66
FS='Ford_F-Series_(fourth_generation)'
UB="Horsepower as listed in Wikipedia's engine table, which does not say whether it is gross or net."
for k,t1,t2 in [('F-100','F-100 Styleside / F-100 Flareside','F-100 / F-100 Ranger'),('F-250','F-250 Styleside / F-250 Flareside','F-250 / F-250 crew cab'),('F-350','F-350 pickup / F-350 chassis cab','F-350 / F-350 crew cab')]:
    on(F+k,FS)
    R([('ford:mileage6',(1961,1964),114,0,t1,'223 Mileage Maker inline-six',UB),
       ('ford:mileage6',(1961,1964),132,0,t1,'262 Mileage Maker inline-six',UB),
       ('ford:yblock',(1961,1964),170,0,t1,'292 Y-block V8',UB),
       ('ford:six240',(1965,1966),150,0,t2,'240 inline-six',UB),
       ('ford:i6300',(1965,1966),170,0,t2,'300 inline-six',UB),
       ('ford:fetruck',(1964,1966),208,0,t1 if k=='F-350' else t2,'352 FE V8',UB+' It was the first F-Series engine above 200 hp.')],'u')
on(F+'F-100',FS)
tr([('Integrated pickup (unibody)',1961,1963,'Cab and Styleside bed stamped and welded as one piece. Two-wheel drive only, and dropped midway through 1963.'),
    ('Styleside',1961,1966,'The smooth-sided bed. An all-new design arrived for 1964, with a longer wheelbase on two-wheel-drive trucks.'),
    ('Flareside',1961,1966,'The bed with separate fenders. It always used a separate cab, even in the unibody years.'),
    ('Ranger package',1965,1966,'The first use of the Ranger name: bucket seats, and a curtain over the fuel tank behind them.'),
    ('Camper Special',1961,1966,'Heavier-duty parts for carrying a slide-in camper.')])
tm([(CB,'Integrated pickup','The 1961 to 1963 Ford pickup whose cab and bed were one body with no gap between them. It cut the number of stampings, but buyers heard that overloading could jam the doors, and Ford went back to a separate bed.'),
    (DT,'Twin I-Beam',"Ford's independent front suspension with two long beams and coil springs. It arrived on two-wheel-drive F-Series trucks for 1965, with an emblem on the front fender.")])
yn(1961,1961,'New, lower and wider cab. The two-headlight grille returns, and the panel van gives way to the Econoline.')
yn(1964,1964,'New Styleside bed. The 352 FE V8 becomes the first F-Series engine above 200 hp.')
yn(1965,1965,'New frame that stayed in use through 1979, Twin I-Beam front suspension, and new 240 and 300 sixes. The Ranger name appears.')
for k in('F-250','F-350'):
    on(F+k,FS)
    L=[('Crew cab',1965,1966,'Ford\'s first four-door crew cab, offered on the F-250 and F-350.'),
       ('Camper Special',1961,1966,'Heavier-duty parts for carrying a slide-in camper.')]
    if k=='F-250': L=[('Integrated pickup (unibody)',1961,1963,'Cab and Styleside bed welded as one piece, on two-wheel-drive trucks only.')]+L
    tr(L)
    tm([(DT,'Twin I-Beam','Independent front suspension with two long beams and coil springs, new for 1965 on two-wheel-drive trucks.')])
    yn(1965,1965,'New frame that stayed in use through 1979, plus the first four-door crew cab.')
# ---------------------------------------------------------------- Bronco 1973-77
on(F+'Bronco','Ford_Bronco')
BT='Wagon / Sport / Ranger'
CZ('s11623',[(0,'ford:thrift6',BT,'200 inline-six, one-barrel'),(1,'ford:windsor302',BT,'302 V8, two-barrel')])
CZ('s11624',[(0,'ford:thrift6',BT,'200 inline-six, one-barrel'),(1,'ford:windsor302',BT,'302 V8, two-barrel')])
CZ('s11625',[(0,'ford:windsor302',BT,'302 V8, two-barrel')])
CZ('s11626',[(0,'ford:windsor302',BT,'302 V8, two-barrel')])
tm([(EP,'Ranger VIN codes',"On a 1973 or 1974 Bronco, serial number code T is the 200 six and code F is the 302 V8.",IXU['s11624'])])
# ---------------------------------------------------------------- Courier 1977-82
on(F+'Courier','Ford_Courier')
BO='https://www.blueovaltrucks.com/ford_articles/ford-courier-specifications-1972-1982/'
R([('ford:courier20',(1979,1982),77,109,'Courier','2.0 four','Blue Oval Trucks dates the 2.0L to 1979 through 1982.',BO),
   ('ford:lima',(1977,1982),88,119,'Courier','2.3 four, optional','The same engine as in the Pinto and Mustang II.',BO)],'n')
tr([('Courier (1972–76)',1972,1976,'The first generation, with a 1.8L four and a four-speed manual or three-speed automatic. A five-speed was offered for 1976.'),
    ('Courier (1977–82)',1977,1982,'Restyled, with front disc brakes. The base engine grew to 2.0L for 1979.')])
tr([('Courier Sasquatch',None,None,'A four-wheel-drive conversion by Northwest A.T.V. of Kelso, Washington. About 1,500 were made, sold along the West Coast.'),
    ('ElectraVan 750',1979,1982,'An electric Courier built by Jet Industries, with lead-acid batteries and a top speed of about 70 mph.')])
yn(1977,1977,'Redesigned, with front disc brakes and an optional 2.3L four built by Ford.')
yn(1982,1982,'Power steering is added in the last US model year.',BO)
# ---------------------------------------------------------------- Ranchero 1971-79
on(F+'Ranchero','Ford_Ranchero')
RT='Ranchero 500 / Ranchero GT'
CZ('s9605',[(0,'ford:v460','Ranchero / Ranchero GT','429 V8, four-barrel')])
CZ('s32362',[(0,'ford:thrift6',RT,'250 inline-six'),(1,'ford:windsor302',RT,'302 V8, two-barrel'),(2,'ford:boss351',RT,'351 V8, two-barrel'),(3,'ford:m335',RT,'400 V8, two-barrel')])
CZ('s1925',[(0,'ford:boss351',RT,'351 V8, two-barrel')])
CZ('s14722',[(0,'ford:m335','Ranchero 500 / Ranchero GT','351M V8, two-barrel')])
tr([('Ranchero 500',1967,1971,'The better-trimmed model, matched to the Fairlane 500.'),('Ranchero 500/XL',1967,1967,'A step above the 500, added with the Fairlane-based redesign.'),
    ('Ranchero GT',1968,1971,'The top model, trimmed like the Torino GT.')])
# ---------------------------------------------------------------- Chevrolet Suburban, Dodge
on(G+'Suburban','Chevrolet_Suburban')
CZ('s22507',[(0,'gm:atlas14','C10 Suburban','250 inline-six',"The page covers the 1969 C10 line and lists the Suburban among its body styles.")])
on(DD+'C Series','Dodge_C_Series')
CZ('s24586',[(0,'stellantis:flatsix','D100','230 flathead six'),(1,'stellantis:polya','D100','318 A-type V8')])
on(DD+'D Series','Dodge_D_Series')
IS='https://itstillruns.com/74-dodge-power-wagon-specs-7658387.html'
PWT='W200 Power Wagon'
R([('stellantis:atlas16',1974,105,0,PWT,'225 Slant Six','',IS),('stellantis:atlas18',1974,160,0,PWT,'318 V8','',IS),
   ('stellantis:la360',1974,180,0,PWT,'360 V8','',IS),('stellantis:b400',1974,200,0,PWT,'400 V8','',IS),
   ('stellantis:rb440',1974,235,0,PWT,'440 V8','The page calls it the biggest engine in the 1974 line.',IS)],'n')
DL='https://drivingline.com/articles/the-dodge-ramcharger-and-plymouth-trail-duster-suvs-are-under-the-radar-suvs-that-deserved-a-better-fate'
for k in(DD+'Ramcharger',PL+'Trail Duster'):
    on(k,'Dodge_Ramcharger')
    tm([(EP,'440 V8',"For a short time in the mid-1970s the 7.2L big-block V8, rated at 235 hp, was offered in these SUVs. Most early trucks had a 318 or 360 V8.",DL)])
    yn(1974,1974,'First year. The doors were half doors attached under a removable roof until June 1974, then changed to normal pickup-style doors.')
    yn(1975,1975,'A rear-wheel-drive version joins the four-wheel-drive one.')
on(PL+'Trail Duster','Dodge_Ramcharger')
tr([('Four-wheel drive',1974,1981,'The original layout, on a shortened Dodge pickup frame.'),('Two-wheel drive',1975,1981,'Rear-wheel drive only, added for 1975.')])
# ---------------------------------------------------------------- Jeep
on(JP+'CJ','Jeep_CJ')
CT='CJ-5 / CJ-6'
R([('stellantis:amcv8',(1972,1978),150,245,'CJ-5 / CJ-6 / CJ-7','304 V8, two-barrel','Jeep Tech gives this rating for 1972 through 1978. The CJ-7 joined for 1976.',JT+'amc304'),
   ('stellantis:amcv8',1979,130,245,'CJ-5 / CJ-7','304 V8, two-barrel','The page notes a clear drop in power from earlier years.',JT+'amc304'),
   ('stellantis:amc42',(1980,1981),110,195,'CJ-5 / CJ-7','258 inline-six','',JT+'amc304')],'n')
CZ('s26099',[(0,'stellantis:amcsix','CJ-5','232 inline-six')])
yn(1972,1972,'The 304 V8 reaches the CJ. AMC strengthened the frame in 1973 because the engine could crack the old one.',JT+'amc304')
on(JP+'Wagoneer (SJ)','Jeep_Wagoneer_(SJ)')
R([('stellantis:amcv8',1971,210,300,'Wagoneer','304 V8, two-barrel','',JT+'amc304','g'),
   ('stellantis:amcv8',1971,245,365,'Wagoneer','360 V8, two-barrel','',JT+'amc360','g'),
   ('stellantis:amcv8',1972,175,285,'Wagoneer','360 V8, two-barrel','',JT+'amc360'),
   ('stellantis:amcv8',1973,195,295,'Wagoneer','360 V8, four-barrel','New option for 1973.',JT+'amc360')],'n')
tm([(EP,'AMC 360','The 5.9L AMC V8 that joined the Wagoneer in 1971. A four-barrel version followed in 1973.',JT+'amc360')])
yn(1971,1971,'AMC\'s 304 and 360 V8s arrive. The 304 was gone from the Wagoneer after 1972.',JT+'amc304')
on(JP+'Gladiator / J-Series','Jeep_Gladiator_(SJ)')
R([('stellantis:amcv8',1971,245,365,'J-Series pickup','360 V8, two-barrel','',JT+'amc360','g'),('stellantis:amcv8',1973,195,295,'J-Series pickup','360 V8, four-barrel','New option for 1973.',JT+'amc360')],'n')
FIX.append(['stellantis:amcv8',JP+'Gladiator / J-Series',1971,210,300,'u'+JT+'amc304',"Jeep Tech's AMC 304 page"])
FIX.append(['stellantis:amcv8',JP+'Cherokee (SJ)',1974,195,295,'u'+JT+'amc360',"Jeep Tech's AMC 360 page"])
# ---------------------------------------------------------------- International
SC='https://www.carsales.com.au/research/international/scout/'
on(IH+'Scout','International_Harvester_Scout')
R([('vw:ih196',(1966,1968),111,0,'Scout 800 / Sportop','196 four','The article says the 196 matched the 111 hp of the turbocharged 152-T it was offered beside. It arrived in August 1966.'),
   ('vw:ihv392',1972,193,272,'Scout II','304 V8',C(144,369)+' An Australian spec page.',SC+'1972/ii','u'),
   ('vw:ihv392',1974,149,285,'Scout II Traveltop','345 V8',C(111,386)+' An Australian spec page.',SC+'1974/ii-traveltop','u')],'u')
tr([('Scout 800 Sportop',1966,1968,'An upgraded interior and a slanted fiberglass top or convertible top, with a Continental-style spare tire.'),
    ('Champagne Series',None,None,'An upscale trim with headliner, door panels and carpet, offered on the Scout 80 and 800.'),
    ('Campermobile',1963,1963,'An experimental Scout 80 with a permanent camper body, a raised roof and fold-out bunks.')])
yn(1967,1967,"International's 266 V8 is offered from March 1967.")
LL='International_Light_Line_pickup'
veh(IH+'Light Line (1969–75)','',LL,
 "International's last light pickups, sold from 1969 to 1975. They replaced the C Series and shared their squared-off look with the Scout and their parts with the Travelall.",
 "The last one was built on May 5, 1975. International's share of the light-truck market had never been above 9.5 percent.",
 [[1969,1970,"1000D to 1500D","Four International V8s, from 266 to 392 cu in, and AMC's 232 six"],[1971,1973,"1010 to 1510","Plastic grille for 1971, then a metal one; optional rear anti-lock brakes"],[1974,1975,"100 to 500","New front suspension with disc brakes on two-wheel-drive trucks"]])
CC='https://www.cars.com/articles/limo-meets-labor-1974-ih-travelette-454302'
R([('vw:ihv392',1974,193,305,'Travelette','392 V8, dual exhaust','',CC),('vw:ihv392',1974,179,297,'Travelette','392 V8, single exhaust','',CC)],'n')
tr([('1000D–1500D',1969,1970,'The first Light Line trucks. The number rises with the weight rating.'),('1010–1510',1971,1973,'Renumbered with a 10 in place of the D.'),
    ('100 / 150 / 200 / 500',1974,1975,'The last series. Only the 150, 200 and 500 were left for 1975.'),
    ('Travelette',1969,1975,'The four-door crew-cab pickup, on the longest wheelbases.')])
tm([(EP,'V-400',"AMC's 401 V8 as it appeared on International's option list. Some 1973 and 1974 trucks got it because International's own V8s were in short supply."),
    (DT,'Adaptive Braking System','An early anti-lock system made by Bendix, offered from late 1971. It worked on the rear wheels only and was rarely ordered.'),
    (NH,'1010 and 1110','Two trucks with the same weight rating. The 1010 has independent front suspension with torsion bars, and the 1110 has a solid beam.')])
yn(1969,1969,'The Light Line replaces the C Series in a shortened first model year.')
yn(1972,1972,'The 232 six and 266 V8 are dropped. A metal grille replaces the plastic one.')
yn(1975,1975,'Last year. Only International V8s remain, with claimed outputs of 141 to 172 net hp.')
on(IH+'Travelall','International_Travelall')
HO='https://www.hooniverse.com/?p=260402'
R([('vw:ihv392',1974,194,308,'Travelall','392 V8','',HO)],'n')
tm([(EP,'392 V8','The largest engine offered in the Travelall. The page says it made 31 hp and 42 lb-ft more than the 345.',HO)])
# ---------------------------------------------------------------- Studebaker
on(ST+'E-Series trucks','Studebaker_E-series_truck')
CS5='https://www.cars.com/articles/looking-back-1955-studebaker-e-series-v-8-454010/'
R([('independents:stude259',1955,180,0,'Half-ton E5','259 V8','',CS5,'u')],'g')
tr([('Champ-styled 5E to 8E',1960,1964,'Half-ton and three-quarter-ton trucks with the front of the Studebaker Lark car.'),('96BBC',1962,1964,'A short, flat-nosed heavy truck, 96 inches from bumper to the back of the cab.')])
json.dump(FIX,open(SV+'fix_g2.json','w'))
