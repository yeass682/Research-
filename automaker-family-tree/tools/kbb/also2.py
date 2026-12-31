"""second sources for rows that were already there, from the pages read for v242"""
import json
def build(H_AL,core,g1,RENAME):
    B=json.load(open('/tmp/claude-0/s/476234644542/scratchpad/v242/base_full.json'))
    V=[]
    def v(k,e,y,h,t,u,s): V.append((k,e,y,h,t,u,s))
    M='ford|Mercury|';A='stellantis|AMC|';O='gm|Oldsmobile|';F='ford|Ford|';m64,m66,m71="Mercury's 1964 brochure","Mercury's 1966 brochure","Mercury's 1971 brochure"
    for h,t in((240,350),(285,370)): v(M+'Cougar','ford:boss351',1971,h,t,g1.M71,m71)
    v(M+'Cougar','ford:cj429',1971,370,450,g1.M71,m71)
    for h,t in((320,460),(360,480)): v(M+'Marquis','ford:v460',1971,h,t,g1.M71,m71)
    for h,t in((100,148),(115,180)): v(M+'Comet','ford:thrift6',1971,h,t,g1.M71,m71)
    v(M+'Comet','ford:thrift6',1964,101,156,g1.M64,m64);v(M+'Cyclone','ford:windsor302',1964,210,300,g1.M64,m64)
    v(M+'Comet','ford:thrift6',1966,120,190,g1.M66,m66)
    for k in('Comet','Cyclone'):
        v(M+k,'ford:windsor302',1966,200,282,g1.M66,m66)
        for h,t in((265,401),(275,405)): v(M+k,'ford:fe',1966,h,t,g1.M66,m66)
    v(M+'Cyclone','ford:fe',1966,335,427,g1.M66,m66)
    ob="Oldsmobile's 1966 brochure"
    v(O+'Toronado','gm:oldsv8',1966,385,475,g1.O66,ob);v(O+'4-4-2','gm:oldsv8',1966,350,440,g1.O66,ob)
    a70,a71,a72=["AMC's %d brochure"%y for y in(1970,1971,1972)];S6,V8='stellantis:amcsix','stellantis:amcv8'
    v(A+'Hornet',V8,1970,210,305,g1.A70,a70)
    for k in('Hornet','Gremlin'):
        v(A+k,S6,1970,128,182,g1.A70,a70);v(A+k,S6,1970,145,215,g1.A70,a70)
    v(A+'Gremlin',V8,1972,150,245,g1.A72,a72);v(A+'Matador',V8,1972,150,245,g1.A72,a72);v(A+'Javelin',V8,1972,150,245,g1.A72,a72)
    v(A+'Ambassador',V8,1970,210,305,g1.A70,a70);v(A+'Ambassador',V8,1970,325,420,g1.A70,a70)
    v(A+'Javelin',V8,1970,245,365,g1.A70,a70);v(A+'Javelin',V8,1971,330,430,g1.A71,a71);v(A+'AMX',V8,1970,325,420,g1.A70,a70)
    for h,t in((210,305),(245,365),(325,420),(340,430)): v(A+'Rebel',V8,1970,h,t,g1.A70,a70)
    WK=core.W;C='gm|Chevrolet|Caprice'
    v('gm|Buick|Riviera','gm:buickv8',1967,360,475,WK+'Buick_Riviera','Wikipedia');v('gm|Buick|Century','gm:b33',1992,160,185,WK+'Buick_Century','Wikipedia');v('gm|Buick|Century','gm:v3100',1994,160,185,WK+'Buick_Century','Wikipedia')
    v(C,'gm:atlas15',1976,145,250,WK+'Chevrolet_Caprice','Wikipedia');v(C,'gm:sbc400',1976,175,305,WK+'Chevrolet_Caprice','Wikipedia');v(C,'gm:sbc400',1974,150,295,WK+'Chevrolet_Caprice','Wikipedia')
    X=F+'Mustang';st='Steeda'
    for e,y,h,t in(('ford:cologne2829',1979,109,142),('ford:windsor302',1979,139,250),('ford:windsor302',1983,175,245),('ford:lima23t',1984,175,210),('ford:windsor302',1985,210,270),('ford:windsor302',1986,200,285)): v(X,e,y,h,t,g1.STD,st)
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
    for a,b in RENAME.items():
        if a in H_AL: out.setdefault(b,H_AL[a])
    out={k:x for k,x in out.items() if k not in H_AL}
    print('second sources added',len(out));return out
