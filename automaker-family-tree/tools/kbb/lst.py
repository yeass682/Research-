import sys,g1,g2,g3,core,collections
D=collections.OrderedDict()
for e,R in core.ROWS.items():
  for r in R:D.setdefault(r[0].split(':')[-1],[]).append((r[1],r[2],e.split(':')[1],r[3],r[4],r[5]))
S=sys.argv[1].split(',')
for k,v in D.items():
  if k.split('|')[0] in S:
    print('##',k)
    for a,b,e,h,q,t in sorted(v,key=lambda x:(x[5].split('· ')[-1][:3],x[0])): print('  %d-%02d %s %d/%d %s'%(a%100,b%100,e,h,q,t[:110]))
print(sum(map(len,core.ROWS.values())))
