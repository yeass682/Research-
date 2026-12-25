import sys,re,importlib,core,fact
for a in sys.argv[1:]: importlib.import_module(a)
for e,rs in core.ROWS.items():
    for r in rs:
        u=r[7]['source']
        if r[4] or '/wiki/' not in u: continue
        t=re.sub(r'\s*\n[\s|]*',' / ',fact.T(u))
        S=set()
        for m in re.finditer(r'(?<![\d.,–-])%d(?!\d|\.\d)'%r[3],t):
            if not re.search('hp|kW|PS|horse',t[max(0,m.start()-22):m.start()+22]): continue
            s=t[m.start():m.start()+120]
            q=re.search(r'(\d+(?:\.\d)?) (?:lb|pound)',s)
            n=re.search(r'\d+ N.m',s)
            if q or n: S.add(s)
        if S: print(f"[{r[0].split('|',1)[1]}|{r[1]}-{r[2]}|{r[3]}|{r[5][:34]}]",' ~~ '.join(sorted(S)[:2]))
