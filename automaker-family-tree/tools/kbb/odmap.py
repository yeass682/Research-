"""compare every Over-Drive engine entry with the atlas rows of the same vehicle and year"""
import json,re,collections,sys
S='/tmp/claude-0/s/476234644542/scratchpad/'
import od
D=json.load(open(S+'v235/pw1.json'));D=json.loads(D) if isinstance(D,str) else D;R=D['rows']
G='gm|Chevrolet|';F='ford|Ford|';M='ford|Mercury|';P='stellantis|Plymouth|';DD='stellantis|Dodge|'
MAP=[('195[5-8]-chevrolet-full',[G+'Bel Air',G+'Impala']),('chevrolet-corvette|corvette',[G+'Corvette']),('19(54|55|56|57|58)-ford-cars',[F+'Fairlane']),('dodge-lancer',[DD+'Lancer']),('19(60|61|64)-plymouth-valiant',[P+'Valiant']),('chrysler',['stellantis|Chrysler|300 letter series','stellantis|Chrysler|New Yorker','stellantis|Chrysler|Newport']),('packard',['independents|Packard|Caribbean','independents|Packard|Clipper']),('hudson',['stellantis|Hudson|Hornet','stellantis|Hudson|Jet','stellantis|Hudson|Wasp']),('chevrolet-mid-size|chevelle',[G+'Chevelle',G+'El Camino']),('chevy-ii|chevrolet-nova',[G+'Chevy II / Nova']),('camaro',[G+'Camaro']),
 ('chevrolet-pickup',[G+'C/K (1960–91)',G+'Suburban']),('gmc-pickup',['gm|GMC|C/K (1960–91)','gm|GMC|Suburban']),('19(59|60)-chevrolet-full',[G+'Impala',G+'El Camino']),('chevrolet-full',[G+'Impala',G+'Bel Air',G+'Caprice']),
 ('ford-mustang',[F+'Mustang']),('ford-fairlane',[F+'Fairlane',F+'Torino',F+'Ranchero']),('(comet|montego)-cyclone',[M+'Cyclone',M+'Comet']),('cougar',[M+'Cougar']),('ford-full-size|1959-ford-cars',[F+'Galaxie']),
 ('thunderbird',[F+'Thunderbird']),('falcon',[F+'Falcon',F+'Ranchero']),('bronco',[F+'Bronco']),('pontiac-mid',['gm|Pontiac|GTO','gm|Pontiac|Tempest / LeMans']),('firebird',['gm|Pontiac|Firebird']),
 ('oldsmobile-mid',['gm|Oldsmobile|4-4-2','gm|Oldsmobile|Cutlass']),('toronado',['gm|Oldsmobile|Toronado']),('buick-mid',['gm|Buick|Gran Sport','gm|Buick|Skylark']),
 ('dodge-mid',[DD+'Charger',DD+'Coronet R/T',DD+'Super Bee',DD+'Charger Daytona']),('dodge-challenger',[DD+'Challenger']),('dodge-dart',[DD+'Dart (classic A-body)',DD+'Demon']),
 ('plymouth-mid',[P+'Satellite',P+'Road Runner',P+'GTX',P+'Superbird']),('barracuda',[P+'Barracuda']),('valiant-duster',[P+'Duster',P+'Valiant']),('chrysler-(cars-)?fact',['stellantis|Chrysler|300 letter series','stellantis|Chrysler|New Yorker']),
 ('amc-javelin',['stellantis|AMC|Javelin']),('amc-amx',['stellantis|AMC|AMX']),('amc-rebel',['stellantis|AMC|Rebel']),('hudson',['stellantis|Hudson|Hornet']),('packard',['independents|Packard|Caribbean']),('avanti',['independents|Studebaker|Avanti']),('lark',['independents|Studebaker|Lark'])]
def cid(r):
    s=r['t']+' '; q=[int(x) for x in re.findall(r'(?<![\d,$.])(\d{3})(?= ?(?:cu|cid|CID|V8|V-8|six|Six|HO|Hi|Turbo|Windsor|Cleveland|Cobra|two|four|2|4|single|dual|Mark|small|big|HEMI|Hemi|Magnum|wedge|Super|Boss|Police|Rocket|Marauder|inline|\(|,|·| ·|$))',s)]
    return [x for x in q if 130<=x<=460 or x in(472,500)]
def ncid(r): return [int(x) for x in re.findall(r'(?<!\d)(\d{3})(?!\d)',r['n']) if 130<=int(x)<=500]
E=[]
for u in sorted(od.IX):
    if 'over-drive' not in u: continue
    m=re.search(r'/(19\d\d)-([^/]*)/$',u)
    if not m: continue
    y=int(m[1])
    for pat,vs in MAP:
        if re.search(pat,m[1]+'-'+m[2]): break
    else: print('NOMAP',m[2]);continue
    for b in od.blocks(u):
        for n,h in enumerate(b['H']):
            q=b['Q'][n] if len(b['Q'])==len(b['H']) else (b['Q'][0] if len(b['Q'])==1 and len(b['H'])==1 else None)
            E.append(dict(u=u,y=y,vs=vs,d=b['d'],hp=int(h[0]),rpm=h[1],tq=int(q[0]) if q else 0,trpm=q[1] if q else '',net=h[2],title=b['title'],note=b['note'],carb=b['carb'],k=n))
byk=collections.defaultdict(list)
for r in R: byk[r['k']].append(r)
def near(d,L): return any(abs(d-x)<=1.6 for x in L)
def rows(k,y,d): 
    out=[]
    for r in byk[k]:
        if r['a']<=y<=r['b']:
            c=cid(r)
            if near(d,c) or (not c and near(d,ncid(r))): out.append(r)
    return out
if __name__=='__main__':
    c=collections.Counter();U=[]
    for e in E:
        for k in e['vs']:
            L=[r for r in rows(k,e['y'],e['d']) if r['hp']==e['hp']]
            if L: c['match']+=1;c['tq '+('fill' if not L[0]['tq'] else 'same' if L[0]['tq']==e['tq'] else 'diff')]+=1
            else: c['none']+=1;U.append((k,e))
    print(len(E),c);cc=collections.Counter(k for k,e in U)
    for k,n in cc.most_common(): print(n,k,sorted({e['y'] for q,e in U if q==k}))
