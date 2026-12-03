import json, math, sys, base64, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geo import rings_from_relation, raster
from samp import elev
from scipy.ndimage import gaussian_filter, distance_transform_edt
from scipy.sparse.csgraph import minimum_spanning_tree
from skimage.graph import MCP_Geometric

OUT = sys.argv[1]
canals = json.load(open('osm/canals.json'))
water = json.load(open('osm/water.json'))
rels = {e['id']: e for e in json.load(open('osm/rels.json'))['elements']}
W = {e['id']: e for e in canals['elements']}

def km(a, b):
    return math.hypot((b[1]-a[1])*107.9, (b[0]-a[0])*110.6)

def b64(arr):
    return base64.b64encode(arr.tobytes()).decode()

# ---------------------------------------------------------------- scenes
def crop(G, bb, lat0, lat1, lon0, lon1):
    H, Wd = G.shape
    r0 = int(round((bb[1]-lat1)/(bb[1]-bb[0])*(H-1))); r1 = int(round((bb[1]-lat0)/(bb[1]-bb[0])*(H-1)))
    c0 = int(round((lon0-bb[2])/(bb[3]-bb[2])*(Wd-1))); c1 = int(round((lon1-bb[2])/(bb[3]-bb[2])*(Wd-1)))
    g = G[r0:r1+1, c0:c1+1]
    # exact bbox of the cropped grid
    la1 = bb[1]-r0/(H-1)*(bb[1]-bb[0]); la0 = bb[1]-r1/(H-1)*(bb[1]-bb[0])
    lo0 = bb[2]+c0/(Wd-1)*(bb[3]-bb[2]); lo1 = bb[2]+c1/(Wd-1)*(bb[3]-bb[2])
    return g, (la0, la1, lo0, lo1)

Ghead, bbh = crop(np.load('dem/head.npy'), (13.45, 14.02, 75.20, 76.15), 13.53, 13.90, 75.36, 76.06)
Gf, bbf = crop(np.load('dem/full.npy'), (13.05, 14.65, 75.20, 77.45), 13.22, 14.60, 75.34, 77.34)
Gf = gaussian_filter(Gf, 0.8)[::2, ::2]
Ghead = np.maximum(Ghead, 450); Gf = np.maximum(Gf, 450)
print('head', Ghead.shape, 'full', Gf.shape)

# water polygons
polys = []
for rid in (371833, 371829, 1596938, 19394476):
    polys.append((rels[rid]['tags'].get('name'), rings_from_relation(rels[rid]), 1))
for e in water['elements']:
    t = e['tags']
    if e['type'] != 'way' or t.get('natural') != 'water':
        continue
    g = e['geometry']
    if len(g) < 4 or (g[0]['lat'], g[0]['lon']) != (g[-1]['lat'], g[-1]['lon']):
        continue
    ring = [(p['lon'], p['lat']) for p in g]
    a = np.array(ring)
    area = 0.5*abs(np.dot(a[:-1, 0], a[1:, 1])-np.dot(a[1:, 0], a[:-1, 1]))*107.9*110.6
    big = t.get('name') in ('Gajanuru Lake',) or area > 12
    polys.append((t.get('name'), [ring], 1 if big else 2))

tank_pts = []  # (lat, lon, area_km2, name)
for e in water['elements']:
    t = e['tags']
    if e['type'] != 'way' or t.get('natural') != 'water' or t.get('water') not in ('lake', 'pond', 'reservoir', None):
        continue
    g = e['geometry']
    if len(g) < 4: continue
    a = np.array([(p['lon'], p['lat']) for p in g])
    area = 0.5*abs(np.dot(a[:-1, 0], a[1:, 1])-np.dot(a[1:, 0], a[:-1, 1]))*107.9*110.6
    if 0.04 < area < 8:
        tank_pts.append((a[:, 1].mean(), a[:, 0].mean(), area, t.get('name')))
tank_pts = np.array([(a, b, c) for a, b, c, _ in tank_pts])
print('tanks', len(tank_pts))

def scene(G, bb, name):
    la0, la1, lo0, lo1 = bb
    H, Wd = G.shape
    cls = np.zeros((H, Wd), np.uint8)
    G = G.copy()
    for nm, rings, c in polys:
        m = raster(rings, la0, la1, lo0, lo1, Wd, H)
        if m.sum() == 0: continue
        lvl = np.median(G[m])
        G[m] = lvl
        cls[m] = np.where(cls[m] == 1, 1, c)
    q = np.round(G*4).astype('<u2')
    return dict(name=name, lat0=la0, lat1=la1, lon0=lo0, lon1=lo1, w=Wd, h=H,
                elev=b64(q), water=b64(cls), zmin=float(G.min()), zmax=float(G.max())), G

S_head, Gh2 = scene(Ghead, bbh, 'head')
S_full, Gf2 = scene(Gf, bbf, 'full')

def grid_sampler(G, bb):
    la0, la1, lo0, lo1 = bb; H, Wd = G.shape
    def f(lat, lon):
        y = (la1-lat)/(la1-la0)*(H-1); x = (lon-lo0)/(lo1-lo0)*(Wd-1)
        i = min(max(int(y), 0), H-2); j = min(max(int(x), 0), Wd-2); fy = y-i; fx = x-j
        return float(G[i, j]*(1-fx)*(1-fy)+G[i, j+1]*fx*(1-fy)+G[i+1, j]*(1-fx)*fy+G[i+1, j+1]*fx*fy)
    return f

# ---------------------------------------------------------------- main mapped canal
def way_pts(wid):
    return [(p['lat'], p['lon']) for p in W[wid]['geometry']]

def chain(ids):
    pts = []
    for i in ids:
        p = way_pts(i)
        pts += p if not pts else p[1:]
    return pts

def densify_levels(pts, z0, z1):
    d = [0]
    for a, b in zip(pts, pts[1:]): d.append(d[-1]+km(a, b))
    L = d[-1] or 1
    return [[a[0], a[1], z0+(z1-z0)*di/L] for a, di in zip(pts, d)], L

def simplify(pts, step=0.12):
    out = [pts[0]]; acc = 0
    for a, b in zip(pts, pts[1:]):
        acc += km(a, b)
        if acc >= step: out.append(b); acc = 0
    if out[-1] is not pts[-1]: out.append(pts[-1])
    return out

def ground_profile(pts):
    return [min(elev(la+dy, lo+dx) for dy in (-0.0004, 0, 0.0004) for dx in (-0.0004, 0, 0.0004)) for la, lo in pts]

reachA = way_pts(838452006)                      # Lakkavalli intake -> PH-1 sump
rmain1 = way_pts(838452004)                      # PH-1 rising main
reachB1 = way_pts(838452005)
aqu = way_pts(838452002)
reachB2 = way_pts(838452003)
rmain2 = way_pts(838452000)                      # PH-2 rising main / delivery
reachC = way_pts(838452001)
tun_in, tun_out = reachC[-1], way_pts(1416602204)[0]
cbc_ids = [1416602204, 1416602206, 1416602207, 1416602205, 838675486, 1424612383]
cbc1 = chain(cbc_ids)
cbc_tun = way_pts(1557934718)
cbc2 = chain([1280810929, 1557934717])

lines = []; markers = []; profile = []

def gravity_levels(pts, z0, zend=None, win=1.0):
    """monotone non-increasing water level under a robust ground envelope"""
    s = simplify(pts, 0.1)
    gr = ground_profile(s)
    d = [0]
    for a, b in zip(s, s[1:]): d.append(d[-1]+km(a, b))
    d = np.array(d); gr = np.array(gr)
    lv = []; cur = z0
    for i in range(len(s)):
        m = np.abs(d-d[i]) <= win
        env = np.percentile(gr[m], 30)-2
        cur = min(cur-0.0003*(d[i]-(d[i-1] if i else 0))*0, cur, max(env, cur-0.5)) if i else z0
        lv.append(cur)
    if zend is not None:
        lv = list(np.linspace(z0, zend, len(s)))
    return [[a[0], a[1], z] for a, z in zip(s, lv)], d, gr

def add_line(id, name, kind, conf, pts, info=None, group='main'):
    lines.append(dict(id=id, name=name, kind=kind, conf=conf, group=group,
                      pts=[[round(p[0], 5), round(p[1], 5), round(p[2], 1) if len(p) > 2 and p[2] is not None else None] for p in pts],
                      info=info or ''))

def add_marker(**k):
    k['lat'] = round(k['lat'], 5); k['lon'] = round(k['lon'], 5)
    if k.get('z') is not None: k['z'] = round(k['z'], 1)
    markers.append(k)

# --- Stage 2 hydraulic levels (sump/delivery levels estimated from terrain; PH-2 head from reported 44 m)
LA = (650.0, 649.0)
PH1 = (649.0, 700.0)
LB = (700.0, 696.0)
PH2 = (696.0, 740.0)
LC = (740.0, 739.0)
TU = (739.0, 737.0)

pA, _ = densify_levels(simplify(reachA), *LA)
add_line('s2-approach', 'Approach canal: Lakkavalli intake to Pump House-1', 'canal', 'mapped', pA,
         'Gravity channel drawing from the Bhadra reservoir at the Lakkavalli intake, just below the dam, to the sump of the first Stage-2 pump house. Water here sits at about reservoir level.')
pR1, _ = densify_levels(rmain1, *PH1)
add_line('s2-rm1', 'Pump House-1 rising main', 'rising', 'mapped', pR1,
         'Pressurised delivery main from Pump House-1 up to its delivery chamber. Lift here is about 50 m, estimated from the terrain on either side.')
reachB = reachB1+aqu[1:]+reachB2[1:]
pB, LBkm = densify_levels(simplify(reachB1), LB[0], LB[0]-(LB[0]-LB[1])*0.27)
pAq, _ = densify_levels(aqu, pB[-1][2], pB[-1][2]-0.05)
pB2, _ = densify_levels(simplify(reachB2), pAq[-1][2], LB[1])
add_line('s2-reachB', 'Lift canal: Pump House-1 to Pump House-2', 'canal', 'mapped', pB+pAq[1:]+pB2[1:],
         'About 24 km of gravity canal past Tarikere, carrying lifted water east to the second pump house. It crosses the Jambadahalla valley on an aqueduct.')
add_line('s2-aqueduct', 'Jambadahalla aqueduct', 'aqueduct', 'mapped', pAq, 'Aqueduct carrying the canal over the Jambadahalla stream valley near Siddarahalli.')
pR2, _ = densify_levels(rmain2, *PH2)
add_line('s2-rm2', 'Pump House-2 rising main (Bettatavarekere)', 'rising', 'reported', pR2,
         'Second-stage delivery from the Bettatavarekere pump house. Reported lift: 44 m.')
pC, _ = densify_levels(simplify(reachC), *LC)
add_line('s2-reachC', 'Canal: Pump House-2 to Ajjampura tunnel', 'canal', 'mapped', pC,
         'Final stretch of the 40.3 km lift canal, running at about 740 m to the tunnel inlet near Hunasaghatta.')
pT, _ = densify_levels([tun_in, tun_out], *TU)
pT = [pT[0]] + [[tun_in[0]+(tun_out[0]-tun_in[0])*t, tun_in[1]+(tun_out[1]-tun_in[1])*t, TU[0]+(TU[1]-TU[0])*t] for t in np.linspace(0.05, 0.95, 12)] + [pT[-1]]
add_line('ajjampura-tunnel', 'Ajjampura tunnel', 'tunnel', 'reported', pT,
         'Gravity tunnel about 6.9 to 7.0 km long under the ridge between the Bhadra and Vedavathi basins, from Hunasaghatta (Tarikere taluk) to Attimogge near Ajjampura. Its alignment is not in open data; it is drawn here as a straight line between the mapped canal ends.')

# CBC with levels
cbc_full_pts = simplify(cbc1, 0.1)
pc1, d1, g1 = gravity_levels(cbc1, 737.0)
zt0 = pc1[-1][2]
pct, _ = densify_levels(cbc_tun, zt0, zt0-0.6)
pc2, d2, g2 = gravity_levels(cbc2, zt0-0.6)
add_line('cbc-1', 'Chitradurga Branch Canal: Ajjampura to Janakallu', 'canal', 'mapped', pc1,
         'Upper reach of the Chitradurga Branch Canal, winding north-east across the Hosadurga plateau at about 735 m.')
add_line('cbc-tunnel', 'Chitradurga Branch tunnel (Janakallu to Dodda Kittadahalli)', 'tunnel', 'mapped', pct,
         'About 2.6 km tunnel mapped in OpenStreetMap, taking the branch canal through a ridge in Hosadurga taluk.')
add_line('cbc-2', 'Chitradurga Branch Canal: Dodda Kittadahalli to Chitradurga', 'canal', 'mapped', pc2,
         'Lower reach running north past Chitradurga towards Kelagote. The canal is about 135 to 140 km long in total.')

# ---------------------------------------------------------------- Stage 1 (terrain-derived schematic)
s1 = np.load('s1path_15.npy')
s1g = grid_sampler(np.load('dem/s1.npy'), (13.58, 13.80, 75.36, 75.62))
S1_INT = (13.7229, 75.4536); S1_DC = (13.7179, 75.4535)
mid = (S1_INT[0]*0.5+S1_DC[0]*0.5+0.0004, 75.4530)
add_line('s1-rm1', 'Stage-1 rising main, first lift (approx.)', 'rising', 'approx',
         [[S1_INT[0], S1_INT[1], 589.0], [mid[0], mid[1], 633.0]],
         'First of two lifts from the Tunga foreshore. Location estimated from terrain.')
add_line('s1-rm2', 'Stage-1 rising main, second lift (approx.)', 'rising', 'approx',
         [[mid[0], mid[1], 633.0], [S1_DC[0], S1_DC[1], 678.0]],
         'Second lift to the delivery chamber on the divide. The two lifts total the reported 89 m static head.')
s1pts = simplify([tuple(p) for p in s1], 0.12)
s1lv, L1 = densify_levels(s1pts, 677.0, 659.0)
add_line('s1-canal', 'Tunga to Bhadra gravity canal (approx.)', 'canal-approx', 'approx', s1lv,
         'Reported as an 11.26 km gravity canal dropping into the Bhadra reservoir. It is drawn along the terrain from the delivery chamber to the reservoir\'s south-west arm near N.R. Pura; the exact alignment is not in open data.')
print('stage1 canal km', round(L1, 2))

# ---------------------------------------------------------------- approximate branch routes on full grid
la0, la1, lo0, lo1 = bbf; Hf, Wf = Gf2.shape
def ijf(lat, lon): return int(round((la1-lat)/(la1-la0)*(Hf-1))), int(round((lon-lo0)/(lo1-lo0)*(Wf-1)))
def llf(i, j): return (la1-i/(Hf-1)*(la1-la0), lo0+j/(Wf-1)*(lo1-lo0))
Gsm = gaussian_filter(Gf2, 1.0)
gf = grid_sampler(Gf2, bbf)

def route(a, b, target, sc=8.0):
    dz = Gsm-target
    cost = 1+np.where(dz > 0, np.clip(dz/sc, 0, 6)**2, np.clip(-dz/(3*sc), 0, 6)**2)
    cost[dz > 25] += 40  # avoid deep cuts through hills
    m = MCP_Geometric(cost); m.find_costs([ijf(*a)], [ijf(*b)])
    return [llf(i, j) for i, j in m.traceback(ijf(*b))]

def smooth(pts, k=3):
    a = np.array(pts); out = a.copy()
    for i in range(len(a)):
        lo_, hi_ = max(0, i-k), min(len(a), i+k+1); out[i] = a[lo_:hi_].mean(0)
    out[0] = a[0]; out[-1] = a[-1]
    return [tuple(p) for p in out]

tbc_way = [tun_out, (13.700, 76.250), (13.640, 76.560), (13.660, 76.880)]
tbc_targets = [738, 722, 702]
TBC_SC = float(os.environ.get("TBC_SC", "2.5"))
tbc = []
for (a, b), t in zip(zip(tbc_way, tbc_way[1:]), tbc_targets):
    seg = route(a, b, t, sc=TBC_SC)
    tbc += seg if not tbc else seg[1:]
tbc = smooth(simplify(tbc, 0.4), 2)
Ltbc = sum(km(a, b) for a, b in zip(tbc, tbc[1:]))
tbl, _ = densify_levels(tbc, 736.5, 690.0)
add_line('tbc', 'Tumkur Branch Canal (approx. route)', 'canal-approx', 'approx', tbl,
         'Takes off at the Ajjampura distribution chamber. Reported length is about 157.5 to 159.7 km, serving 84,900 ha and 131 tanks in Chikkamagaluru, Chitradurga and Tumakuru districts. Its alignment is not in open data, so this route is a terrain-following approximation through the taluks it is reported to serve (Hosadurga, Hiriyur, Chikkanayakanahalli, Sira).')
print('tbc km', round(Ltbc, 1))

# Jagalur branch from CBC near Chitradurga
cbc_arr = np.array([(p[0], p[1]) for p in pc2])
jt = int(np.argmin(np.hypot(cbc_arr[:, 0]-14.5123, cbc_arr[:, 1]-76.348)))
j0 = (pc2[jt][0], pc2[jt][1]); jz = pc2[jt][2]
jbc = route(j0, (14.49, 76.355), jz-12, sc=18.0)
jbc = smooth(simplify(jbc, 0.4), 2)
Ljbc = sum(km(a, b) for a, b in zip(jbc, jbc[1:]))
jbl, _ = densify_levels(jbc, jz-0.3, jz-22)
add_line('jbc', 'Jagalur Branch Canal (approx. route)', 'canal-approx', 'approx', jbl,
         'Sub-branch of the Chitradurga Branch Canal, reported at 26.17 km, carrying water towards Jagalur taluk (Davanagere district). Takeoff point and alignment are approximate.')
print('jbc km', round(Ljbc, 1))

# ---------------------------------------------------------------- release to Vani Vilas Sagar: steepest descent
vv = raster(rings_from_relation(rels[371829]), la0, la1, lo0, lo1, Wf, Hf)
dvv = distance_transform_edt(~vv)
cbc_all = pc1+pc2
best = min(range(len(cbc_all)), key=lambda i: dvv[ijf(cbc_all[i][0], cbc_all[i][1])])
i, j = ijf(cbc_all[best][0], cbc_all[best][1])
path = [(i, j)]
Gd = gaussian_filter(Gf2, 0.6)
for _ in range(400):
    if vv[i, j]: break
    nb = [(i+di, j+dj) for di in (-1, 0, 1) for dj in (-1, 0, 1) if (di or dj)]
    # descend, tie-broken toward reservoir
    i, j = min(nb, key=lambda p: Gd[p]+0.8*dvv[p])
    path.append((i, j))
rel_pts = smooth([llf(*p) for p in path], 2)
add_line('vv-release', 'Release into the Vedavathi valley towards Vani Vilas Sagar', 'release', 'approx',
         [[a, b, None] for a, b in rel_pts],
         'The project supplies about 2 TMC to Vani Vilas Sagar (Marikanive dam, built 1907). Canal water is let into the Vedavathi valley and flows naturally to the reservoir. The drainage path shown is derived from terrain.')
add_marker(id='vv-escape', name='Escape to Vedavathi valley', kind='release', conf='approx', lat=cbc_all[best][0], lon=cbc_all[best][1], z=cbc_all[best][2],
           sub='Chitradurga Branch Canal', facts=['About 2 TMC allocated to Vani Vilas Sagar', 'Released water follows the natural drainage to the reservoir'],
           note='Exact escape structure location not in open data; placed where the canal comes closest to the reservoir catchment.')

# ---------------------------------------------------------------- illustrative pipe networks (MST)
def mst_network(src, tanks, zsrc, gid, label, lift_needed_name):
    P = np.array([src]+[(t[0], t[1]) for t in tanks])
    n = len(P)
    D = np.zeros((n, n))
    for a in range(n):
        for b in range(n):
            D[a, b] = km(P[a], P[b])
    T = minimum_spanning_tree(D).toarray()
    edges = [(a, b) for a in range(n) for b in range(n) if T[a, b] > 0]
    gmax = max(gf(t[0], t[1]) for t in tanks)
    lifted = gmax > zsrc-3
    for k, (a, b) in enumerate(edges):
        pa, pb = P[a], P[b]
        segs = max(2, int(km(pa, pb)/0.4))
        pts = [[pa[0]+(pb[0]-pa[0])*t, pa[1]+(pb[1]-pa[1])*t, None] for t in np.linspace(0, 1, segs+1)]
        add_line(f'{gid}-p{k}', label, 'pipe', 'illustrative', pts, '', group=gid)
    for k, t in enumerate(tanks):
        add_marker(id=f'{gid}-t{k}', name=t[3] or 'Tank (kere)', kind='tank', conf='illustrative', lat=t[0], lon=t[1], z=None,
                   sub=label, facts=[f'Ground about {gf(t[0], t[1]):.0f} m', f'Canal water level at offtake about {zsrc:.0f} m'], note='Representative tank, not a confirmed project tank.')
    return lifted, gmax

named_tanks = []
for e in water['elements']:
    t = e['tags']
    if e['type'] != 'way' or t.get('natural') != 'water': continue
    g = e['geometry']
    if len(g) < 4: continue
    a = np.array([(p['lon'], p['lat']) for p in g])
    area = 0.5*abs(np.dot(a[:-1, 0], a[1:, 1])-np.dot(a[1:, 0], a[:-1, 1]))*107.9*110.6
    if 0.05 < area < 6:
        named_tanks.append((a[:, 1].mean(), a[:, 0].mean(), area, t.get('name')))
used = set()
def pick_tanks(src, rmin, rmax, n, exclude_line=None):
    cands = []
    for k, t in enumerate(named_tanks):
        if k in used: continue
        d = km(src, t)
        if rmin < d < rmax: cands.append((t[2], k, t))
    cands.sort(reverse=True)
    out = []
    for _, k, t in cands:
        if all(km(t, o) > 2.0 for o in out):
            out.append(t); used.add(k)
        if len(out) >= n: break
    return out

# Tarikere lift irrigation scheme: offtake on reach C
tlis = pC[len(pC)//2]
tt = pick_tanks((tlis[0], tlis[1]), 3, 16, 9)
lifted, gmax = mst_network((tlis[0], tlis[1]), tt, tlis[2], 'tlis', 'Tarikere lift scheme pipe network (illustrative)', 'tlis')
add_marker(id='tlis-pump', name='Tarikere lift scheme pump house', kind='pump', conf='reported', lat=tlis[0], lon=tlis[1], z=tlis[2],
           sub='Lifts from the main canal on the approach to the Ajjampura tunnel',
           facts=['Drip irrigation for 20,150 ha and filling of 79 tanks in Tarikere taluk (VJNL)', 'Package-I tender (2017): 6,556 ha and 59 tanks, turnkey with pipe network and drip system', f'Tanks shown sit up to about {gmax:.0f} m, so water must be pumped up from the canal at about {tlis[2]:.0f} m'],
           note='Scheme is reported; pump-house position on this reach and the pipe layout shown are illustrative.', lift=[round(tlis[2]), round(gmax)])

# tank-filling clusters along CBC, TBC, JBC
def along(pts, every_km, start_km=8):
    out = []; acc = 0; nxt = start_km
    for a, b in zip(pts, pts[1:]):
        acc += km(a, b)
        if acc >= nxt: out.append(b); nxt += every_km
    return out
clusters = []
for nm, pts, ev, lab in (('cbc', pc1+pc2, 24, 'Chitradurga Branch tank-filling (illustrative)'),
                         ('tbc', tbl, 26, 'Tumkur Branch tank-filling (illustrative)'),
                         ('jbc', jbl, 14, 'Jagalur Branch tank-filling (illustrative)')):
    for k, p in enumerate(along(pts, ev, 10 if nm != 'jbc' else 12)):
        tk = pick_tanks((p[0], p[1]), 1.5, 9, 4)
        if len(tk) < 2: continue
        gid = f'{nm}f{k}'
        lifted, gmax = mst_network((p[0], p[1]), tk, p[2], gid, lab, gid)
        add_marker(id=f'{gid}-off', name=('Lift offtake' if lifted else 'Gravity offtake')+f' {nm.upper()}-{k+1}', kind='fillpump' if lifted else 'offtake', conf='illustrative',
                   lat=p[0], lon=p[1], z=p[2], sub=lab,
                   facts=[f'Canal water level about {p[2]:.0f} m', f'Highest tank shown about {gmax:.0f} m', 'Needs a pump: tanks sit above the canal' if lifted else 'Tanks sit below the canal, so pipes can run by gravity'],
                   note='Illustrative: shows how tanks are fed from the canal; actual offtakes and tank list are not in open data.')

# ---------------------------------------------------------------- key markers
add_marker(id='s1-pump1', name='Stage-1 Pump House-1 (Tunga intake)', kind='pump', conf='approx', lat=S1_INT[0], lon=S1_INT[1], z=589,
           sub='Package I: Tunga to Bhadra', facts=['Lifts from the Tunga foreshore (Gajanur reservoir FRL about 588 m)', 'Stage 1 lifts 17.40 TMC in total', 'Total static head 89 m in two stages (2015 project note)', 'Status Sept 2026: two remaining transmission-tower works expected to finish within about two months'],
           note='Exact site not in open data. Placed at the Tunga gorge near Mandagadde, where the river lies closest to the Bhadra divide. One report places the scheme at Mutthinakoppa (N.R. Pura taluk).', lift=[589, 633])
add_marker(id='s1-pump2', name='Stage-1 Pump House-2', kind='pump', conf='approx', lat=mid[0], lon=mid[1], z=633,
           sub='Package I: second lift', facts=['Second of two lifts', 'Delivers to the divide at about 678 m'], note='Position estimated from terrain.', lift=[633, 678])
add_marker(id='s1-dc', name='Stage-1 delivery chamber', kind='delivery', conf='approx', lat=S1_DC[0], lon=S1_DC[1], z=678,
           sub='Top of the Tunga lift', facts=['About 678 m: high enough to fall into Bhadra (FRL 657.7 m)', 'From here water runs by gravity'], note='Estimated from terrain.')
add_marker(id='s1-out', name='Outfall into Bhadra reservoir', kind='outfall', conf='approx', lat=s1lv[-1][0], lon=s1lv[-1][1], z=659,
           sub='End of the 11.26 km Tunga to Bhadra canal', facts=['Water from the Tunga tops up the Bhadra reservoir', 'From here it is stored and drawn again at Lakkavalli'], note='Approximate.')
add_marker(id='bhadra-res', name='Bhadra reservoir (Lakkavalli)', kind='reservoir', conf='mapped', lat=13.64, lon=75.58, z=None,
           sub='Storage pivot of the whole system', facts=['FRL about 657.7 m (2,158 ft)', 'Bhadra contributes 12.50 TMC to the project; Tunga adds 17.40 TMC', 'Total diversion 29.90 TMC'], note='')
add_marker(id='lakkavalli-intake', name='Lakkavalli intake', kind='intake', conf='mapped', lat=pA[0][0], lon=pA[0][1], z=pA[0][2],
           sub='Start of Stage-2 (Package II)', facts=['Trial flow into the Chitradurga Branch began here on 6 Sept 2026', 'Package II lifts 29.9 TMC from Bhadra to the Ajjampura tunnel in two stages and is reported physically complete'], note='Canal start mapped near Kenchikoppa, Tarikere taluk.')
add_marker(id='s2-ph1', name='Stage-2 Pump House-1', kind='pump', conf='mapped', lat=rmain1[0][0], lon=rmain1[0][1], z=PH1[0],
           sub='Near Gurupura, Tarikere taluk', facts=['First lift out of the Bhadra basin', 'Lift about 50 m (from about 648 m to about 700 m; terrain estimate)', 'Power for Package I, II and the Tarikere lift: about 242 MW (2015 project note)'], note='Position from the step in the mapped canal; head estimated from terrain.', lift=[PH1[0], PH1[1]])
add_marker(id='s2-aq', name='Jambadahalla aqueduct', kind='aqueduct', conf='mapped', lat=aqu[2][0], lon=aqu[2][1], z=pAq[2][2],
           sub='Near Siddarahalli', facts=['Carries the lift canal over the Jambadahalla valley', 'Valley floor about 20 m below the canal'], note='Mapped in OpenStreetMap as an aqueduct.')
add_marker(id='s2-ph2', name='Stage-2 Pump House-2 (Bettatavarekere)', kind='pump', conf='reported', lat=rmain2[0][0], lon=rmain2[0][1], z=PH2[0],
           sub='Bettatavarekere, Tarikere taluk', facts=['Reported lift 44 m', '18,412 hp (about 13.7 MW) used in the 2019 pilot', 'Pilot released up to 500 cusec towards Vani Vilas Sagar'], note='Location and head reported by Deccan Herald (2019).', lift=[PH2[0], PH2[1]])
add_marker(id='tun-in', name='Ajjampura tunnel inlet', kind='portal', conf='mapped', lat=tun_in[0], lon=tun_in[1], z=TU[0],
           sub='Near Hunasaghatta', facts=['Tunnel about 6.9 to 7.0 km', 'Crosses from the Bhadra basin into the Vedavathi basin'], note='')
add_marker(id='tun-out', name='Ajjampura distribution chamber', kind='distrib', conf='mapped', lat=tun_out[0], lon=tun_out[1], z=TU[1],
           sub='Tunnel outlet near Attimogge, Ajjampura', facts=['Splits flow into the Chitradurga and Tumkur Branch Canals', 'Everything downstream runs by gravity, except tank-filling lifts'], note='')
add_marker(id='cbc-t-in', name='Branch tunnel inlet (Janakallu)', kind='portal', conf='mapped', lat=cbc_tun[0][0], lon=cbc_tun[0][1], z=pct[0][2],
           sub='Chitradurga Branch Canal', facts=['About 2.6 km tunnel to Dodda Kittadahalli'], note='')
add_marker(id='cbc-end', name='Chitradurga Branch tail (Kelagote)', kind='outfall', conf='mapped', lat=pc2[-1][0], lon=pc2[-1][1], z=pc2[-1][2],
           sub='End of mapped canal', facts=['Branch length about 134.6 km (VJNL) or 139.6 km (2015 note)', 'Command 1,07,265 ha drip and 157 tanks (VJNL)', 'Built in 12 packages'], note='')
# two OSM polygons are named Gonuru Kere; the project's Gonur is the one beside the km 114 aqueduct east of Chitradurga
gon = min((e for e in water['elements'] if e['tags'].get('name') == 'Gonuru Kere'),
          key=lambda e: km((e['geometry'][0]['lat'], e['geometry'][0]['lon']), (14.2415, 76.447)))['geometry']
add_marker(id='gonur', name='Gonur kere', kind='tank', conf='reported', lat=float(np.mean([p['lat'] for p in gon])), lon=float(np.mean([p['lon'] for p in gon])), z=None,
           sub='First tank targeted by the 2026 trial flow', facts=['Trial water released on 6 Sept 2026 was expected to reach Gonur within a week'], note='')
add_marker(id='tbc-end', name='Tumkur Branch tail (approx.)', kind='outfall', conf='approx', lat=tbl[-1][0], lon=tbl[-1][1], z=tbl[-1][2],
           sub='Sira taluk area', facts=['Tank filling off the branch: Pavagada, Sira, Hiriyur and Chikkanayakanahalli taluks (9 packages)', 'Reported status: under progress'], note='Approximate.')
add_marker(id='jbc-end', name='Jagalur Branch tail (approx.)', kind='outfall', conf='approx', lat=jbl[-1][0], lon=jbl[-1][1], z=jbl[-1][2],
           sub='Towards Jagalur', facts=['About 26.17 km', 'Irrigation for Jagalur taluk, Davanagere district'], note='Approximate.')
add_marker(id='vvs', name='Vani Vilas Sagar (Marikanive)', kind='reservoir', conf='mapped', lat=13.875, lon=76.43, z=None,
           sub='Hiriyur taluk', facts=['About 2 TMC a year allocated from the project, much of it for drinking water', 'Built 1907 on the Vedavathi river', 'Supplies drinking water to Hiriyur, Chitradurga, Challakere and Hosadurga'], note='')
add_marker(id='gajanur', name='Tunga reservoir (Gajanur)', kind='reservoir', conf='mapped', lat=13.905, lon=75.515, z=None,
           sub='Upper Tunga Project', facts=['FRL about 588 m', 'Source of the 17.40 TMC Tunga lift'], note='')

towns = [('Shivamogga', 13.9299, 75.5681), ('Bhadravathi', 13.8426, 75.7035), ('Tarikere', 13.7062, 75.8184), ('Ajjampura', 13.7248, 76.0013),
         ('N.R. Pura', 13.6108, 75.5117), ('Kadur', 13.5530, 76.0110), ('Birur', 13.5932, 75.973), ('Hosadurga', 13.7988, 76.2831),
         ('Holalkere', 14.0428, 76.1845), ('Chitradurga', 14.2300, 76.3980), ('Hiriyur', 13.9443, 76.6167), ('Challakere', 14.3168, 76.6522),
         ('Jagalur', 14.5123, 76.348), ('Sira', 13.7409, 76.9057), ('Chikkanayakanahalli', 13.4191, 76.6203), ('Huliyar', 13.585, 76.539),
         ('Tiptur', 13.2586, 76.4738), ('Davanagere', 14.4644, 75.9218), ('Mandagadde', 13.7426, 75.4559), ('Lakkavalli', 13.7018, 75.656)]
for n, a, b in towns:
    add_marker(id='town-'+n, name=n, kind='town', conf='mapped', lat=a, lon=b, z=None, sub='', facts=[], note='')

# ---------------------------------------------------------------- pump-station structures (for 3D models)
structures = []
def offset(p, q, f, perp=0.0):
    """p moved f times the vector p->q, plus perp km to the side"""
    dy, dx = (q[0]-p[0])*110.6, (q[1]-p[1])*107.9; L = math.hypot(dx, dy) or 1
    return (p[0]+(dy*f + dx/L*perp)/110.6, p[1]+(dx*f - dy/L*perp)/107.9)
def station(id, name, conf, hall, fore, dc, yard, n, sump, deliv, gfun, src):
    structures.append(dict(id=id, name=name, conf=conf, n=n, sump=sump, deliv=deliv, src=src,
        hall=[round(hall[0], 5), round(hall[1], 5), round(gfun(*hall), 1)], fore=[round(fore[0], 5), round(fore[1], 5), round(gfun(*fore), 1)],
        dc=[round(dc[0], 5), round(dc[1], 5), round(gfun(*dc), 1)], yard=[round(yard[0], 5), round(yard[1], 5), round(gfun(*yard), 1)]))
station('s2-ph1', 'Stage-2 Pump House-1', 'mapped', (13.67645, 75.72145), (13.67716, 75.72092), (13.67528, 75.72231), (13.67747, 75.72231),
        5, PH1[0], PH1[1], elev, 'Building, forebay, five rising mains and delivery cistern traced from satellite imagery')
station('s2-ph2', 'Stage-2 Pump House-2', 'mapped', (13.71698, 75.89217), (13.71713, 75.89169), (13.71596, 75.89381), (13.71536, 75.89196),
        6, PH2[0], PH2[1], elev, 'Building, forebay, six rising-main outlets and delivery cistern traced from satellite imagery')
for sid, nm, a, b, z0, z1 in (('s1-pump1', 'Stage-1 Pump House-1', S1_INT, mid, 589, 633), ('s1-pump2', 'Stage-1 Pump House-2', mid, S1_DC, 633, 678)):
    station(sid, nm, 'approx', a, offset(a, b, -0.18), b, offset(a, b, 0.0, 0.09), 4, z0, z1, s1g, 'Layout is a generic diagram placed from terrain; the real site is not in open data')
# replace the single-line Stage-2 rising mains with the traced hall -> cistern geometry
for l in lines:
    if l['id'] in ('s2-rm1', 's2-rm2'):
        st = [s for s in structures if s['id'] == ('s2-ph1' if l['id'] == 's2-rm1' else 's2-ph2')][0]
        l['pts'] = [[st['fore'][0], st['fore'][1], st['sump']], [st['hall'][0], st['hall'][1], st['sump']], [st['dc'][0], st['dc'][1], st['deliv']]]
for m in markers:
    if m['id'] == 's2-ph1':
        m.update(lat=13.67645, lon=75.72145, sub='Near Shanthipura / Gurupura, Tarikere taluk',
                 facts=['Five parallel rising mains run about 150 m up the slope to a delivery cistern (satellite imagery)',
                        'Water rises from about 649 m in the forebay to about 700 m: roughly 51 m',
                        'Ground at the building is about 692 m and at the cistern about 703 m, so the sump sits in a deep cut fed by the approach canal',
                        'Power for Package I, II and the Tarikere lift: about 242 MW (2015 project note)'],
                 note='Head estimated from terrain on either side; the project has not published it.')
    if m['id'] == 's2-ph2':
        m.update(lat=13.71698, lon=75.89217, conf='mapped', note='Position traced from satellite imagery; head and power reported by Deccan Herald (2019).',
                 facts=['Reported lift 44 m, from about 696 m to 740 m',
                        'Six round outlets are visible on the delivery cistern, one per rising main (satellite imagery)',
                        '18,412 hp (about 13.7 MW) used in the 2019 pilot', 'Pilot released up to 500 cusec towards Vani Vilas Sagar'])

# ---------------------------------------------------------------- CBC chainage (measured from the Ajjampura tunnel outlet)
cbc_chain = pc1 + pct[1:] + pc2[1:]
cd = [0.0]
for a, b in zip(cbc_chain, cbc_chain[1:]): cd.append(cd[-1]+km(a, b))
off0 = km(tun_out, cbc_chain[0])
cd = [c+off0 for c in cd]
def chain_at(lat, lon):
    i = min(range(len(cbc_chain)), key=lambda k: km((lat, lon), cbc_chain[k][:2])); return i, cd[i]
def point_at(ch):
    i = min(range(len(cd)), key=lambda k: abs(cd[k]-ch)); return cbc_chain[i]
print('CBC drawn length km', round(cd[-1], 2))
gq = point_at(114.142)
print('km 114.142 at', gq[:2], 'reported site (14.2415, 76.447) offset km', round(km(gq[:2], (14.2415, 76.447)), 2))
add_marker(id='cbc-gonur-aq', name='Gonur aqueduct (km 114)', kind='aqueduct', conf='reported', lat=14.2415, lon=76.447, z=gq[2],
           sub='Chitradurga Branch Canal, east of Chitradurga',
           facts=['Reported chainage 114.142 km from the Ajjampura distribution chamber', 'The 2026 trial flow reached Gonur on 12 Sept 2026, six days after release',
                  'Beyond Gonur the canal is meant to feed tanks towards Challakere, Pavagada, Jagalur and Molakalmuru'],
           note='Placed where the mapped canal passes chainage 114.142 km.')
for k in range(20, int(cd[-1]), 20):
    p = point_at(k)
    add_marker(id=f'cbc-km{k}', name=f'km {k}', kind='km', conf='mapped', lat=p[0], lon=p[1], z=p[2], sub='Chitradurga Branch Canal chainage', facts=[f'{k} km downstream of the Ajjampura distribution chamber', f'Water level about {p[2]:.0f} m'], note='Chainage measured along the mapped canal.')
for m in markers:
    if m['id'] in ('cbc-t-in', 'vv-escape', 'cbc-end', 'gonur'):
        m['facts'] = [f'Chitradurga Branch km {chain_at(m["lat"], m["lon"])[1]:.0f}'] + m['facts']

# ---------------------------------------------------------------- last mile: where people actually get the water
VVS_DAM = (13.8872, 76.4886)
vvs_lvl = gf(13.875, 76.43)
add_marker(id='vvs-dam', name='Marikanive dam (VVS outlet)', kind='intake', conf='mapped', lat=VVS_DAM[0], lon=VVS_DAM[1], z=vvs_lvl,
           sub='Where Vani Vilas Sagar releases into the Vedavathi', facts=['Drinking-water schemes for Hiriyur, Chitradurga, Challakere and Hosadurga draw from this reservoir', f'Reservoir surface about {vvs_lvl:.0f} m in the terrain model'],
           note='Dam position from the OpenStreetMap river and reservoir outlines.')
DW = {'Hiriyur': ('Downstream on the Vedavathi; reported 2026: 39 villages in the taluk on tanker supply', 0),
      'Chitradurga': ('District headquarters; city supply pumped from VVS', 1),
      'Challakere': ('Drought-prone taluk; also a target for CBC tank filling beyond Gonur', 1),
      'Hosadurga': ('Taluk town on the plateau west of VVS', 1)}
for n, a, b in towns:
    if n not in DW: continue
    gz = gf(a, b); up = gz - vvs_lvl
    path = [(VVS_DAM[0]+(a-VVS_DAM[0])*t, VVS_DAM[1]+(b-VVS_DAM[1])*t) for t in np.linspace(0, 1, 40)]
    add_line(f'dw-{n}', f'Drinking water: Vani Vilas Sagar to {n} (illustrative)', 'dw', 'illustrative', [[p[0], p[1], None] for p in path],
             f'Shows the drinking-water link from Vani Vilas Sagar to {n}. The town sits about {gz:.0f} m, {abs(up):.0f} m {"above" if up > 0 else "below"} the reservoir, so water must be {"pumped up through a rising main" if up > 3 else "pumped or let down by gravity"}, treated and stored in overhead tanks before reaching household taps. The real pipeline route is not in open data.', group='dw')
    for m in markers:
        if m['id'] == 'town-'+n:
            m.update(kind='tap', conf='reported', sub='Drinking water from Vani Vilas Sagar',
                     facts=[DW[n][0], f'Town ground about {gz:.0f} m, reservoir about {vvs_lvl:.0f} m', 'Chain: reservoir → raw-water pumps → treatment plant → overhead tanks → taps and public standposts'],
                     note='VVS drinking-water supply to these four towns is reported; pipeline routes are drawn as straight links.')
# ---------------------------------------------------------------- rivers (reference)
def dp(pts, eps):
    if len(pts) < 3: return pts
    a = np.array(pts); s, e = a[0], a[-1]
    v = e-s; n = np.hypot(*v) or 1
    d = np.abs(v[0]*(a[:, 1]-s[1])-v[1]*(a[:, 0]-s[0]))/n
    i = int(d.argmax())
    if d[i] > eps:
        return dp(pts[:i+1], eps)[:-1]+dp(pts[i:], eps)
    return [pts[0], pts[-1]]
for e in water['elements']:
    t = e['tags']
    if t.get('waterway') != 'river' or not t.get('name'): continue
    pts = [(p['lat'], p['lon']) for p in e['geometry']]
    pts = dp(pts, 0.0012)
    add_line(f'r{e["id"]}', t['name'], 'river', 'mapped', [[a, b, None] for a, b in pts], '', group='river')

# ---------------------------------------------------------------- hydraulic profile (Tunga -> CBC tail)
prof = []
def push(pts, kind, ground=None):
    for k, p in enumerate(pts):
        d = 0 if not prof else prof[-1][0]+km(prof[-1][4:6], p[:2])
        g = ground[k] if ground is not None else p[2]
        prof.append([round(d, 2), round(g, 1), round(p[2], 1), kind, p[0], p[1]])
push([[S1_INT[0], S1_INT[1], 589.0]], 'pump', [589])
push([[mid[0], mid[1], 633.0], [S1_DC[0], S1_DC[1], 678.0]], 'rising', [s1g(*mid), s1g(*S1_DC)])
push(s1lv, 'canal', [s1g(p[0], p[1]) for p in s1lv])
# across the reservoir (water surface)
res_path = [[13.64, 75.53, 657.7], [13.67, 75.60, 657.7], [pA[0][0], pA[0][1], 657.7]]
push(res_path, 'reservoir', [657.7]*3)
for seg, kind in ((pA, 'canal'), (pR1, 'rising'), (pB+pAq[1:]+pB2[1:], 'canal'), (pR2, 'rising'), (pC, 'canal'), (pT, 'tunnel'), (pc1, 'canal'), (pct, 'tunnel'), (pc2, 'canal')):
    s = seg if len(seg) < 400 else seg[::2]
    gr = ground_profile([(p[0], p[1]) for p in s])
    push(s, kind, gr)
prof = [r[:4]+[round(r[4], 5), round(r[5], 5)] for r in prof]
print('profile pts', len(prof), 'total km', prof[-1][0])

data = dict(scenes=dict(head=S_head, full=S_full), lines=lines, markers=markers, profile=prof, structures=structures)
json.dump(data, open(OUT, 'w'), separators=(',', ':'))
print('lines', len(lines), 'markers', len(markers), 'bytes', os.path.getsize(OUT))
