import sys,re,io,contextlib
import g2
def go(p):
    last=None
    for (y,s),L in sorted(g2.BL.items(),key=lambda x:(x[0][1].split('-')[0],x[0][1][-14:],x[0][0])):
        if not re.search(p,'%d-%s'%(y,s)): continue
        print('##',y,s.replace('-fact-sheet',''));seen=set()
        for e in L:
            k=(e['d'],e['hp'],e['tq'])
            t=re.sub(r'(?i)overhead valves?|combustion chambers\.?|All Transmissions:?|Transmission|CID|Carburetor|[*\\]','',e['title'])
            t=re.sub(r'\s+',' ',t).strip(' .:–-')
            n=re.sub(r'(?i)^.*?NOTE.?:?','',e['note'])[:75]
            if k in seen and not n: continue
            seen.add(k);print(' %g %d/%d %s | %s'%(*k,t[:60],n))
go(sys.argv[1])
