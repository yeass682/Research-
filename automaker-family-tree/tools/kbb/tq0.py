import also as A,re,json,collections
R=A.R;C=collections.Counter();OUT=[]
ADJ=lambda hp:re.compile(r'(?<![\d.,–-])%d ?(?:hp|bhp|horsepower)\b(?:[^\d;|]|\([^)]*\)|@ ?[\d,]+(?: ?rpm)?|(?<=at )[\d,]+(?: ?rpm)?|SAE J\d+){0,60}?(?<![\d.,–-])(\d{2,4}|\d,\d{3}) ?(?:lb|pound|ft)'%hp)
for r in R:
    if r['tq'] or not r['hp'] or r['f']=='e' : continue
    C['zero']+=1
    d=A.disp(r['t']+' '+r['n']) ;h=A.host(r['s']);got={}
    for s in A.SL[r['k']]:
        if A.own[s]>1: continue
        for y,v in A.KY[s].items():
            if not(r['a']<=y<=min(r['b'],2027)): continue
            for c in v['cols']:
                if A.num(c['hp'])==r['hp'] and A.num(c['tq']) and d and A.disp(c['e'])&d: got.setdefault(A.num(c['tq']),[]).append(('k%s@%d'%(s,y)))
    if len(got)==1:
        t,q=list(got.items())[0];OUT.append([r['i'],t,sorted(set(q))[0],'']);C['kbb']+=1;continue
    L=[(u,None,0) for u in A.arts(r['k'])]+[(u,sp,0) for u,sp in A.GEN.get(r['k'],[])]+[(A.W+t,None,1) for p,ts in A.ENGA if r['e'].startswith(p) for t in ts]
    got={};seen=set()
    for u,fb,nm in L:
        if u in seen: continue
        seen.add(u)
        for l,hy,hd in A.wl(u):
            if len(l)>1200: continue
            ld=A.disp(l)
            if not(d and (d&ld if ld else d&A.disp(hd))): continue
            if nm and not A.name_in(r['k'],l): continue
            for seg in re.split(r'\||<br>|;|(?<=\.) (?=[A-Z])',l):
                m=ADJ(r['hp']).search(seg)
                if not m: continue
                sp=[z for z in A.spans(seg) if z[1]>=1920] or [z for z in A.spans(l) if z[1]>=1920] or ([fb] if fb else hy)
                if any(a<=r['a'] and b>=min(r['b'],2026) for a,b in sp): got.setdefault(int(m[1].replace(',','')),[]).append((u.split('/wiki/')[1],seg.strip()[:260]))
    if len(got)==1:
        t,q=list(got.items())[0];OUT.append([r['i'],t,'w'+q[0][0],q[0][1]]);C['wiki']+=1
print(C);json.dump(OUT,open(A.S+'v235/tq0.json','w'))
for i,t,s,l in OUT: r=R[i];print(r['k'].split('|',1)[1],r['e'].split(':')[1],r['a'],r['b'],r['hp'],'->',t,'|',r['t'][:46],'|',s[:50],'|',l[:200])
