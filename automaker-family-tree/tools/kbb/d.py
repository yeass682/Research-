import also as A,re,collections
c=collections.Counter();ex=collections.defaultdict(list);noart=collections.Counter()
for r in A.R:
    if A.host(r['s']) not in('kbb','www.carvana.com') and A.host(r['s']) in('','wiki'): continue
    if r['i'] in A.OUT and A.OUT[r['i']]['w']=='Wikipedia': c['ok']+=1;continue
    us=A.arts(r['k'])
    if not us: c['noart']+=1;noart[r['k'].split('|',1)[1]]+=1;continue
    L=[x for u in us for x in A.wl(u)]
    if not L: c['nohpl']+=1;continue
    h=[x for x in L if re.search(r'(?<![\d.])%d ?(?:hp|bhp|horsepower)'%r['hp'],x[0])]
    if not h: c['nohp']+=1;ex['nohp'].append((r,L[0]));continue
    if not A.disp(r['t']): c['nodisp']+=1;ex['nodisp'].append((r,h[0]));continue
    c['other']+=1;ex['other'].append((r,h[0]))
print(c)
import random;random.seed(1)
for k in ex:
    print('==',k)
    for r,l in random.sample(ex[k],12): print(r['k'],r['a'],r['b'],r['hp'],r['tq'],r['t'][-40:],'<<',l[0][:160],l[1],l[2][-60:])
print(len(noart),[k for k,v in noart.most_common(150)])
