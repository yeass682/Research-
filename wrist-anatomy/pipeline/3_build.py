"""Turn the merged atlas into the web model.
usage: 3_build.py DATA_DIR WEB_DIR   reads zb.pkl + WEB_DIR/anatomy.json, writes model-data.json (vertex data as base64, so any web host serves it) + model.json
Units: cm. Origin: centre of the capitate head (the wrist's pivot, Youm 1978). +Y to fingertips, +Z out of the palm, +X to the thumb."""
import base64,pickle,json,sys,re,numpy as np,trimesh,mapbox_earcut as earcut,fast_simplification
from scipy.spatial import cKDTree,ConvexHull
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
D,W=sys.argv[1:3];R=pickle.load(open(f'{D}/zb.pkl','rb'));A=json.load(open(f'{W}/anatomy.json'))
nz=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
sm=lambda x:(lambda t:t*t*(3-2*t))(np.clip(x,0,1))
def sphere(p):
    M=np.c_[2*p,np.ones(len(p))];x=np.linalg.lstsq(M,(p**2).sum(1),rcond=None)[0];return x[:3],np.sqrt(max(x[3]+x[:3]@x[:3],0))
# ---------- frame
raw=lambda n:R[n]['v']
cap=raw('Capitate bone.r');zmax=cap[:,2].max();C,rad=sphere(cap[cap[:,2]>zmax-.006]);print('capitate head radius mm',round(rad*1000,1))
def axis(v):
    c=v.mean(0);u=np.linalg.svd(v-c,full_matrices=False)[2][0];return u if u[2]<0 else -u
rv=raw('Radius.r');d=nz(nz(axis(rv[(rv[:,2]>.88)&(rv[:,2]<1.0)]))+nz(axis(raw('Third metacarpal bone.r'))))
ax_deg=np.degrees(np.arccos(axis(rv[(rv[:,2]>.88)&(rv[:,2]<1.0)])@axis(raw('Third metacarpal bone.r'))));print('forearm to hand angle at rest',round(ax_deg,1))
mc=[raw(f'{k} metacarpal bone.r') for k in('Second','Third','Fourth','Fifth')];pts=np.array([m[np.argsort(m@d)[s]].mean(0) for m in mc for s in(slice(0,20),slice(-20,None))])
p=np.linalg.svd(pts-pts.mean(0))[2][2];p=p if p[1]<0 else -p;p=nz(p-d*(p@d));Fr=np.stack([np.cross(d,p),d,p])
X=lambda v:(v-C)@Fr.T*100
V={n:dict(v=X(r['v']),t=r['t'],mi=r['mi'],mats=r['mats'],raw=(X(r['raw'][0]),r['raw'][1]) if r.get('raw') else None) for n,r in R.items()}
# ---------- mesh helpers
def weld(v,t,mi):
    u,i=np.unique(np.round(v,4),axis=0,return_inverse=True);i=i.ravel();t=i[t];k=(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2]);return u,t[k],mi[k]
def loop(v,t,mi):
    try: nv,nt=trimesh.remesh.subdivide_loop(v,t,1);return nv,nt,np.repeat(mi,4)
    except Exception:
        nv,nt=trimesh.remesh.subdivide(v,t);return nv,nt,np.tile(mi,4) if len(nt)==4*len(t) else np.zeros(len(nt),int)
def fine(v,t,mi,mx):
    for _ in range(6):
        e=np.linalg.norm(v[t]-v[np.roll(t,-1,1)],axis=2).max(1);b=e>mx
        if not b.any(): break
        # split longest edges consistently
        E={};T=[];M=[];v=list(v);eds=np.sort(np.stack([t,np.roll(t,-1,1)],2),2);L=np.linalg.norm(np.array(v)[t]-np.array(v)[np.roll(t,-1,1)],axis=2)
        def mid(a,b):
            k=(min(a,b),max(a,b))
            if k not in E: E[k]=len(v);v.append((v[a]+v[b])/2)
            return E[k]
        for f,l,m in zip(t,L,mi):
            q=[mid(f[i],f[(i+1)%3]) if l[i]>mx else None for i in range(3)];n=sum(x is not None for x in q)
            if n==0:T.append(f);M.append(m);continue
            if n==3:T+=[(f[0],q[0],q[2]),(q[0],f[1],q[1]),(q[2],q[1],f[2]),(q[0],q[1],q[2])];M+=[m]*4;continue
            while (q[0] is None) or (n==2 and q[1] is None): f=np.roll(f,-1);q=q[1:]+q[:1]
            if n==1:T+=[(f[0],q[0],f[2]),(q[0],f[1],f[2])];M+=[m]*2
            else:T+=[(q[0],f[1],q[1]),(f[0],q[0],q[1]),(f[0],q[1],f[2])];M+=[m]*3
        v=np.array(v);t=np.array(T);mi=np.array(M)
    return v,t,mi
def normals(v,t):
    f=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]);n=np.zeros_like(v)
    for i in range(3): np.add.at(n,t[:,i],f)
    return nz(n)
CUT=-10.5;cn=np.array([0,1.,0])
def clip(v,t,mi,cap=True):
    """keep y>CUT; returns v,t,mi with cap faces as material 9"""
    s=v[:,1]-CUT
    if (s>0).all(): return v,t,mi
    v=list(v);T=[];M=[];seg=[];E={}
    def x(a,b):
        k=(min(a,b),max(a,b))
        if k not in E: f=s[a]/(s[a]-s[b]);E[k]=len(v);v.append(v[a]+(v[b]-v[a])*f)
        return E[k]
    for f,m in zip(t,mi):
        k=s[f]>0;n=k.sum()
        if n==3:T.append(f);M.append(m)
        elif n:
            while not(k[0] and (n==1 or k[1]) and not k[2]): f=np.roll(f,-1);k=np.roll(k,-1)
            if n==1:a,b=x(f[0],f[1]),x(f[0],f[2]);T.append((f[0],a,b));M.append(m)
            else:a,b=x(f[1],f[2]),x(f[0],f[2]);T+=[(f[0],f[1],a),(f[0],a,b)];M+=[m]*2
            seg.append((a,b))
    v=np.array(v)
    if cap and seg:
        nx={};[nx.setdefault(a,[]).append(b) or nx.setdefault(b,[]).append(a) for a,b in seg];seen=set();loops=[]
        for a in nx:
            if a in seen: continue
            L=[a];seen.add(a)
            while True:
                c=[b for b in nx[L[-1]] if b not in seen]
                if not c: break
                L.append(c[0]);seen.add(c[0])
            if len(L)>4: loops.append(L)
        for L in loops:
            P=v[L];tri=earcut.triangulate_float64(P[:,[0,2]],np.array([len(L)],np.uint32)).reshape(-1,3);o=len(v);v=np.r_[v,P]
            for q in tri:
                q=q+o
                if np.cross(v[q[1]]-v[q[0]],v[q[2]]-v[q[0]])[1]>0:q=q[::-1]
                T.append(q);M.append(9)
    t=np.array(T);mi=np.array(M);u,i=np.unique(t,return_inverse=True);return v[u],i.reshape(-1,3),mi
def simp(v,t,mi,n):
    if len(t)<=n: return v,t,mi
    c0=v[t].mean(1);v,t=fast_simplification.simplify(v.astype(np.float32),t.astype(np.int32),target_count=n);v=v.astype(float);t=t.astype(int)
    return v,t,mi[cKDTree(c0).query(v[t].mean(1))[1]]
# ---------- bones and rig
BN=['root','scaphoid','lunate','triquetrum','row2','mc4','mc5','mc1','t1','t3']+[f'f{f}{k}' for f in(2,3,4,5) for k in(1,2,3)];BI={n:i for i,n in enumerate(BN)}
O={2:'Second',3:'Third',4:'Fourth',5:'Fifth',1:'First'}
B={'Radius.r':'root','Ulna.r':'root','Scaphoid bone.r':'scaphoid','Lunate bone.r':'lunate','Triquetrum bone.r':'triquetrum','Pisiform bone.r':'triquetrum','Trapezium bone.r':'row2','Trapezoid bone.r':'row2','Capitate bone.r':'row2','Hamate bone.r':'row2','Second metacarpal bone.r':'row2','Third metacarpal bone.r':'row2','Fourth metacarpal bone.r':'mc4','Fifth metacarpal bone.r':'mc5','First metacarpal bone.r':'mc1'}
for f in(2,3,4,5):
    for k,q in((1,'Proximal'),(2,'Middle'),(3,'Distal')): B[f'{q} phalanx of {O[f].lower()} finger of hand.r']=f'f{f}{k}'
B['Proximal phalanx of first finger of hand.r']='t1';B['Distal phalanx of first finger of hand.r']='t3'
bm={}
for n in B:
    v,t,mi=weld(V[n]['v'],V[n]['t'],V[n]['mi'])
    if len(t)<1500: v,t,mi=loop(v,t,mi)
    v,t,mi=clip(v,t,mi);bm[n]=(v,t,mi)
def samp(ns,k=9000):
    P=[];N=[]
    for n in ns: m=trimesh.Trimesh(*bm[n][:2],process=False);q,i=trimesh.sample.sample_surface(m,k,seed=2);P.append(q);N.append(m.face_normals[i])
    return np.concatenate(P),np.concatenate(N)
SP={b:samp([n for n in B if B[n]==b],2500 if b=='row2' else 6000) for b in BN}
allP=np.concatenate([SP[b][0] for b in BN]);allN=np.concatenate([SP[b][1] for b in BN]);KD=cKDTree(allP);KB={b:cKDTree(SP[b][0]) for b in BN}
def ends(n,near=None):
    """proximal and distal end centres of a long bone (raw atlas mesh), and its axis"""
    v=V[n]['v'];c=v.mean(0);u=np.linalg.svd(v-c,full_matrices=False)[2][0];u=u if u[1]>0 else -u;s=(v-c)@u;return c+u*s.min(),c+u*s.max(),u,v,s
def joint(prox):
    a,b,u,v,s=ends(prox);r=V[prox];tv=r['t'][r['mi']==1];k=np.unique(tv);k=k[(s[k]>np.quantile(s,.72))];q=v[k];c,rr=sphere(q) if len(q)>8 else (None,9)
    if not(.25<rr<1.1): w=.42;c=b-u*w;print('  joint fallback',prox,round(rr,2))
    return c
nm=lambda f,k:f'{ {1:"Proximal",2:"Middle",3:"Distal"}[k]} phalanx of {O[f].lower()} finger of hand.r'
rig=dict(bones=BN,joints={})
CH={}
def rot_sign(a,u): return a if np.cross(a,u)[2]>0 else -a
for f in(2,3,4,5):
    J=[joint(f'{O[f]} metacarpal bone.r'),joint(nm(f,1)),joint(nm(f,2)),ends(nm(f,3))[1]];Q=np.array(J);U=nz(np.diff(Q,axis=0));mu=ends(f'{O[f]} metacarpal bone.r')[2]
    a=np.linalg.svd(Q-Q.mean(0))[2][2];a=rot_sign(a,U[1]);side=nz(np.cross(U[0],[0,0,1]));a=nz(a+.6*side)
    ang=lambda p,q:np.degrees(np.arctan2(np.cross(p,q)@a,p@q));rest=[ang(mu,U[0]),ang(U[0],U[1]),ang(U[1],U[2])]
    for k in range(3): ak=nz(a-U[k]*(a@U[k]));rig['joints'][f'f{f}{k+1}']=dict(c=J[k],a=ak,b=nz(np.cross(U[k],ak)),u=U[k],rest=rest[k])
    CH[f]=[(J[0],nz(mu+U[0]),.62),(J[1],nz(U[0]+U[1]),.5),(J[2],nz(U[1]+U[2]),.42)]
    print('finger',f,'rest flexion',np.round(rest,0),'lengths',np.round(np.linalg.norm(np.diff(Q,axis=0),axis=1),2))
m1=ends('First metacarpal bone.r');tj=[m1[0]+m1[2]*.1,joint('First metacarpal bone.r'),joint(nm(1,1)),ends(nm(1,3))[1]];Q=np.array(tj);U=nz(np.diff(Q,axis=0))
a=np.linalg.svd(Q-Q.mean(0))[2][2];a=a if np.cross(a,U[1])@np.array([-1,0,.4])>0 else -a
for k,n in enumerate(('mc1','t1','t3')): ak=nz(a-U[k]*(a@U[k]));rig['joints'][n]=dict(c=tj[k],a=ak,b=nz(np.cross(U[k],ak)),u=U[k],rest=0)
CH[1]=[(tj[0],U[0],.6),(tj[1],nz(U[0]+U[1]),.6),(tj[2],nz(U[1]+U[2]),.5)]
for f in(4,5):
    e=ends(f'{O[f]} metacarpal bone.r');rig['joints'][f'mc{f}']=dict(c=e[0],a=rot_sign(nz(np.cross(e[2],[0,0,1])),e[2]),b=np.array([0,0,1.]),u=e[2],rest=0)
RAY={1:(['mc1','t1','t3'],['row2','mc1','t1','t3']),2:(['f21','f22','f23'],['row2','f21','f22','f23']),3:(['f31','f32','f33'],['row2','f31','f32','f33']),4:(['mc4','f41','f42','f43'],['mc4','f41','f42','f43']),5:(['mc5','f51','f52','f53'],['mc5','f51','f52','f53'])}
RK={f:cKDTree(np.concatenate([SP[b][0] for b in RAY[f][0]]+([samp([f'{O[f]} metacarpal bone.r'],4000)[0]] if f in(2,3) else []))) for f in RAY}
def adj(n,t):
    e=np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]);e=np.r_[e,e[:,::-1]];M=coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(n,n)).tocsr();M.data[:]=1;return M
def smooth(w,v,t,it):
    if not it: return w
    M=adj(len(v),t);deg=np.asarray(M.sum(1)).ravel()[:,None]
    for _ in range(it): w=.5*w+.5*(M@w)/np.maximum(deg,1)
    return w
def chain(v,sig=.18):
    w=np.zeros((len(v),len(BN)));ds=np.stack([RK[f].query(v)[0] for f in RAY],1);q=np.exp(-(ds-ds.min(1,keepdims=True))/sig);q/=q.sum(1,keepdims=True)
    tw=sm((v[:,1]+1.9)/2.6)
    for i,f in enumerate(RAY):
        c=[np.ones(len(v))]
        for cj,u,h in CH[f]:
            s=sm(((v-cj)@u+h)/(2*h));c.append(c[-1]*s);c[-2]=c[-2]*(1-s)
        for b,x in zip(RAY[f][1],c): w[:,BI[b]]+=q[:,i]*x*tw
    w[:,0]+=1-tw;return w
def attach(v,bs,sig=.07):
    ds=np.stack([KB[b].query(v)[0] for b in bs],1);q=np.exp(-(ds-ds.min(1,keepdims=True))/sig);q/=q.sum(1,keepdims=True);w=np.zeros((len(v),len(BN)));w[:,[BI[b] for b in bs]]=q;return w
def rigid(v,t,bs=None):
    w=np.zeros((len(v),len(BN)));lab=trimesh.graph.connected_component_labels(np.concatenate([t[:,[0,1]],t[:,[1,2]]]),node_count=len(v))
    for l in np.unique(lab): k=lab==l;dd={b:np.quantile(KB[b].query(v[k])[0],.3) for b in(bs or BN)};w[k,BI[min(dd,key=dd.get)]]=1
    return w
# ---------- thin sheets (ligaments, bands)
def tri(polys): return np.array([(p[0],p[i],p[i+1]) for p in polys for i in range(1,len(p)-1)])
def drape(v,t,gap,push=True,it=6):
    v,t,_=fine(v,t,np.zeros(len(t),int),.16)
    if push:
        M=adj(len(v),t);deg=np.asarray(M.sum(1)).ravel()[:,None]
        for i in range(it):
            if i<it-1: v=.6*v+.4*(M@v)/np.maximum(deg,1)
            d_,j=KD.query(v,k=1);sd=((v-allP[j])*allN[j]).sum(1);k=(sd<gap)&(d_<.6);v[k]+=allN[j[k]]*(gap-sd[k])[:,None]
    return v,t
def thick(v,t,h):
    """lens-shaped slab: full thickness in the middle, thin at the rim"""
    n=normals(v,t);e=np.sort(np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]),1);u,c=np.unique(e,axis=0,return_counts=True);rim=np.unique(u[c==1]);d_=np.full(len(v),1.)
    if len(rim): d_=cKDTree(v[rim]).query(v)[0]
    k=(.25+.75*sm(d_/.14))*h/2;N=len(v);b=[tuple(x) for x in np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]])];S=set(b);T=[*t,*(t[:,::-1]+N)]
    for a,c_ in b:
        if (c_,a) not in S:T+=[(c_,a,a+N),(c_,a+N,c_+N)]
    return np.r_[v+n*k[:,None],v-n*k[:,None]],np.array(T)
def ribbon(a,b,w0,w1,n=14,m=6):
    """sheet from segment a=(p,q) to segment b=(p,q)"""
    P=[];s=np.linspace(0,1,n)[:,None]
    for k in np.linspace(0,1,m): P.append((a[0]*(1-k)+a[1]*k)*(1-s)+(b[0]*(1-k)+b[1]*k)*s)
    P=np.stack(P);i=np.arange(m*n).reshape(m,n);t=np.concatenate([np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:]],-1).reshape(-1,3),np.stack([i[:-1,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,3)]);return P.reshape(-1,3),t
def grid(P):
    m,n=P.shape[:2];i=np.arange(m*n).reshape(m,n);return P.reshape(-1,3),np.concatenate([np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:]],-1).reshape(-1,3),np.stack([i[:-1,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,3)])
def lip(P,x0,x1,dirn):
    k=(P[:,0]>min(x0,x1))&(P[:,0]<max(x0,x1));q=P[k];s=q@dirn;return q[s>np.quantile(s,.985)].mean(0)
def built(tag):
    ra=SP['root'][0];ra=ra[(ra[:,0]>-.7)&(ra[:,1]>-3)];lu=SP['lunate'][0];xs=np.quantile(ra[:,0],[.01,.99]);w=xs[1]-xs[0];lx=np.quantile(lu[:,0],[.03,.97]);lw=lx[1]-lx[0];vol=nz(np.array([0,.45,1.]));f=lambda k:xs[1]-k*w
    if tag=='@lrl': a=(lip(ra,f(.30),f(.38),vol),lip(ra,f(.45),f(.53),vol));z=nz(np.array([0,.35,1.]));b=(lip(lu,lx[0]+.50*lw,lx[0]+.62*lw,z),lip(lu,lx[0]+.18*lw,lx[0]+.32*lw,z));g=.13
    if tag=='@srl': a=(lip(ra,f(.58),f(.66),vol),lip(ra,f(.80),f(.90),vol));z=nz(np.array([0,-.3,1.]));b=(lip(lu,lx[0]+.75*lw,lx[0]+.95*lw,z),lip(lu,lx[0]+.40*lw,lx[0]+.52*lw,z));g=.06
    v,t=ribbon(a,b,0,0);v,t=drape(v,t,g);return thick(v,t,.1)
def link(a,b):
    """C-shaped link round the back, near side and palm side of the joint between two bones (Eschweiler 2022)"""
    P,Q=SP[a][0],SP[b][0];da=KB[b].query(P)[0];db=KB[a].query(Q)[0];pa,qb=P[da<np.quantile(da,.12)],Q[db<np.quantile(db,.12)];c=(pa.mean(0)+qb.mean(0))/2;u=nz(qb.mean(0)-pa.mean(0));e1=nz(np.array([0,0,1.])-u*u[2]);e2=np.cross(u,e1);e2=e2 if e2[1]<0 else -e2
    G=[]
    for th in np.linspace(-.25,np.pi+.25,22):
        e=np.cos(th)*e1+np.sin(th)*e2;row=[]
        for S in(pa,qb): s=(S-c)@e;off=np.abs((S-c)@np.cross(u,e));k=off<.16;k=k if k.any() else off<9;q=S[k];row.append(q[np.argmax((q-c)@e)])
        x,y=row;row=[x+(y-x)*k-u*(.12*(1-2*k)) for k in np.linspace(0,1,6)];G.append(row)
    G=np.array(G);G[1:-1]=(G[:-2]+2*G[1:-1]+G[2:])/4;v,t=grid(G);v,t=drape(v,t,.05,it=4);n=normals(v,t)
    if ((v-c)*n).sum()<0:t=t[:,::-1]
    return thick(v,t,.09)
def pulleys():
    fl=[n for n in V if n.endswith('.r') and ('lexor digitorum superficialis' in n or 'lexor digitorum profundus' in n)];T=[]
    for n in fl: r=V[n];T.append(r['v'][np.unique(r['t'][r['mi']==1])])
    T=np.concatenate(T);r=V['Flexor pollicis longus.r'];Tt=r['v'][np.unique(r['t'][r['mi']==1])];VV=[];TT=[];WW=[];o=0;info=[]
    for f in(1,2,3,4,5):
        jn=['t1','t3'] if f==1 else [f'f{f}{k}' for k in(1,2,3)];J=[rig['joints'][n] for n in jn];tip=ends(nm(f,3))[1];c=[j['c'] for j in J]+[tip];tn=Tt if f==1 else T;mcu=ends(f'{O[f]} metacarpal bone.r')[2]
        spec=[(0,-.02,.62,'t1',0,'A1'),(0,.5,.55,'t1',.45,'oblique'),(1,0,.5,'t3',0,'A2')] if f==1 else [(0,-.02,.6,f'f{f}1',0,'A1'),(0,.40,.0,f'f{f}1',0,'A2'),(1,0,.26,f'f{f}2',0,'A3'),(1,.5,.0,f'f{f}2',0,'A4'),(2,0,.22,f'f{f}3',0,'A5')]
        for (k,s,w,bone,skew,lab) in spec:
            L=np.linalg.norm(c[k+1]-c[k]);u=nz(c[k+1]-c[k]);
            if s<=0: u=nz(u+(nz(c[k]-c[k-1]) if k else mcu))
            w=w or {'A2':.40,'A4':.30}[lab]*L;cen=c[k]+(c[k+1]-c[k])*max(s,0);a=nz(J[k]['a']-u*(u@J[k]['a']));n=np.cross(a,u);n=n if n@J[k]['b']*(1) else n
            tc=tn[np.linalg.norm(tn-cen,axis=1)<1.1]
            if len(tc)<5: print('  no tendon near',f,lab);continue
            n=n if (tc.mean(0)-cen)@n>0 else -n;bs=np.concatenate([SP[b][0] for b in ([jn[k]]+([jn[k-1]] if k else [])+([] if k else ['mc1' if f==1 else RAY[f][1][0]]))]);G=[]
            for q in np.linspace(-.5,.5,5):
                o_=cen+u*q*w;sl=lambda P,h:P[np.abs((P-o_)@u)<h];tt=sl(tn,.35);tt=tt[np.linalg.norm(tt-o_,axis=1)<1.0];bb=sl(bs,.12);bb=bb[np.linalg.norm(bb-o_,axis=1)<1.1]
                xy=lambda P:np.c_[(P-o_)@a,(P-o_)@n];bt=xy(bb);tt=xy(tt)
                if len(tt)<4 or len(bt)<6: continue
                lo,hi=np.quantile(bt[:,0],[.04,.96]);top=np.quantile(bt[:,1],.9);n0=top-.18;P=np.r_[tt,[[lo,n0],[hi,n0]]];P=P[P[:,1]>n0-.01];h=P[ConvexHull(P).vertices];h=h[np.argsort(-np.arctan2(h[:,1]-n0+1e-6,h[:,0]-(lo+hi)/2))]
                h=h[(h[:,1]>n0-.02)];h=np.r_[[[lo,n0]],h[(h[:,0]>lo+.02)&(h[:,0]<hi-.02)],[[hi,n0]]];h=h[np.argsort(h[:,0],kind='stable')];cc=np.array([(lo+hi)/2,n0]);h=cc+(h-cc)*1.0+nz(h-cc)*.05
                l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(h,axis=0),axis=1))];z=np.linspace(0,l[-1],15);h=np.c_[np.interp(z,l,h[:,0]),np.interp(z,l,h[:,1])];sk=np.linspace(-1,1,15)*skew
                G.append(o_+h[:,:1]*a+h[:,1:]*n+sk[:,None]*u*.5)
            if len(G)<3: print('  skipped',f,lab);continue
            G=np.array(G);G=np.repeat(G.mean(0)[None],len(G),0)*.5+G*.5+0;v,t=grid(G);v,t,_=fine(v,t,np.zeros(len(t),int),.2);nn=normals(v,t)
            if ((v-cen)*nn).sum()<0:t=t[:,::-1]
            v,t=thick(v,t,.075);VV.append(v);TT.append(t+o);o+=len(v);w_=np.zeros((len(v),len(BN)));w_[:,BI[bone]]=1;WW.append(w_);info.append(f'{f}{lab}')
    print('pulleys built:',' '.join(info));return np.concatenate(VV),np.concatenate(TT),np.concatenate(WW)
# ---------- fibre direction and distance along the muscle
def fibres(v,t,seeds):
    e=np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]);l=np.linalg.norm(v[e[:,0]]-v[e[:,1]],axis=1)+1e-5;M=coo_matrix((l,(e[:,0],e[:,1])),(len(v),)*2).tocsr();M=M.maximum(M.T);g=dijkstra(M,indices=seeds,min_only=True)
    bad=~np.isfinite(g)
    if bad.any(): j=cKDTree(v[~bad]).query(v[bad])[1];g[bad]=g[~bad][j]
    g=smooth(g[:,None],v,t,6)[:,0];a,b,c=v[t[:,0]],v[t[:,1]],v[t[:,2]];n=np.cross(b-a,c-a);A2=np.maximum((n**2).sum(1),1e-12)[:,None]
    gr=(np.cross(n,c-b)*g[t[:,0]][:,None]+np.cross(n,a-c)*g[t[:,1]][:,None]+np.cross(n,b-a)*g[t[:,2]][:,None])/A2;d_=np.zeros_like(v)
    for i in range(3): np.add.at(d_,t[:,i],nz(gr))
    return g,nz(smooth(d_,v,t,8))
# ---------- assemble
out=[];spots=[]
def put(id,layer,v,t,w,g=None,fd=None,bulge=None,cap=None,n=None):
    k=np.unique(t);r=np.full(len(v),-1);r[k]=np.arange(len(k));n=normals(v,t) if n is None else n;z=np.zeros(len(v))
    out.append(dict(id=id,layer=layer,v=v[k],t=r[t],n=n[k],w=w[k],g=(z if g is None else g)[k],fd=(np.zeros_like(v) if fd is None else fd)[k],bulge=(z if bulge is None else bulge)[k]))
def cat(L):
    o=0;Vv=[];Tt=[];Mm=[]
    for v,t,m in L:Vv.append(v);Tt.append(t+o);Mm.append(m);o+=len(v)
    return np.concatenate(Vv),np.concatenate(Tt),np.concatenate(Mm)
SIMP={'cft':3600,'exts':5200,'digs':3000,'fpls':1400,'skin':13000}
RIGIDCOL={'annular'}
for P in A['parts']:
    id,L=P['id'],P['layer']
    if L=='bone':
        v,t,mi=cat([bm[n] for n in P['mesh']]);w=np.concatenate([np.eye(len(BN))[[BI[B[n]]]*len(bm[n][0])] for n in P['mesh']])
        n=normals(v,t);car=np.zeros(len(v));q=np.unique(t[mi==1]);car[q]=1;car=smooth(car[:,None],v,t,1)[:,0];put(id,L,v,t,w,bulge=car,n=n)
    elif L=='muscle':
        ms=[]
        for n in P['mesh']:
            v,t,mi=weld(V[n]['v'],V[n]['t'],V[n]['mi'])
            if n.startswith('set of palmar'):
                v,t,mi=loop(v,t,mi) if len(t)<1200 else (v,t,mi)
            elif len(t)<1500: v,t,mi=loop(v,t,mi)
            v,t,mi=clip(v,t,mi);v,t,mi=fine(v,t,mi,.55);ms.append((n,v,t,mi))
        parts={0:[],1:[]}
        for n,v,t,mi in ms:
            nn=normals(v,t);capv=np.unique(t[mi==9]);base=re.sub(r'\.r$','',n);org=[V[k]['v'] for k in V if re.fullmatch(re.escape(base)+r'\.o\d*r',k)]
            if org: q=np.concatenate(org);q=q[q[:,1]>CUT-.3]
            seeds=np.where(cKDTree(v[capv]).query(v)[0]<2e-3)[0] if len(capv) else (np.where(cKDTree(q).query(v)[0]<.25)[0] if org and len(q) else np.array([],int))
            if not len(seeds): seeds=np.argsort(v[:,1])[:max(5,len(v)//40)]
            bd=np.isin(mi,(0,9));tv=np.unique(t[~bd]);g,fd=fibres(v,t[mi!=9] if (mi==9).any() else t,seeds) if True else 0
            fd[capv]=0;bl=np.zeros(len(v));bv=np.unique(t[bd]);far=cKDTree(v[tv]).query(v)[0] if len(tv) else np.full(len(v),2.);bl[bv]=sm(far[bv]/1.6)*(1 if len(capv)==0 else sm((v[bv,1]-CUT)/2.));w=smooth(chain(v),v,t,2)
            for q,k in((0,bd),(1,~bd)):
                if k.any(): parts[q].append((v,t[k],nn,w,g,fd,bl))
        for q,S in parts.items():
            if not S: continue
            o=0;T=[];
            for s in S:T.append(s[1]+o);o+=len(s[0])
            v,nn,w,g,fd,bl=[np.concatenate([s[i] for s in S]) for i in(0,2,3,4,5,6)];put(id if q==0 else id+'-t','muscle' if q==0 else 'tendon',v,np.concatenate(T),w,g,fd,bl if q==0 else None,n=nn)
        for n in P['mesh']:
            base=re.sub(r'(\.r)$','',n)
            for k in V:
                m=re.fullmatch(re.escape(base)+r'\.([oe])\d*r',k)
                if m and V[k]['raw'] and V[k]['raw'][0][:,1].mean()>CUT+.3: spots.append((id,m[1],k))
    elif L in('ligament','band'):
        G=[];Ws=[]
        for n in P['mesh']:
            if n=='@annular': v,t,w=pulleys();G.append((v,t,np.zeros(len(t),int)));Ws.append(w);continue
            if n[0]=='@': v,t=built(n)
            elif n=='Scapholunate interosseous ligament.r': v,t=link('scaphoid','lunate')
            elif n=='Lunotriquetral interosseous ligament.r': v,t=link('lunate','triquetrum')
            elif V[n]['raw'] is None: v,t,_=weld(V[n]['v'],V[n]['t'],V[n]['mi'])
            else:
                v=V[n]['raw'][0];t=tri(V[n]['raw'][1]);v,t,_=weld(v,t,np.zeros(len(t),int));deep='nteross' in n or n.startswith('Articular disc') or n.startswith('Deep trans')
                if n.startswith('Interosseous membrane'): v,t,_=clip(V[n]['v'],V[n]['t'],V[n]['mi'],False);v,t,_=simp(v,t,np.zeros(len(t),int),1600)
                else: h=.16 if 'etinac' in n else .13 if 'disc' in n else .05 if 'Superficial' in n else .095;v,t=drape(v,t,h/2+.015,push=not deep and 'etinac' not in n);v,t=thick(v,t,h)
            if 'att' in P: w=smooth(attach(v,P['att']),v,t,2) if len(P['att'])>1 else attach(v,P['att'])
            elif P['joint']=='rigid': w=rigid(v,t,[b for b in BN if b[0] in 'ft'])
            else: w=chain(v,.05)
            if id=='piso': w=attach(v,P['att'],.05)
            G.append((v,t,np.zeros(len(t),int)));Ws.append(w)
        v,t,_=cat(G);w=np.concatenate(Ws);c=v.mean(0);u=v-c;fd=np.zeros_like(v);lab=trimesh.graph.connected_component_labels(np.concatenate([t[:,[0,1]],t[:,[1,2]]]),node_count=len(v))
        for l in np.unique(lab): k=lab==l;q=v[k]-v[k].mean(0);a_=np.linalg.svd(q,full_matrices=False)[2][0];fd[k]=a_
        put(id,L,v,t,w,(v*fd).sum(1)+20,fd)
    else:
        if L=='skin': v,t,mi=weld(V['bp skin']['v'],V['bp skin']['t'],V['bp skin']['mi']);v,t,mi=clip(v,t,mi,False)
        else: v,t,mi=cat([weld(V[n]['v'],V[n]['t'],V[n]['mi']) for n in P['mesh']])
        v,t,mi=clip(v,t,mi);v,t,mi=simp(v,t,mi,SIMP.get(id,4000));v,t,mi=fine(v,t,mi,1.0 if L=='skin' else .6);put(id,L,v,t,smooth(chain(v,.3 if L=='skin' else .18),v,t,6 if L=='skin' else 2))
for id,k,n in spots:
    v=V[n]['raw'][0];t=tri(V[n]['raw'][1]);v,t,_=weld(v,t,np.zeros(len(t),int));v,t=drape(v,t,.018,it=1);put(f'{id}:{k}','spot',v,t,rigid(v,t))
# ---------- ambient occlusion (what touches light when that layer is on show)
from trimesh.ray.ray_pyembree import RayMeshIntersector as RI
def scene(ls):
    q=[(o['v'],o['t'],o['t'][:,0]) for o in out if o['layer'] in ls];v,t,_=cat(q);return RI(trimesh.Trimesh(v,t,process=False))
OC={'bone':('bone',),'ligament':('bone','ligament'),'tendon':('bone','tendon'),'muscle':('bone','tendon','muscle'),'band':('bone','band'),'sleeve':('bone','sleeve'),'skin':('skin',),'spot':('bone',)};RS={}
rng=np.random.default_rng(3);NR=40;u1=(np.arange(NR)+.5)/NR;ph=np.arange(NR)*2.399963;H=np.c_[np.sqrt(u1)*np.cos(ph),np.sqrt(u1)*np.sin(ph),np.sqrt(1-u1)]
for o in out:
    L=OC[o['layer']];r=RS.get(L) or RS.setdefault(L,scene(L));n=o['n'];a_=nz(np.cross(n,np.where(np.abs(n[:,:1])>.8,[[0,1.,0]],[[1.,0,0]])));b_=np.cross(n,a_);dirs=(a_[:,None]*H[None,:,:1]+b_[:,None]*H[None,:,1:2]+n[:,None]*H[None,:,2:]).reshape(-1,3);org=np.repeat(o['v']+n*.02,NR,0)
    loc,ir,_=r.intersects_location(org,dirs,multiple_hits=False);h=np.zeros(len(org));h[ir]=np.clip(1-np.linalg.norm(loc-org[ir],axis=1)/2.2,0,1)**.5;o['ao']=smooth(1-h.reshape(-1,NR).mean(1)[:,None],o['v'],o['t'],1)[:,0]
# ---------- write
buf=bytearray();idx=[];S=1000.
def add(a):
    while len(buf)%4: buf.append(0)
    p_=len(buf);buf.extend(a.tobytes());return p_
for o in out:
    v=o['v'];N=len(v);assert N<65536,o['id'];top=np.argsort(-o['w'],1)[:,:4];ww=np.take_along_axis(o['w'],top,1);ww/=ww.sum(1,keepdims=True);q=np.floor(ww*255+.5).astype(int);q[:,0]+=255-q.sum(1)
    assert np.isfinite(v).all() and np.isfinite(o['n']).all(),o['id']
    pos=np.c_[np.round(v*S),np.clip(np.round(o['g']*S),0,32767)].astype(np.int16);nr=np.c_[np.round(o['n']*127),np.round(np.clip(o['ao'],0,1)*127)].astype(np.int8);fb=np.c_[np.round(o['fd']*127),np.round(np.clip(o['bulge'],0,1)*127)].astype(np.int8)
    idx.append(dict(id=o['id'],layer=o['layer'],n=N,t=len(o['t']),pos=add(pos),nrm=add(nr),fib=add(fb),si=add(top.astype(np.uint8)),sw=add(q.astype(np.uint8)),ix=add(o['t'].astype(np.uint16)),c=np.round(v.mean(0),2).tolist(),lo=np.round(v.min(0),2).tolist(),hi=np.round(v.max(0),2).tolist()))
json.dump(base64.b64encode(buf).decode(),open(f'{W}/model-data.json','w'));js=lambda x:np.round(x,4).tolist() if isinstance(x,np.ndarray) else round(float(x),2)
rig['joints']={k:{a:js(b) for a,b in j.items()} for k,j in rig['joints'].items()};rig['restWrist']=round(float(ax_deg),1)
json.dump(dict(scale=1/S,rig=rig,meshes=idx,bytes=len(buf)),open(f'{W}/model.json','w'),separators=(',',':'))
tot=lambda L:(sum(i['n'] for i in idx if i['layer']==L),sum(i['t'] for i in idx if i['layer']==L))
print({L:tot(L) for L in OC},'verts',sum(i['n'] for i in idx),'tris',sum(i['t'] for i in idx),'MB',round(len(buf)/1e6,2))
