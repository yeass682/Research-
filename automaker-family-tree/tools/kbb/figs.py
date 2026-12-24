import sys,re,importlib,core,fact
for a in sys.argv[1:]: importlib.import_module(a)
bad=0
for e,rs in core.ROWS.items():
    for r in rs:
        u=r[7]['source']
        if '/wiki/' not in u: continue
        t=fact.T(u)
        if t is None: print('NOPAGE',u);bad+=1;continue
        m=re.search(r'Converted from the printed (\d+) kW(?: and (\d+) N·m)?',r[7]['note'])
        for v,i in ((r[3],0),(r[4],1)):
            if not v: continue
            if m:
                q=int(m[i+1]);w=round(q*(1.34102 if i==0 else .737562))
                if w!=v or not re.search(r'(?<!\d)%d(?!\d)'%q,t): print('CONV',r[0],r[1],v,q,w);bad+=1
            else:
                L=[x.start() for x in re.finditer(r'(?<![\d.])%d(?![\d]|\.\d)'%v,t)]
                pat=r'hp|horsepower|bhp|kW|PS' if i==0 else r'lb|Nm|N⋅m'
                if not any(re.search(pat,t[max(0,p-30):p+45]) for p in L): print('FIG',r[0],r[1],'hp' if i==0 else 'tq',v,r[5]);bad+=1
print('bad figures',bad)
