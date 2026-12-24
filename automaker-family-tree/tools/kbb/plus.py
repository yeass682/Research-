# compact list of sheet engines missing from a vehicle: grouped by (disp,hp,tq,carb) with years and notes
import sys,re,collections,odmap
from odmap import *
VN={ 'gm|Chevrolet|Bel Air':r'chevrolet-full','gm|Pontiac|Tempest / LeMans':'pontiac-mid','stellantis|Plymouth|Valiant':'valiant','stellantis|Chrysler|Newport':r'/19\d\d-chrysler','independents|Packard|Clipper':'packard','stellantis|Hudson|Wasp':'hudson','stellantis|Hudson|Jet':'hudson'}
def show(k,all=False):
    g=collections.OrderedDict()
    for e in E:
        if k in VN:
            if not re.search(VN[k],e['u']): continue
        elif k not in e['vs']: continue
        L=[r for r in rows(k,e['y'],e['d']) if r['hp']==e['hp']]
        if L and not all: continue
        n=re.sub(r'\*|\\','',e['note'] or '');n=re.sub(r'\s+',' ',n)
        x=g.setdefault((e['d'],e['hp'],e['tq'],re.sub(r'[^\d x-]','',(e['carb'] or ''))[:6].strip()),[[],collections.OrderedDict()])
        x[0].append(str(e['y'])[2:]+('' if len(rows(k,e['y'],e['d']))==0 else '^'));x[1].setdefault(n[:170],[]).append(str(e['y'])[2:])
    print('\n##',k)
    for (d,h,q,c),(ys,ns) in sorted(g.items(),key=lambda t:(t[0][0],t[1][0][0])):
        print(' ',d,'%d/%d'%(h,q),c,','.join(ys),'|',' || '.join('%s: %s'%(','.join(v),n) for n,v in ns.items() if n))
if __name__=='__main__':
    for k in sys.argv[1:]: show(k)
