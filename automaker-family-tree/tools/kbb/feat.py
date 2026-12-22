import re,json
D=json.load(open('kbb.json'));F={};V={'Standard','Optional','Not Available','Available','N/A','--','-'}
from collections import Counter
C=Counter()
for k,v in D.items():
    if v.get('old') or not v['n']: continue
    sl,y=k.rsplit('/',1);t=open('pages/kbb.com_%s_%s_specs_.txt'%(sl.replace('/','_'),y),encoding='utf8').read()
    L=[l.strip() for l in t.split('\n') if l.strip()];n=v['n'];o={};i=0
    while i<len(L)-n:
        if L[i] not in V and all(x in V for x in L[i+1:i+1+n]) and not(L[i+1+n:i+2+n] and L[i+1+n] in V): o.setdefault(L[i],L[i+1:i+1+n]);i+=n+1
        else:i+=1
    F[k]=o;C.update(o.keys())
json.dump(F,open('feat.json','w'));print(len(F),C.most_common(60))
