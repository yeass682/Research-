import json, numpy as np
from matplotlib.path import Path
def rings_from_relation(rel):
    segs=[[(p['lon'],p['lat']) for p in m['geometry']] for m in rel['members'] if m.get('geometry') and m['type']=='way']
    rings=[]
    while segs:
        r=segs.pop(0)
        changed=True
        while changed and r[0]!=r[-1]:
            changed=False
            for i,s in enumerate(segs):
                if s[0]==r[-1]: r+=s[1:]
                elif s[-1]==r[-1]: r+=s[::-1][1:]
                elif s[-1]==r[0]: r=s[:-1]+r
                elif s[0]==r[0]: r=s[::-1][:-1]+r
                else: continue
                segs.pop(i); changed=True; break
        rings.append(r)
    return rings
def raster(rings, lat0,lat1,lon0,lon1,W,H):
    lons=np.linspace(lon0,lon1,W); lats=np.linspace(lat1,lat0,H)
    X,Y=np.meshgrid(lons,lats); P=np.c_[X.ravel(),Y.ravel()]
    m=np.zeros(W*H,bool)
    for r in rings:
        a=np.array(r)
        if len(a)<3: continue
        bx=(P[:,0]>=a[:,0].min())&(P[:,0]<=a[:,0].max())&(P[:,1]>=a[:,1].min())&(P[:,1]<=a[:,1].max())
        if not bx.any(): continue
        idx=np.where(bx)[0]
        m[idx]^=Path(a).contains_points(P[idx])
    return m.reshape(H,W)
