"""Work out joint angles for the hand poses so thumb and fingers really meet. Adds rig.poses to model.json.
usage: 4_poses.py WEB_DIR
Finger totals follow published ranges (knuckle ~90, middle joint ~100, end joint ~80); thumb angles are solved so the pads touch."""
import base64,json,sys,numpy as np
from scipy.optimize import minimize
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation as Ro
W=sys.argv[1];M=json.load(open(f'{W}/model.json'));b=base64.b64decode(json.load(open(f'{W}/model-data.json')));rig=M['rig'];J=rig['joints'];BN=rig['bones'];P={}
for m in M['meshes']:
    if m['layer']!='bone':continue
    v=np.frombuffer(b,np.int16,m['n']*4,m['pos']).reshape(-1,4)[:,:3]*M['scale'];s=np.frombuffer(b,np.uint8,m['n']*4,m['si']).reshape(-1,4)[:,0]
    for i in np.unique(s):P.setdefault(BN[i],[]).append(v[s==i])
P={k:np.concatenate(v) for k,v in P.items()};PA={'t1':'mc1','t3':'t1','f41':'mc4','f51':'mc5',**{f'f{f}{k}':f'f{f}{k-1}' for f in(2,3,4,5) for k in(2,3)}}
def T(j,a):
    q=J[j];R=Ro.from_rotvec(np.radians(a[0])*np.array(q['a']))*Ro.from_rotvec(np.radians(a[1])*np.array(q['b']))*Ro.from_rotvec(np.radians(a[2])*np.array(q['u']));c=np.array(q['c']);A=np.eye(4);A[:3,:3]=R.as_matrix();A[:3,3]=c-A[:3,:3]@c;return A
def world(F,j):
    A=T(j,F.get(j,[0,0,0]))
    while j in PA:j=PA[j];A=T(j,F.get(j,[0,0,0]))@A
    return A
ap=lambda A,v:v@A[:3,:3].T+A[:3,3]
def pad(j):
    """palm-side pad centre of a fingertip bone and the direction it faces"""
    q=J[j];u=np.array(q['u']);f=np.cross(np.array(q['a']),u);v=P[j];s=v@u;tip=v[s>s.min()+.72*np.ptp(s)];return tip.mean(0)+f*.35,f
def bend(tot):
    F={}
    for f in(2,3,4,5):
        for k in(1,2,3):F[f'f{f}{k}']=[tot[k-1]-J[f'f{f}{k}']['rest'],0,0]
    return F
rot=lambda A,v:A[:3,:3]@v
fist=bend((84,98,66));fist['mc4']=[4,0,0];fist['mc5']=[9,0,0]
for f,s in((2,-3),(4,3),(5,6)):fist[f'f{f}1'][1]=s
pt,ft=pad('t3')
def clash(F,ts=('mc1','t1','t3'),others=(),gap=1.0):
    C=0
    for o in others:
        k=cKDTree(ap(world(F,o),P[o]))
        for t in ts:
            d=k.query(ap(world(F,t),P[t][::6]))[0].min();C+=max(0,gap-d)**2
    return C
def solve(base,x0,lim,cost):
    best=None
    for s in range(3):
        r=minimize(lambda x:cost(x)+50*sum(max(0,l-v)**2+max(0,v-h)**2 for v,(l,h) in zip(x,lim))/100,np.array(x0)*(1+.3*s*(-1)**s),method='Nelder-Mead',options=dict(maxiter=500,xatol=.2,fatol=1e-3))
        if best is None or r.fun<best.fun:best=r
    return best
# thumb laid across the pointer and middle finger's middle bones
mid=(ap(world(fist,'f22'),P['f22']).mean(0)+ap(world(fist,'f32'),P['f32']).mean(0))/2;back=-rot(world(fist,'f22'),np.cross(J['f22']['a'],J['f22']['u']))
def TF(F,x):G=dict(F);G['mc1']=[x[0],x[1],x[2]];G['t1']=[x[3],0,0];G['t3']=[x[4],0,0];return G
def cf(x):
    F=TF(fist,x);A=world(F,'t3');return ((ap(A,pt)-(mid+back*.75))**2).sum()+.8*(1+rot(A,ft)@back)+4*clash(F,('t1','t3'),('f22','f32','f21'),.95)+2e-4*(np.array(x)**2).sum()*.3
r=solve(fist,[20,-10,20,25,25],[(-25,45),(-40,40),(-15,45),(-5,55),(-10,70)],cf);fist=TF(fist,r.x);print('fist thumb',r.x.round(),round(r.fun,2))
# thumb pad to little-finger pad
p5,f5=pad('f53')
def PF(x):
    F=TF({},x);F['mc4']=[6,0,0];F['mc5']=[15,0,0];F['f51']=[x[5],x[7],0];F['f52']=[x[6],0,0];F['f53']=[x[6]*.6,0,0]
    for f,k in((4,.55),(3,.3),(2,.18)):F[f'f{f}1']=[x[5]*k,0,0];F[f'f{f}2']=[x[6]*k,0,0];F[f'f{f}3']=[x[6]*k*.6,0,0]
    return F
def cp(x):
    F=PF(x);A=world(F,'t3');B=world(F,'f53');return 2*((ap(A,pt)-ap(B,p5))**2).sum()+.9*(1+rot(A,ft)@rot(B,f5))+3*clash(F,('t1','t3'),('f22','f32','f42'),.9)+6e-5*(np.array(x)**2).sum()
r=solve({},[20,-20,30,20,20,45,40,5],[(-25,50),(-50,40),(-20,55),(-5,50),(-5,60),(0,80),(0,85),(-5,18)],cp);pinch=PF(r.x);A=world(pinch,'t3');B=world(pinch,'f53');print('opposition',r.x.round(),'pad gap cm',round(np.linalg.norm(ap(A,pt)-ap(B,p5)),2))
straight=bend((0,2,2));spread={k:list(v) for k,v in straight.items()}
for f,s in((2,17),(3,1),(4,-13),(5,-24)):spread[f'f{f}1'][1]=s
u=np.array(J['mc1']['u']);best=max((( (T('mc1',[a,c,0])[:3,:3]@u)@np.array([.85,-.2,.45]),a,c) for a in range(-30,31,3) for c in range(-30,31,3) if a*a+c*c<=26**2));spread['mc1']=[best[1],best[2],0];spread['t3']=[-8,0,0];print('thumb out',best)
curl=bend((62,82,48));curl['mc1']=[v*.4 for v in fist['mc1']];curl['t3']=[20,0,0]
hold=bend((48,50,28));hold['mc1']=[v*.6 for v in pinch['mc1']];hold['t1']=[10,0,0];hold['t3']=[15,0,0]
rig['poses']={k:{j:[round(float(x),1) for x in a] for j,a in p.items()} for k,p in dict(fist=fist,pinch=pinch,straight=straight,spread=spread,curl=curl,hold=hold).items()}
json.dump(M,open(f'{W}/model.json','w'),separators=(',',':'))
