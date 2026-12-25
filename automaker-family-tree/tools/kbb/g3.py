# v234: disagreements between sources
from g2 import *
import json,core,os
S_='/tmp/claude-0/s/476234644542/scratchpad/v234/'
def dif(eid,k,y,hp,text): on(k);differ(eid,y,hp,text)
OLD=set(json.load(open(S_+'differ_old.json')))
def site(u): return 'KBB' if 'kbb.com' in u else 'Wikipedia' if 'wikipedia' in u else 'Over-Drive Magazine' if 'over-drive' in u else 'Steeda' if 'steeda' in u else 'the atlas\'s first source'
for e,k,y,hp,tq,u,qs in json.load(open(S_+'mcc_bad.json')):
    q=qs[0]
    if len(qs)>1 or not 5<=abs(q-tq)<=60 or '%s|%s|%d|%d'%(e,k.split('|')[2],y,hp) in OLD: continue
    dif(e,k,y,hp,'Muscle Car Club lists %d lb-ft of torque. %s, used here, lists %d.'%(q,site(u)[0].upper()+site(u)[1:],tq))
def nd(e,k,y,hp,t):
    if '%s|%s|%d|%d'%(e,k.split('|')[2],y,hp) not in OLD: dif(e,k,y,hp,t)
    else: print('HAS',e,k,y,hp)
nd('nissan:frontiervg33','nissan|Nissan|Xterra',2000,170,'Wikipedia gives 170 hp and 200 lb-ft for the whole generation. KBB lists 180 hp and 202 lb-ft for 2003 and 2004.')
nd('gm:l92','gm|GMC|Yukon',2007,380,'Cars.com lists 380 hp for 2007. KBB lists 403 hp for the 2008 Yukon XL Denali.')
dif('toyota:2uz','toyota|Toyota|Land Cruiser',1998,230,"The figure shown is 230 hp / 320 lb-ft. KBB's spec tables print 235 hp / 320 lb-ft for 2003 and 275 hp / 332 lb-ft for 2005.")
