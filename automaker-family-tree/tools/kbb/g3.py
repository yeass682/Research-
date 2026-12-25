# v235: disagreements between sources
from g2 import *
import json,core,os
S_='/tmp/claude-0/s/476234644542/scratchpad/v235/'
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
nd('ford:triton68','ford|Ford|F-650 / F-750',2018,320,"Ford's 2018 brochure lists 320 hp and 460 lb-ft. Another source gives 362 hp and 457 lb-ft for the same V10 in 2012 to 2016 trucks.")
nd('ford:yblock','ford|Ford|F-100',1956,172,"Wikipedia's article disagrees with itself. Its engine table lists 172 hp for the 272 V8, and its text says the 1956 V8s made up to 167 hp.")
nd('stellantis:hurricane','stellantis|Jeep|Forward Control',1957,72,'The same Wikipedia page gives two ratings for this engine: 72 hp and 112 lb-ft with low compression, or 75 hp and 114 lb-ft with high compression.')
nd('stellantis:super226','stellantis|Jeep|Forward Control',1957,105,'Wikipedia gives both 105 hp and 115 hp for this engine, depending on the year, without saying which years.')
