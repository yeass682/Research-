# v234: KBB pages for trucks and SUVs (gap years)
from auto import *
import core,auto,json,re
from core import *
import deep as DP
from deep import deep
TW=json.load(open('/tmp/claude-0/s/476234644542/scratchpad/v234/tow.json'))
C='gm|Chevrolet|';G='gm|GMC|';F='ford|Ford|';J='stellantis|Jeep|';D='stellantis|Dodge|';R_='stellantis|Ram|';T='toyota|Toyota|';N='nissan|Nissan|'
H='honda|Honda|';I='nissan|Infiniti|'
MAP={N+'Frontier':['nissan/frontier-king-cab'],N+'Xterra':['nissan/xterra'],T+'Tacoma':['toyota/tacoma-access-cab'],T+'Tundra':['toyota/tundra-crewmax'],G+'Yukon':['gmc/yukon-xl','gmc/yukon-xl-1500'],
F+'Explorer Sport Trac':['ford/explorer-sport-trac'],R_+'1500':['ram/1500-quad-cab'],F+'F-450 Super Duty':['ford/f450-super-duty-crew-cab'],C+'Silverado 1500':['chevrolet/silverado-1500-double-cab'],F+'Ranger':['ford/ranger-super-cab'],T+'Land Cruiser':['toyota/land-cruiser']}
_VK=json.load(open('/tmp/claude-0/s/476234644542/scratchpad/v234/veh.json'))
MAP={(k if k in _VK else next((v for v in _VK if v.split('|')[2]==k.split('|')[-1]),k)):v for k,v in MAP.items()}
L96=('gm:l96','6.0L Vortec L96',r'6\.0')
NEW={};ERAS={};FORCE={};SKIP={};SKIPY={};NOTOW={}
STRIP={}
PRE=re.compile(r'^(Crew Cab|Silverado 3500 HD Crew Cab|Sierra 3500 HD Crew Cab|Yukon XL|2500 Cargo|250 Van) ?')
def tidy(t):
    t=PRE.sub('',t);t=re.sub(r'^(XL )?1500\b ?',lambda m:m[1] or '',t).strip()
    t=re.sub(r'^(Long|Short) Bed$','',t);t=re.sub(r' 4D$','',t);t=re.sub(r' \(2023\.25\)','',t);t=re.sub(r'Willys Wheeler W$','Willys Wheeler',t)
    t=re.sub(r'Prem Lux(ury)? Platinum','Premium Luxury Platinum',t);t={'BLACK EDITION':'Black Edition','Pro-4X':'PRO-4X'}.get(t,t)
    return t or 'Base'
SUB={k:tidy for k in MAP}
def cov(k):
    s=set()
    for a,b in TW.get(k,[]): s|=set(range(a,(b or a)+1))
    return s
for k,v in MAP.items():
    deep(k,v,strip=STRIP.get(k),new=NEW.get(k,()),cap=40000,notow=cov(k)|NOTOW.get(k,set()),eras=ERAS.get(k,()),force=FORCE.get(k,{}),skip=SKIP.get(k),trimsub=SUB.get(k),skipy=SKIPY.get(k,()))

for k,L in NOTES.items():
    for q in L:
        if k==G+'Yukon': q[2]=re.sub('^Towing: ','Towing: Yukon XL: ',q[2]).replace(' XL XL',' XL')
def dif(eid,k,y,hp,text): core.cur=dict(key=k,kbb='x',wiki=None);differ(eid,y,hp,text)
if __name__=='__main__':
    auto.finish_trims()
    print(len(DP.LINK),'links',len(ROWS),'rows engines',sum(map(len,TRIMS.values())),'trims',sum(map(len,NOTES.values())),'notes',len(DIFF),'differ')
    for l in DP.LOG: print(l)
    print('OVER',DP.OVER)
