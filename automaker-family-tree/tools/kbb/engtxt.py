# sentences of the model descriptions that mention an engine
import od,re,sys
for u in sorted([u for u in od.IX if re.search(sys.argv[1],u) and re.search(r'/19\d\d-',u)],key=lambda u:u.split('/')[-2]):
    t=od.text(u).replace('\\','').replace('\xa0',' ');i=t.find('HISTORICAL');i=i if i>0 else 6000
    t=t[i:t.find('Displacement')];t=re.sub(r'!?\[([^\]]*)\]\([^)]*\)',r'\1',t);t=re.sub(r'\*|_','',t)
    print('##',u.split('/')[-2])
    cur=''
    for p in t.split('\n'):
        p=p.strip()
        if not p: continue
        S=[s for s in re.split(r'(?<=[.!]) +(?=[A-Z])',p) if re.search(r'horsepower|\bHP\b|\bCID\b|V-?8|six-cyl|\bI-6|carburet|hemi',s,re.I)]
        if S: print('  ',p[:28],'::',' '.join(S)[:int(sys.argv[2])])
