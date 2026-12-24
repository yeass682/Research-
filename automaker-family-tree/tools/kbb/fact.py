"""every name, number and year in hand-written trims, terms, abouts and notes must be on the cited page"""
import sys,re,importlib,core
sys.path.insert(0,'/tmp/claude-0/s/476234644542/scratchpad/v229');import pg
from functools import lru_cache
S0=set('A An The In It Its Of On Sold No Name From First Last One Two Three Four Both And Until For With These They That Also Not Only Until Equipment Red Base Regular Later Used Version Custom Used Half Drive American America US GM Ford Chevrolet GMC Dodge Jeep Kbb KBB Wikipedia'.split())
@lru_cache(None)
def T(u):
    import find
    fs=find.files(u.split('/wiki/')[1])
    if not fs: return None
    return '\n'.join(pg.clean(pg.raw(f)) for f in fs).replace(',','')
def yrs(t): return set(map(int,re.findall(r'\b(1[89]\d\d|20\d\d)\b',t)))
def chk(k,kind,lab,txt,sk,ys=()):
    u=core.SRC.get(sk,sk)
    if '/wiki/' not in u: return
    t=T(u)
    if t is None: print('NOPAGE',u);return
    low=t.lower();x=(lab+' . '+txt).replace(',','');miss=[]
    for w in set(re.findall(r"\b[A-Z][A-Za-z'’\-]{2,}\b|\b[A-Z]{2,}\d*\b|\b\d[\d.]*\b",x)):
        if w in S0: continue
        q=w.lower().strip(".").replace('’',"'")
        if q not in low and q.replace('-',' ') not in low and not(q.endswith('s') and q[:-1] in low): miss.append(w)
    # words that start a sentence are ordinary words: keep if numeric or appearing mid-sentence capitalised
    mm=[w for w in miss if re.search(r'\d',w) or re.search(r'[a-z,(] '+re.escape(w)+r'\b',x) or w in lab]
    Y=yrs(t);ym=[y for y in ys if y not in Y and str(y)[2:] not in re.findall(r"[–\-/']?(\d\d)\b",t) ]
    if mm or ym: print('%s | %s | %s | miss %s %s'%(k.split('|',1)[-1],kind,lab,mm,ym or ''))
if __name__=='__main__':
    for a in sys.argv[1:]: importlib.import_module(a)
    for k,L in core.TRIMS.items():
        for t in L: chk(k,'trim',t['t'],t['d'],t['s'],t.get('y') or ())
    for k,L in core.TERMS.items():
        for t in L: chk(k,'term',t['t'],t['d'],t['s'])
    for k,L in core.NOTES.items():
        for a,b,x,s in L: chk(k,'note','',x,s,(a,b))
    for k,a in core.ABOUT.items():
        if core.ABW.get(k): chk(k,'about','',' '.join([a['s'],a.get('note',''),a.get('id','')]+[' '.join(g) for g in a.get('g',[])]),core.ABW[k])
    import re as _r
    for e,L in core.ROWS.items():
        for r in L:
            u=r[7]['source']
            if '/wiki/' not in u: continue
            x=T(u)
            if x is None: print('NOPAGE',u);continue
            ms=[n for n in (r[3],r[4]) if n and not _r.search(r'(?<![\d.])%d(?!\d)'%n,x)]
            if ms: print('ROW',e,r[0],r[1],r[2],r[3],r[4],r[5],'miss',ms)
