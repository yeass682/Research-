import dem, numpy as np, functools
@functools.lru_cache(None)
def T(z,x,y): return dem.tile(z,x,y)
def elev(lat,lon,z=12):
    fx=dem.tx(lon,z); fy=dem.ty(lat,z); x=int(fx); y=int(fy)
    t=T(z,x,y); return t[min(255,int((fy-y)*256)),min(255,int((fx-x)*256))]
