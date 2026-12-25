"""torque from a sister model: same make, model year, engine, displacement and horsepower, printed for another model. Labelled with that model's name."""
import json,re,collections,mcc
S=mcc.S;R=json.load(open(S+'pw1.json'))['rows']
def site(u): return 'Muscle Car Club' if 'musclecar' in u else 'KBB' if 'kbb.com' in u else 'Wikipedia' if 'wikipedia' in u else 'Over-Drive Magazine' if 'over-drive' in u else ''
def code(u): return 'w'+u.split('/wiki/')[1] if '/wiki/' in u else 'u'+u
CAND=collections.defaultdict(lambda:collections.defaultdict(list))
MT={}
for s,ks in mcc.MAP.items():
    for u in mcc.IX:
        if 'musclecar' in u and u.rstrip('/').endswith('/'+s): MT[ks[0]]=(u,mcc.tab(u))
gross=lambda r:r['a']<=1971
for r in R:
    if r['tq'] or not r['hp'] or r['f']=='e' or not 1955<=r['a']<=1990: continue
    g,b,m=r['k'].split('|');c=mcc.cid(r)
    if not c: continue
    key=(r['e'],r['k'],r['a'],r['hp']);txt=r['t'].lower()
    if 'net' in txt and r['a']<=1971: 
        netr=True
    else: netr=False
    for q in R:
        if q['k']!=r['k'] and q['k'].split('|')[1]==b and q['e']==r['e'] and q['hp']==r['hp'] and q['tq'] and q['a']<=r['a']<=q['b'] and set(mcc.cid(q))&set(c) and site(q['s']):
            b1,b2=mcc.brl(r['t']),mcc.brl(q['t'])
            if b1 and b2 and not b1&b2: continue
            CAND[key][q['tq']].append((q['s'],q['k'].split('|')[2],'atlas'))
    for k,(u,T) in MT.items():
        if k.split('|')[1]!=b or k==r['k']: continue
        for x in T:
            if not x['a']<=r['a']<=x['b'] or r['hp'] not in x['H']: continue
            if not((x['d'] in c) if x['d'] else any(abs(z/61.02-x['l'])<.06 for z in c)): continue
            b1,b2=mcc.brl(r['t']),mcc.brl(x['e'])
            if b1 and b2 and not b1&b2: continue
            t=x['Q'][x['H'].index(r['hp'])] if len(x['Q'])==len(x['H']) else x['Q'][0] if len(x['Q'])==1 else 0
            if t: CAND[key][t].append((u,k.split('|')[2],'mcc'))
T=[];many=[]
for k,v in CAND.items():
    if k[1] in('stellantis|Dodge|Polara',) or k[0]=='ford:fetruck': continue  # full-size 1960 Dart; earlier sources contradict each other on the truck FE
    if len(v)>1: many.append((k,{q:sorted({x[1] for x in L}) for q,L in v.items()}));continue
    q,L=list(v.items())[0];u,m,_=sorted(L,key=lambda x:x[2]!='mcc')[0]
    T.append([*k,q,code(u),"%s's %s page"%(site(u),re.sub(r' \(.*','',m).replace('Chevy II / ','').split(' / ')[0])])
if __name__=='__main__':
    print(len(T),'fills',len(many),'disagree')
    c=collections.Counter(x[1].split('|',1)[1] for x in T);print(c)
    for x in T: print(x[1].split('|')[2],x[0],x[2],x[3],x[4],x[6],end=' ; ')
    print()
    for m in many: print(m)
    json.dump(T,open(S+'sib_fill.json','w'))
