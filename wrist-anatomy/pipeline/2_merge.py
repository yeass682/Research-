"""Line BodyParts3D up with Z-Anatomy (similarity fit on ten hand bones) and bring over the
three pieces the atlas lacks or misplaces: carpal tunnel roof, palmar interossei, skin.
usage: 2_merge.py DATA_DIR   (expects z.pkl, isa_element_parts.txt, isa_BP3D_4.0_obj_99.zip)"""
import pickle,numpy as np,sys,zipfile,trimesh
from scipy.spatial import cKDTree
D=sys.argv[1];R=pickle.load(open(f'{D}/z.pkl','rb'));el={}
for l in open(f'{D}/isa_element_parts.txt').read().splitlines()[1:]:
    a,n,e=l.split('\t');el.setdefault(n,set()).add(e)
Zp=zipfile.ZipFile(f'{D}/isa_BP3D_4.0_obj_99.zip');files={n.split('/')[-1][:-4]:n for n in Zp.namelist()}
def load(e):
    v=[];f=[]
    for l in Zp.read(files[e]).decode().splitlines():
        if l.startswith('v '):v.append([float(x) for x in l.split()[1:4]])
        elif l.startswith('f '):f.append([int(x.split('/')[0])-1 for x in l.split()[1:4]])
    return np.array(v),np.array(f)
def bp(n):
    V=[];F=[];o=0
    for e in sorted(el[n]): v,f=load(e);V.append(v);F.append(f+o);o+=len(v)
    return np.concatenate(V),np.concatenate(F)
N={'right capitate':'Capitate','right scaphoid':'Scaphoid','right trapezium':'Trapezium','right hamate':'Hamate','right pisiform':'Pisiform',**{f'right {k.lower()} metacarpal bone':f'{k} metacarpal' for k in('First','Second','Third','Fourth','Fifth')}}
surf=lambda v,f,k:trimesh.sample.sample_surface(trimesh.Trimesh(v,f,process=False),k,seed=1)[0]
def fit(A,B):
    a,b=A.mean(0),B.mean(0);U,S,Vt=np.linalg.svd((B-b).T@(A-a));d=np.array([1,1,np.sign(np.linalg.det(U@Vt))]);r=U@np.diag(d)@Vt
    s=(S*d).sum()/((A-a)**2).sum();return s,r,b-s*r@a
P={n:(surf(*bp(n),1500),surf(R[z+' bone.r']['v'],R[z+' bone.r']['t'],6000)) for n,z in N.items()}
s,r,t=fit(np.array([a.mean(0) for a,b in P.values()]),np.array([b.mean(0) for a,b in P.values()]))
for i in range(60):
    X=[];Y=[]
    for a,b in P.values(): q=s*a@r.T+t;d,j=cKDTree(b).query(q);X.append(a);Y.append(b[j])
    s,r,t=fit(np.concatenate(X),np.concatenate(Y))
for n,(a,b) in P.items(): d,_=cKDTree(b).query(s*a@r.T+t);print(f'{n}: rms {1000*np.sqrt((d**2).mean()):.2f} mm')
for n in ('flexor retinaculum of right wrist','set of palmar interossei of right hand','skin'):
    v,f=bp(n);v=s*v@r.T+t
    if n=='skin':
        k=(v[:,0]<-.17)&(v[:,2]>.66)&(v[:,2]<1.12);f=f[k[f].all(1)];u,i=np.unique(f,return_inverse=True);v=v[u];f=i.reshape(-1,3)
        m=trimesh.Trimesh(v,f);m=max(m.split(only_watertight=False,repair=False),key=lambda c:len(c.faces));v,f=np.array(m.vertices),np.array(m.faces);n='bp skin'
    R[n]=dict(v=v,t=f,mi=np.zeros(len(f),int),mats=['x'],raw=None);print(n,len(v),len(f),v.min(0).round(3),v.max(0).round(3))
pickle.dump(R,open(f'{D}/zb.pkl','wb'))
