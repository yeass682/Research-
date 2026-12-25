import re,glob,json,collections
K=json.load(open('../v225/kbb.json'));O={}
for f in glob.glob('../v225/pages/kbb*specs*'):
    m=re.search(r'kbb\.com_(.+)_(\d{4})_specs',f);k=m[1].replace('_','/',1)+'/'+m[2]
    if k not in K: continue
    t=open(f,encoding='utf8').read()
    r=re.search(r'\nHorsepower\s*\n+\s*(\d+)(?:\s*-\s*(\d+))? hp',t);e=re.search(r'\nEngine Options\s*\n((?:\s*\*   .*\n)+)',t)
    e1=re.search(r'\nEngine\s*\n+([^\n]*)\n',t)
    L=[x.strip()[4:].strip() for x in e[1].strip().split('\n')] if e else ([e1[1].strip()] if e1 else [])
    if r: O[k]=dict(lo=int(r[1]),hi=int(r[2] or r[1]),eng=L)
json.dump(O,open('opt.json','w'));print(len(O),'of',len(K),collections.Counter(len(v['eng']) for v in O.values()))
