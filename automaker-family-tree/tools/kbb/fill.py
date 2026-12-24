"""torque fills and second sources from saved pages -> tqfix.json, odsame.json"""
import json,re,collections,odmap as o
S='/tmp/claude-0/s/476234644542/scratchpad/v231/'
OLD=json.load(open(S+'tqfix_old.json'));old={tuple(x[:4]) for x in OLD}
new=[];same=[];diff=[];gap=[]
RS='uhttps://www.therangerstation.com/tech/ford-ranger-engine-ratings'
HAND={('ford:lima','ford|Ford|Ranger',1983,73):(107,RS,'The Ranger Station'),('ford:lima','ford|Ford|Ranger',1985,90):(134,RS,'The Ranger Station'),('ford:lima','ford|Ford|Ranger',1989,100):(133,RS,'The Ranger Station'),
 ('ford:cologne2829','ford|Ford|Ranger',1983,115):(150,RS,'The Ranger Station'),('ford:cologne2829','ford|Ford|Ranger',1986,140):(170,RS,'The Ranger Station'),('ford:cologne40ohv','ford|Ford|Ranger',1990,160):(220,RS,'The Ranger Station')}
AD='uhttps://www.auto-data.net/en/ford-f-series-f-100-v-';F1='ford|Ford|F-100'
HAND.update({('ford:six240',F1,1967,150):(234,AD+'3.9-240-six-150hp-40164','Auto-Data'),('ford:windsor302',F1,1969,205):(300,AD+'5.0-302-v8-205hp-40148','Auto-Data'),('ford:fetruck',F1,1968,215):(327,AD+'5.9-360-v8-215hp-40158','Auto-Data'),('ford:fetruck',F1,1968,255):(376,AD+'6.4-390-v8-255hp-40155','Auto-Data')})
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
