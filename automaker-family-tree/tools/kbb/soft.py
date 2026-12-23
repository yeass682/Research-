"""content words in texts that do not occur (by stem) on the cited page: a list for hand review"""
import sys,re,importlib,core,fact
STOP=set('version versions better equipped known badge first later years built between which became their other named called using almost whole there these those where while about after before still without under above upper lower added added inside outside three three-quarter another year\'s engine engines model models sold offered regular package plain original last strongest name names used top end ended small smaller larger bigger number single made makes making used means replaced article figure rating version buyers stronger similar beside never widely usually times takes same step appearance equipment option brand history american'.split())
def st(w):
    for s in ('ings','ing','ies','ied','ed','es','s','ly','er'):
        if w.endswith(s) and len(w)-len(s)>=4: return w[:-len(s)]
    return w
def go(k,kind,lab,txt,sk):
    u=core.SRC.get(sk,sk)
    if not u or '/wiki/' not in u: return
    t=(fact.T(u) or '').lower()
    miss=[w for w in dict.fromkeys(re.findall(r"[a-z][a-z\-]{4,}",txt.lower())) if w not in STOP and st(w) not in t]
    if len(miss)>=MIN: print('%s|%s|%s: %s  <<%s>>'%(k.split('|',1)[-1],kind,lab,txt,' '.join(miss)))
MIN=int(sys.argv[2]) if len(sys.argv)>2 else 2
importlib.import_module(sys.argv[1]); only=sys.argv[3] if len(sys.argv)>3 else ''
for D,kd in ((core.TRIMS,'t'),(core.TERMS,'g')):
    for k,L in D.items():
        if re.search(only,k):
            for t in L: go(k,kd,t['t'],t['d'],t['s'])
for k,L in core.NOTES.items():
    if re.search(only,k):
        for a,b,x,s in L: go(k,'note','',x,s)
for k,a in core.ABOUT.items():
    if re.search(only,k): go(k,'about','',a['s']+' '+a.get('note','')+' '+a.get('id',''),core.ABW[k])
