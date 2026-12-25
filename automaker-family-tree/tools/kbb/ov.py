import json,collections
S='/tmp/claude-0/s/476234644542/scratchpad/v235/'
def L(f):
    P=json.load(open(S+f));return (json.loads(P) if isinstance(P,str) else P)['rows']
K=lambda r:(r['k'],r['e'],r['a'],r['b'],r['hp'],r['t'])
old={K(r) for r in L('pw_base.json')};R=L('pw1.json');g=collections.defaultdict(list);n=c=0
for r in R: g[r['k'],r['hp']].append(r)
for k,x in g.items():
    for i,a in enumerate(x):
        for b in x[i+1:]:
            na,nb=K(a) not in old,K(b) not in old
            if (na or nb) and a['a']<=b['b'] and b['a']<=a['b'] and (a['e']==b['e'] or not(na and nb)):
                n+=1;print(k[0].split('|',1)[1],k[1],'|',a['e'].split(':')[1],a['a'],a['b'],a['tq'],a['t'][:62],'##',b['e'].split(':')[1],b['a'],b['b'],b['tq'],b['t'][:62])
print(sum(K(r) not in old for r in R),n)
