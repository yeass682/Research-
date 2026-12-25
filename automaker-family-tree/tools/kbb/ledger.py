import json,re,collections,sys
sys.path.insert(0,'.');import czl
P=json.load(open('pwfull.json'));A=json.load(open('also_const.json'));CZ=czl.load()
def host(u):
    if not u: return ''
    if u[0]=='u' and u[1:5]=='http': u=u[1:]
    if u[0]=='k': return 'KBB'
    if u[0]=='w': return 'Wikipedia'
    for a,b in (('kbb.com','KBB'),('wikipedia','Wikipedia'),('over-drive','OD'),('musclecarclub','MCC'),('conceptcarz','CZ'),('carvana','Carvana'),('cars.com','Cars.com'),('auto-data','AutoData')):
        if a in u: return b
    m=re.search(r'//(?:www\.)?([^/]+)',u);return m[1] if m else u[:12]
F=collections.defaultdict(set) # (eid)->{(y1,y2,hp,tq,host,model)}
for r in P:
    if r[7]: F[r[1]].add((r[2],r[3],r[4],r[5] or 0,host(r[7]),r[0].split('|')[-1]))
for (e,k,y1,y2,hp,tq),*c in A:
    for x in c: F[e].add((y1,y2,hp,tq or 0,host(x[0]),k.split('|')[-1]))
D=json.load(open('differ.json'));out=[]
for i,(k,t) in enumerate(D.items()):
    e,m,y,h=k.split('|');y=int(y);h=float(h)
    ev=collections.defaultdict(set)
    for a,b,hp,tq,ho,mm in F.get(e,()):
        if a-1<=y<=b+1 and abs(hp-h)<=max(25,h*.12): ev[(hp,tq)].add(ho+('' if mm==m or m in mm else '~'))
    # conceptcarz raw: same model name word and year
    w=m.split()[0].lower()
    for sid,v in CZ.items():
        if v['y']==y and w in v['t'].lower():
            for x in v['e']:
                if abs(x[1]-h)<=max(25,h*.12): ev[(int(x[1]),int(x[2]))].add('CZraw'+str(x[0]))
    out.append((i,k,t,ev))
if __name__=='__main__':
    L=open('dlist.txt').read().split('\n')
    a,b=int(sys.argv[1]),int(sys.argv[2])
    for i,k,t,ev in out[a:b]:
        print(L[i]);h=float(k.split('|')[3])
        s=['%g/%g:%s'%(x[0],x[1],','.join(sorted(v))) for x,v in sorted(ev.items(),key=lambda z:abs(z[0][0]-h))[:6]]
        if s: print('     >',' '.join(s)[:260])
