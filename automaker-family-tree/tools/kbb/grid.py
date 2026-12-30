# strict reader for Ford guide tables: every data row must hold axle, GCWR and exactly N cells ("–" = blank)
import re,sys,json
D='/tmp/claude-0/s/476234644542/scratchpad/v241/pdfs/webfetch-1798659'
P={'2013':'153257-e6jopb','2014':'162957-u0uyho','2015':'162636-68cxbw','2016':'155568-g84a4b','2011':'163675-8zna9e','2005':'153253-3hjnc8'}
def page(y,i): return open(D+P[y]+'/d.txt').read().split('\f')[i-1]
FN=r'(?:\s?\(\d\))?'
CELL=r'(?:\d{1,2},\d{3}(?:/\d{1,2},\d{3})?(?:\(\d\)/\d{1,2},\d{3})?%s|–)'%FN
def rows(y,i,N,start,stop=None):
    t=page(y,i);a=t.index(start) if isinstance(start,str) else start;b=t.find(stop,a+5) if stop else len(t)
    if b<0:b=len(t)
    ax='';out=[];bad=[]
    for l in t[a:b].split('\n'):
        s=re.sub(r'\s+',' ',l).strip()
        m=re.search(r'(?:(?<=\s)|^)((?:\d\.\d\d(?:/\d\.\d\d)?(?:\(\d\))? )?)(\d{1,2},\d{3}(?:/\d{1,2},\d{3})?(?:\(\d\))?(?:/\d{1,2},\d{3}(?:\(\d\))?)?) ((?:%s ?){%d})(?:\D.*)?$'%(CELL,N),s)
        if not m:
            if len(re.findall(r'\d,\d{3}|–',s))>=max(3,N//2):bad.append(s)
            elif s:out.append(('T',s))
            continue
        pre=s[:m.start()].strip()
        if m[1]:ax=m[1].strip()
        if pre and not m[1]: 
            k=re.search(r'(\d\.\d\d(?:/\d\.\d\d)?)$',pre)
            if k:ax=k[1]
        c=re.findall(CELL,m[3]);assert len(c)==N
        out.append(('R',pre,ax,m[2],c))
    return out,bad
if __name__=='__main__':
    for y,i,N,s,e in [('2013',16,12,'CONVENTIONAL',None),('2013',17,24,'CONVENTIONAL',None),('2014',16,12,'CONVENTIONAL',None),('2014',17,24,'CONVENTIONAL',None),('2015',18,12,'CONVENTIONAL',None),('2015',19,24,'CONVENTIONAL',None),('2016',18,12,'CONVENTIONAL',None),('2016',19,24,'CONVENTIONAL',None),('2011',20,12,'CONVENTIONAL',None)]:
        o,b=rows(y,i,N,s,e);print('#####',y,i,'rows',sum(x[0]=='R' for x in o),'bad',len(b))
        for x in o:
            if y in('2013','2016') or x[0]=='T': print(x[1][:150] if x[0]=='T' else '  %s|%s|%s|%s'%(x[1],x[2],x[3],' '.join(x[4])))
        for x in b:print('BAD',x)
