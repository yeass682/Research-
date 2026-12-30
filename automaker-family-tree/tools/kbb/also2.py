"""second sources for rows that were already there, from the pages read for v241"""
import json
def build(H_AL,core,g1,RENAME):
    B=json.load(open('/tmp/claude-0/s/476234644542/scratchpad/v241/base_full.json'))
    F='ford|Ford|';V=[]
    def v(k,e,y,h,t,u,s): V.append((k,e,y,h,t,u,s))
    b90,b93,b57=("Ford's 1990 brochure","Ford's 1993 brochure","Ford's 1957 brochure")
    for m in('F-250','F-350'):
        for e,h,t in(('ford:windsor58',210,315),('ford:v460',230,390),('ford:idi',180,345)): v(F+m,e,1990,h,t,g1.B90,b90)
        for e,h,t in(('ford:windsor58',200,310),('ford:v460',230,390),('ford:idi',185,360),('ford:i6300',145,265)): v(F+m,e,1993,h,t,g1.B93,b93)
    v(F+'F-150','ford:windsor302',1990,185,270,g1.B90,b90);v(F+'F-150','ford:windsor302',1993,185,270,g1.B93,b93)
    v(F+'F-100','ford:mileage6',1957,139,207,g1.B57,b57);v(F+'F-100','ford:yblock',1957,171,260,g1.B57,b57)
    for m in('F-100','F-250'): v(F+m,'ford:six240',1966,150,234,g1.B66,"Ford's 1966 brochure")
    v(F+'Bronco','ford:windsor58',1994,210,325,g1.BR94,"Ford's brochure");v(F+'Bronco','ford:windsor58',1995,210,325,g1.BR95,"Ford's brochure")
    C='https://content.fordpro.com/content/dam/fordpro/us/en-us/pdf/towing-guides/Ford_Linc_'
    for m in('F-450 Chassis Cab','F-550 Chassis Cab'):
        for y,u in((2011,g1.C11),(2012,g1.C12),(2013,g1.G13),(2014,C+'14RVTTowGuide.pdf'),(2015,C+'15RVTTowGuide.pdf'),(2016,g1.X+'2022/05/2016-Ford-RV-Trailer-Towing-Guide.pdf')): v(F+m,'ford:triton68',y,362,457,u,"Ford's guides")
        v(F+m,'ford:triton68',2017,288,424,g1.G17,"Ford's 2017 chassis cab guide");v(F+m,'ford:triton68',2000,310,425,'https://blueovaltrucks.com/tech/pdf_documents/2000_ford_towing_guide.pdf',"Ford's 2000 towing guide")
    for m in('F-350','F-450','F-550'): v(F+m+' Chassis Cab','ford:ps',2017,330,750,g1.G17,"Ford's 2017 chassis cab guide")
    v(F+'E-Series','ford:triton542v',2000,255,350,'https://blueovaltrucks.com/tech/pdf_documents/2000_ford_towing_guide.pdf',"Ford's 2000 towing guide")
    G='gm|Chevrolet|El Camino'
    v(G,'gm:v6229',1981,110,170,g1.E1,"Chevrolet's brochure");v(G,'gm:sbc267',1981,115,200,g1.E1,"Chevrolet's brochure")
    v('independents|Studebaker|Champ','independents:stude170',1960,90,0,g1.STU,'The Studebaker Drivers Club')
    for e,h in(('stude245',102),('stude224',140),('stude185',92),('stude259',156)): v('independents|Studebaker|E-Series trucks','independents:'+e,1955,h,0,g1.STU,'The Studebaker Drivers Club')
    v('independents|Studebaker|E-Series trucks','independents:dd212',1962,130,0,g1.STU,'The Studebaker Drivers Club')
    host=lambda u:(u or '').split('/')[2] if u else ''
    M={}
    for k,e,y,h,t,u,s in V:
        hit=0
        for r in B:
            if r[0]==k and r[1]==e and r[4]==h and r[5]==t and r[2]<=y<=r[3] and r[6]:
                hit=1
                if host(r[6])!=host(u): M.setdefault('|'.join(map(str,[e,k,r[2],r[3],h,t])),[]).append((y,u,s,r))
        if not hit: print('no row for',k,e,y,h,t)
    out={}
    for key,L in M.items():
        r=L[0][3];ys=sorted({x[0] for x in L});out[key]=['u'+L[0][1],'' if len(ys)==r[3]-r[2]+1 else ', '.join(map(str,ys[:-1]))+' and '+str(ys[-1]) if len(ys)>1 else str(ys[0]),L[0][2]]
    n=lambda e,k,a,b,h,t,u,y,s: out.__setitem__('|'.join(map(str,[e,k,a,b,h,t])),['u'+u,y,s])
    s70="Ford's 1970 sales book"
    for m in('F-100','F-250','F-350'):
        n('ford:six240',F+m,1967,1971,150,234,g1.B70,'1970',s70);n('ford:fetruck',F+m,1968,1971,215,327,g1.B70,'1970',s70);n('ford:fetruck',F+m,1968,1971,255,376,g1.B70,'1970',s70)
        n('ford:i6300',F+m,1968,1971,165,294,g1.VIN(71),'',"FORDification's VIN tables") if 0 else None
    n('ford:windsor302',F+'F-100',1969,1971,205,300,g1.B70,'1970',s70)
    n('gm:sbc305c','gm|GMC|Jimmy (full-size)',1985,1986,160,235,core.W+'Chevrolet_K5_Blazer','','Wikipedia')
    for a,b in RENAME.items():
        if a in H_AL: out.setdefault(b,H_AL[a])
    out={k:x for k,x in out.items() if k not in H_AL}
    print('second sources added',len(out));return out
