"""second sources for rows that were already there, from the pages read for v240"""
import re
def build(H_AL,core,g1,RENAME):
    import json
    B=json.load(open('/tmp/claude-0/s/476234644542/scratchpad/v240/base_full.json'))
    TG=lambda y:'https://www.thirdgen.org/%d-pontiac-firebird/'%y;TE=lambda y:'https://www.teufert.net/camaro/%d.htm'%y;C='https://www.cars.com/research/'
    V=[] # key,eid,year,hp,tq,url,site
    CA='gm|Chevrolet|Camaro';FB='gm|Pontiac|Firebird'
    def v(k,e,y,h,t,u,s): V.append((k,e,y,h,t,u,s))
    for y,h,t in((1977,185,280),(1978,185,280)): v(CA,'gm:atlas15',y,h,t,TE(y),'Teufert.net')
    c83='https://www.thirdgen.org/1983-chevy-camaro/'
    for e,h,t in(('gm:lu5',175,250),('gm:l69',190,240)): v(CA,e,1983,h,t,c83,'ThirdGen.org')
    for y in(1984,1985,1986): v(CA,'gm:l69',y,190,240,TG(y),'ThirdGen.org')
    v(CA,'gm:lu5',1982,165,240,TG(1982),'ThirdGen.org');v(CA,'gm:ironduke',1982,90,132,TG(1982),'ThirdGen.org');v(CA,'gm:sbc305c',1985,155,245,TG(1985),'ThirdGen.org');v(CA,'gm:tpi',1985,215,275,TG(1985),'ThirdGen.org');v(CA,'gm:tpi',1987,225,330,TG(1987),'ThirdGen.org')
    v(FB,'gm:sbc305c',1982,145,240,TG(1982),'ThirdGen.org');v(FB,'gm:b38t',1989,250,340,TG(1989),'ThirdGen.org');v(FB,'gm:gm60v6',1992,140,180,TG(1992),'ThirdGen.org')
    c=lambda k,e,y,h,t,p: v(k,e,y,h,t,C+p+'/','Cars.com')
    VW='vw|Volkswagen|'
    c(VW+'New Beetle','vw:tdi19',1998,90,149,'volkswagen-new_beetle-1998/specs/105848')
    c('gm|Saab|900','gm:saab900n',1994,150,155,'saab-900-1997/specs/104213') if 0 else None
    c('toyota|Toyota|Solara','toyota:5sfe',1999,135,147,'toyota-camry_solara-1999/specs/107344');c('ford|Ford|Explorer','ford:cologne40',1997,205,250,'ford-explorer-1997/specs/104768')
    c('mazda|Mazda|626','mazda:mazda20fs',1997,118,127,'mazda-626-1997/specs/103958')
    G='https://www.fordservicecontent.com/Ford_Content/catalog/owner_guides/'
    v('ford|Ford|Explorer','ford:cologne40',1998,205,250,G+'98expog1e.pdf',"Ford's owner's guide");v('ford|Ford|Explorer','ford:cologne40',1999,210,240,G+'99expog1e.pdf',"Ford's owner's guide")
    S='subaru|Subaru|';c1='https://www.cars101.com/'
    for y in(1995,1996): v(S+'Legacy','subaru:ej22',y,135,140,c1+'subaru_legacy_archive95_97.html','Cars101')
    for y in(1993,1994,1995,1996): v(S+'Impreza','subaru:ej18',y,110,110,c1+'impreza_archive93_96.html','Cars101')
    v(S+'Impreza','subaru:ej22',1997,137,145,c1+'impreza_archive97-99.html','Cars101');v(S+'Impreza','subaru:ej22',1998,137,145,c1+'impreza_archive97-99.html','Cars101')
    host=lambda u:(u or '').split('/')[2] if u else ''
    M={}
    for k,e,y,h,t,u,s in V:
        for r in B:
            if r[0]==k and r[1]==e and r[4]==h and r[5]==t and r[2]<=y<=r[3] and r[6] and host(r[6])!=host(u): M.setdefault('|'.join(map(str,[e,k,r[2],r[3],h,t])),[]).append((y,u,s,r))
    out={}
    for key,L in M.items():
        r=L[0][3];ys=sorted({x[0] for x in L});out[key]=['u'+L[0][1],'' if len(ys)==r[3]-r[2]+1 else ', '.join(map(str,ys[:-1]))+' and '+str(ys[-1]) if len(ys)>1 else str(ys[0]),L[0][2]]
    # new rows checked on a second page
    n=lambda e,k,a,b,h,t,u,y,s: out.__setitem__('|'.join(map(str,[e,k,a,b,h,t])),['u'+u,y,s])
    v5='gm:gen4vortec53'
    n(v5,'gm|Chevrolet|Suburban',2009,2009,310,335,C+'chevrolet-suburban-2009/specs/','','Cars.com');n(v5,'gm|Chevrolet|Suburban',2010,2014,320,335,C+'chevrolet-suburban-2010/specs/','2010 to 2012','Cars.com');n(v5,'gm|Chevrolet|Tahoe',2010,2014,320,335,C+'chevrolet-tahoe-2010/specs/','2010 to 2012','Cars.com')
    for a,b in RENAME.items():
        if a in H_AL: out.setdefault(b,H_AL[a])
    out={k:x for k,x in out.items() if k not in H_AL}
    print('second sources added',len(out));return out
