import re,glob,json,os
D={};bad=[]
for f in sorted(glob.glob('pages/kbb*specs*')):
    t=open(f,encoding='utf8').read()
    m=re.search(r'kbb\.com_(.+)_(\d{4})_specs',f)
    if not m: continue
    # slug from path
    b=re.search(r'\n(\d{4}) ([^\n]+?) Specs, Features & Options',t)
    slug=m.group(1).replace('_','/',1);y=int(m.group(2))
    if not b:
        o=re.search(r'\n(\d{4}) [^\n]+ (?:Price, Value|Price, Cost|Depreciation|Prices)',t[:3000])
        cr=re.search(r'\nUsed (\d{4}) |\n(\d{4}) [^\n]*Overview',t)
        yy=int((o.group(1) if o else 0) or 0)
        if not yy:
            o=re.search(r'\n(?:Used )?(\d{4}) [^\n]+? Price, (?:Reviews|Cost-to-Own)',t[:1500]);hd=re.findall(r'\nUsed (\d{4}) |\n(\d{4}) [A-Z][^\n]{3,60}\n',t[1500:])
            if o and hd and all(int(p or q)==int(o.group(1)) for p,q in hd[:2]): yy=int(o.group(1))
        g=lambda k:(re.search(r'\|\s*\|\s*'+k+r'\s*\|\s*([^|\n]*?)\s*\|',t) or [0,''])[1]
        st=list(dict.fromkeys(re.findall(r'\|  \| \[([^\]]+)\]\(/',t)))
        if yy!=y or not g('Horsepower'): bad.append((slug,y,yy,g('Horsepower')));continue
        D[slug+'/'+str(y)]=dict(n=0,old=1,names=st,styles=[],cols=[dict(t='ALL',hp=g('Horsepower'),tq=g('Torque'),e=g('Engine'),tow=g('Max Towing Capacity') or g('Towing Capacity') or g('Maximum Towing[^|]*'),f=g('Fuel Type'))]);continue
    if int(b.group(1))!=y: bad.append((slug,y,b.group(1)));continue
    L=[l.strip() for l in t.split('\n')]
    L=[l for l in L if l]
    names=[]
    for i,l in enumerate(L):
        if re.match(r'^\d+ of \d+$',l): names.append(re.sub(r'^!?\[?(.*?)( image\]?.*)?$',r'\1',L[i+1]))
    G={}
    for l in L:
        if l.startswith('|'):
            c=[x.strip() for x in l.strip('|').split('|')]
            c=[x for x in c]
            if len(c)>=3 and c[1]: G.setdefault(c[1],[]).extend(c[2:-1] if c[-1]=='' else c[2:])
    n=len(G.get('Engine',[])or G.get('Horsepower',[]))
    def blk(h,n):
        for i,l in enumerate(L):
            if l==h: return L[i+1:i+1+n]
        return []
    tq=blk('Torque',n);dr=blk('Drivetrain',n) or blk('Drive Type',n)
    styles=list(dict.fromkeys(re.findall(r'styles/\?style=([a-z0-9-]+)',t)))
    cols=[]
    for i in range(n):
        g=lambda k:(G.get(k,[])+['']*n)[i]
        cols.append(dict(t=names[i] if len(names)==n else None,hp=g('Horsepower'),tq=tq[i] if i<len(tq) else '',e=g('Engine'),tow=g('Towing Capacity') or g('Max Towing Capacity'),f=g('Fuel Type')))
    D[slug+'/'+str(y)]=dict(n=n,names=names,styles=styles,cols=cols)
def num(x):
    m=re.match(r'([\d,]+)',x or '');return int(m[1].replace(',','')) if m else 0
json.dump(D,open('kbb.json','w'),indent=0)
print(len(D),'bad',bad)
print('mismatch',[k for k,v in D.items() if v['n']!=len(v['names'])][:200])

out={}
for k,v in D.items():
    sl,y=k.rsplit('/',1);g={}
    for c in v['cols']:
        g.setdefault((num(c['hp']),num(c['tq']),re.sub(' Liter','',c['e']),num(c['tow'])),[]).append(c['t'] or '?')
    out.setdefault(sl,{})[int(y)]=[(a,(v['names'] if v.get('old') else b)) for a,b in g.items()]
with open('kbb.txt','w') as f:
    for sl in sorted(out):
        f.write('## '+sl+'\n')
        for y in sorted(out[sl]):
            for i,(a,b) in enumerate(out[sl][y]):
                f.write('%s %s/%s %s%s [%s]%s\n'%(y if i==0 else '    ',a[0] or '-',a[1] or '-',a[2],' tow%d'%a[3] if a[3] else '',', '.join(re.sub(r' (Sport Utility|SUV|Sedan|Coupe|Convertible|Hatchback|Wagon|Minivan|Van|Pickup)( \d+D)?$',lambda m:'' if m[1] in('Sport Utility','SUV','Sedan') else ' '+m[1][:4],x) for x in b),' (old)' if D[sl+'/%d'%y].get('old') else ''))
