"""torque fills and second sources from saved pages -> tqfix.json, odsame.json"""
import json,re,collections,odmap as o
S='/tmp/claude-0/s/476234644542/scratchpad/v237/'
OLD=json.load(open(S+'tqfix_old.json'));old={tuple(x[:4]) for x in OLD}
new=[];same=[];diff=[];gap=[]
HAND={}
BAD={(273,235)}
for r in o.R:
    key=(r['e'],r['k'],r['a'],r['hp'])
    if not r['tq'] and key in old: continue
    if not r['tq'] and key in HAND: new.append([*key,*HAND[key]]);continue
    if r['a']>1978: 
        if not r['tq'] and r['hp']: gap.append(r)
        continue
    M=[]
    for y in range(r['a'],min(r['b'],1978)+1):
        for e in o.E:
            if e['y']==y and r['k'] in e['vs'] and e['hp']==r['hp']:
                ds={e['d']}
                if e['d']==318 and e['hp']==275: ds={340}
                if e['d']==402: ds={402,396}
                if e['d']==383 and e['hp']==265: ds={361}
                if any(r in o.rows(r['k'],y,d) for d in ds) and (e['d'],e['hp']) not in BAD: M.append(e)
    T=sorted({e['tq'] for e in M if 80<e['tq']<560})
    if not r['tq']:
        if len(T)==1:
            e=next(e for e in M if e['tq']==T[0]);new.append([*key,T[0],'u'+e['u'],'Over-Drive Magazine'])
        else:
            if T: print('MANY',key,T)
            gap.append(r)
    elif T and 'over-drive' not in r['s']:
        ok=[e for e in M if e['tq']==r['tq']]
        if ok: same.append([[r['e'],r['k'],r['a'],r['b'],r['hp'],r['tq']],['u'+ok[0]['u'],sorted({e['y'] for e in ok}),'Over-Drive Magazine']])
        else: diff.append((key,r['tq'],T,r['s'][:60],r['t'][:60]))
json.dump(OLD+new,open(S+'tqfix.json','w'));json.dump(same,open(S+'odsame.json','w'))
print('fills',len(new),'same',len(same),'gap',len(gap));
for d in diff: print('DIFF',d)
json.dump([(r['e'],r['k'],r['a'],r['b'],r['hp'],r['t'][:90],r['s'][:60]) for r in gap],open(S+'gap.json','w'))
c=collections.Counter(r['k'] for r in gap);print(c.most_common(45))

for x in new: print(' ',x[:5])
print('--- diff');[print(' ',d) for d in diff]
