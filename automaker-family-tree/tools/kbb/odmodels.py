import sys,re,collections,json;import od
G=collections.OrderedDict()
def models():
    for u in sorted(od.IX,key=lambda u:u.split('/')[-2]):
        m=re.search(r'over-drive.*/(\d{4})-([^/]*?)(?:-fact-sheet)?/$',u)
        if not m or m[2].startswith('1973'): continue
        t=od.text(u).replace('\\','').replace('\xa0',' ');t=t[:t.find('Displacement')]
        t=re.sub(r'!?\[([^\]]*)\]\([^)]*\)',r'\1',t)
        for x in re.finditer(r'\*\*([A-Z0-9][^*\n]{2,80}?)\*\*([^\n]{40,})',t):
            n=re.sub(r'[\s–:.-]+$','',x[1]).strip();b=re.sub(r'\*|_','',x[2]).strip(' –:-')
            if re.search('HERE|Check out|Historical|NOTE|Click|Overhead',n): continue
            G.setdefault((m[2],n),[]).append((int(m[1]),b))
    return G
if __name__=='__main__':
    models();L=int(sys.argv[2])
    for (s,n),v in G.items():
        if re.search(sys.argv[1],s): print('%s | %s | %s | %s'%(s.replace('-cars',''),n,','.join(str(y)[2:] for y,_ in v),v[0][1][:L]))
