import json,sys
V='/tmp/claude-0/s/476234644542/scratchpad/v238/'
sys.path.insert(0,V);import czl
from g2 import IXU
D=json.load(open(V+'dup.json'));B=json.load(open(V+'base_pw.json'));O=json.load(open(V+'odsame_v237.json'))
have={json.dumps(o[0]) for o in O};n=0;P=czl.load()
W={'C Series':'d100','Toronado':'toronado'}
for k,e,y,h,t in D:
    w=W.get(k.split('|')[2],k.split('|')[2].split(' ')[0].lower())
    u=[s for s,p in P.items() if str(p['y'])==str(y) and w in (IXU.get(s,'')+' '+str(p.get('t',''))).lower() and any(x[1]==h and (not t or x[2]==t) for x in p['e'])]
    for r in [r for r in B if r[0]==k and r[1]==e and r[2]<=y<=r[3] and r[4]==h]:
        if 'conceptcarz' in (r[6] or '') or not u: print('skip',k,y,h,r[6],u);continue
        if r[5] and t and r[5]!=t: print('torque differs',k,y,h,r[5],t,r[6]);continue
        K=[e,k,r[2],r[3],h,r[5] or t]
        if json.dumps(K) not in have: O.append([K,['u'+IXU[u[0]],[y],'ConceptCarz']]);have.add(json.dumps(K));n+=1
json.dump(O,open(V+'odsame.json','w'));print('added',n)
