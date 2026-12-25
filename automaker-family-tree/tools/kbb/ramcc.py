import re
D='/tmp/claude-0/s/476234644542/scratchpad/v236/pdfs/rc%d/d.txt'
DOC={2024:0,2023:1,2022:2,2021:3,2019:4,2014:6}
ROW=re.compile(r'(\d\.\d\d)\s+((?:[\d,]{5,7}\s+){3,9}[\d,]{5,7})\s*$')
def parse(y):
    T=open(D%DOC[y],encoding='utf8',errors='ignore').read().replace('\f','\n').split('\n');mod=None;R={};bad=0;n=0
    for i,l in enumerate(T):
        m=re.search(r'RAM (3500|4500|5500) CHASSIS CAB',l)
        if m and 'CHART' in l: mod=m[1]
        l=re.sub(r'\d{4}\/\d{4}','6,500',l);r=ROW.search(l)
        if not r or not mod: continue
        n+=1
        v=[int(x.replace(',','')) for x in r[2].split()]
        a=i
        while a>0 and T[a-1].strip() and i-a<2 and not ROW.search(T[a-1]): a-=1
        b=i
        while b+1<len(T) and T[b+1].strip() and b-i<2 and not ROW.search(T[b+1]): b+=1
        tx=l if y==2014 else ' '.join(T[a:b+1])
        eng='5.7' if '5.7L' in tx else '6.4' if re.search(r'6\.4L|HEMI|GAS',tx) else 'D' if re.search('Cummins|DIESEL|Diesel',tx) else None
        tr='Aisin' if (r[1]=='4.44' and '8HP' in tx) else 'M' if re.search(r'\bM6|G56',tx) else 'A8' if '8HP' in tx else 'Aisin' if re.search(r'AS6[69]',tx) else 'A6'
        if not eng or not(2<=len(v)): bad+=1;continue
        q=R.setdefault((mod,eng,tr),[]);q.append((v[-1],v[-2],v[1],v[0],r[1]))
    return R,n,bad
if __name__=='__main__':
    for y in sorted(DOC):
        R,n,bad=parse(y);print(y,n,'rows bad',bad)
        for k in sorted(R):
            q=R[k];m=max(q);print('  ',k,len(q),'max trailer',m[0],'gcwr',m[1],'axle',m[4],'maxGCWR',max(x[1] for x in q),'maxpay',max(x[2] for x in q),'gvwr',sorted({x[3] for x in q}))
