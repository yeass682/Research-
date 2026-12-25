# v238: early versions pasted one brand-wide trim list onto every model. Keep an entry only where it belongs.
import re,json,collections
S='/tmp/claude-0/s/476234644542/scratchpad/'
SH=collections.defaultdict(dict)
for l in open(S+'v239/share.txt'):
    p=l.rstrip('\n').split(' | ')
    if len(p)<4: continue
    for x in p[3].split(', '):
        m=re.match(r'(.*?)([*+]*)$',x);SH[p[0],m[1]][p[1]]=(m[2],p[2])
PW=collections.defaultdict(list)
for r in json.load(open(S+'v239/pw.json')): PW[r[0]].append(r[6].split('·')[0])
def fix(H,show=False):
    L=H.split('\n');n=0;log=[]
    for i,l in enumerate(L):
        if not 4366<=i+1<=4530: continue
        m=re.match(r'TRIM_INFO\["([^"]+)"\]=(\[.*?\])(\.concat\(TRIM_INFO\["[^"]+"\]\|\|\[\]\))?;\s*$',l)
        if not m or m[1].split('|')[1] not in('Audi','Mercury','Saturn','Range Rover','Discovery','Defender'): continue
        g,b,mo=m[1].split('|');T=json.loads(m[2]);k=[];d=[]
        for t in T:
            q=SH[b,mo].get(t['t'])
            ti=re.sub(r'_\(.*','',q[1].split('/wiki/')[1]) if q and '/wiki/' in q[1] else ''
            own=ti in ((b+' '+mo).replace(' ','_'),mo.replace(' ','_')) or any(re.search(r'(?<![\w-])'+re.escape(t['t'])+r'(?![\w-])',x) for x in PW[m[1]])
            if b=='Defender': q,own=('',''),t['t'] in('Defender 90 NAS','110 County NAS')
            (k if q is None or '+' in q[0] or own else d).append(t)
        L[i]='TRIM_INFO[%s]=%s%s;'%(json.dumps(m[1]),json.dumps(k,ensure_ascii=False),m[3] or '');n+=len(d)
        log.append((i+1,mo,[t['t'] for t in k],[t['t'] for t in d]))
    return '\n'.join(L),n,log
if __name__=='__main__':
    h,n,log=fix(open(S+'v239/base.html').read())
    for x in log: print(x[0],x[1],'\n   KEEP',x[2],'\n   DROP',x[3])
    print(n)
