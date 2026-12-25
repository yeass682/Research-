# prints the page text around each row's hp figure
import sys,re,importlib,core,fact
for a in sys.argv[1:]: importlib.import_module(a)
R=[]
for e,rs in core.ROWS.items():
    for r in rs: R.append((r,e))
cur=None
for r,e in R:
    u=r[7]['source']
    if '/wiki/' not in u: continue
    t=re.sub(r'\s*\n[\s|]*',' / ',fact.T(u));hp,tq=r[3],r[4]
    m=re.search(r'printed (\d+) kW',r[7]['note'])
    L=[x.start() for x in re.finditer(r'(?<![\d.,])%d(?![\d]|\.\d)'%(int(m[1]) if m else hp),t) if re.search('hp|kW|PS|horse',t[max(0,x.start()-22):x.start()+22])]
    if tq: L=[p for p in L if re.search(r'(?<!\d)%d(?!\d)'%tq,t[p:p+160])] or L
    out=' ~~ '.join(t[max(0,p-130):p+14] for p in L[:2])
    print(f"[{r[0].split('|',1)[0]} {r[0].split('|')[-1]}|{r[1]}-{r[2]}|{hp}/{tq}|{r[5][:46]}] {out}")
