import sys,re,collections,odmap as o
def show(k):
    print('=====',k)
    for r in sorted(o.byk[k],key=lambda r:(r['a'],o.cid(r) or [0],r['hp'])):
        if r['a']<=1978: print('  A',r['a'],r['b'],o.cid(r) or o.ncid(r)[:3],r['hp'],r['tq'],r['t'][:105])
    g=collections.OrderedDict()
    for e in o.E:
        if k in e['vs']: g.setdefault((e['d'],e['hp'],e['tq']),[]).append(e)
    for (d,hp,tq),L in sorted(g.items(),key=lambda x:(x[1][0]['y'],x[0])):
        for e in [L[0]]:
            m=[r for r in o.rows(k,e['y'],d) if r['hp']==hp];f='=' if m and m[0]['tq']==tq else 't' if m and not m[0]['tq'] else '#' if m else '+'
        ti=re.sub(r'Overhead valves?.*|Cast [Ii]ron.*|V-8:.*$|_|Five main.*','',L[0]['title']).strip()[-75:]
        nt=' // '.join(dict.fromkeys(e['note'][:150] for e in L if e['note']))
        print('  '+f,','.join(str(e['y'])[2:] for e in L),d,hp,tq,L[0]['net'],ti,'>>'+nt[:260] if nt else '')
for k in sys.argv[1:]: show(k)
