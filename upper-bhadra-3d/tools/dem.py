import math, os, sys, io, urllib.request, numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
D=os.path.dirname(os.path.abspath(__file__))+'/dem'
def tx(lon,z): return (lon+180)/360*2**z
def ty(lat,z):
    r=math.radians(lat); return (1-math.log(math.tan(r)+1/math.cos(r))/math.pi)/2*2**z
def tile(z,x,y):
    f=f'{D}/{z}_{x}_{y}.png'
    if not os.path.exists(f):
        u=f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png'
        for i in range(4):
            try:
                open(f,'wb').write(urllib.request.urlopen(u,timeout=30).read()); break
            except Exception as e: print('retry',u,e)
    a=np.asarray(Image.open(f).convert('RGB')).astype(np.float64)
    return a[...,0]*256+a[...,1]+a[...,2]/256-32768
def grid(lat0,lat1,lon0,lon1,z,W,H):
    x0,x1=int(tx(lon0,z)),int(tx(lon1,z)); y0,y1=int(ty(lat1,z)),int(ty(lat0,z))
    jobs=[(z,x,y) for y in range(y0,y1+1) for x in range(x0,x1+1)]
    with ThreadPoolExecutor(8) as ex: ts=list(ex.map(lambda j: tile(*j),jobs))
    M=np.zeros(((y1-y0+1)*256,(x1-x0+1)*256))
    for (zz,x,y),t in zip(jobs,ts): M[(y-y0)*256:(y-y0+1)*256,(x-x0)*256:(x-x0+1)*256]=t
    lats=np.linspace(lat1,lat0,H); lons=np.linspace(lon0,lon1,W)
    py=np.array([(ty(l,z)-y0)*256 for l in lats]); px=(np.array([tx(l,z) for l in lons])-x0)*256
    # bilinear
    PX,PY=np.meshgrid(px,py); i0=np.clip(np.floor(PY).astype(int),0,M.shape[0]-2); j0=np.clip(np.floor(PX).astype(int),0,M.shape[1]-2)
    fy=PY-i0; fx=PX-j0
    G=M[i0,j0]*(1-fx)*(1-fy)+M[i0,j0+1]*fx*(1-fy)+M[i0+1,j0]*(1-fx)*fy+M[i0+1,j0+1]*fx*fy
    return G, M, (x0,y0)
if __name__=='__main__':
    pass
