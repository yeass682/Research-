"""torque fills read from Wikipedia engine pages on disk: (engine, vehicle, [(first year, hp, lb-ft)...], page)"""
HAND=[
('ford:cologne2829','ford|Ford|Bronco II',[(1986,140,170)],'Ford_Cologne_engine'),
('ford:cologne40ohv','mazda|Mazda|B-Series',[(2000,160,225)],'Ford_Cologne_engine'),
('ford:cologne40','tata|Discovery|LR3',[(2005,216,250)],'Ford_Cologne_engine'),
('ford:crown462v','ford|Ford|Crown Victoria',[(1992,210,270),(1998,215,285),(2001,235,275),(2003,239,282),(2004,250,297)],'Ford_Modular_engine'),
('ford:fetruck','ford|Ford|F-100',[(1967,208,310)],'Ford_FE_engine'),('ford:fetruck','ford|Ford|F-250',[(1967,208,310)],'Ford_FE_engine'),('ford:fetruck','ford|Ford|F-350',[(1967,208,310)],'Ford_FE_engine'),
('ford:thrift6','ford|Ford|Bronco',[(1966,105,156)],'Ford_straight-six_engine'),('ford:thrift6','ford|Ford|F-100',[(1967,105,156)],'Ford_straight-six_engine'),('ford:thrift6','ford|Ford|F-250',[(1967,105,156)],'Ford_straight-six_engine'),('ford:thrift6','ford|Ford|F-350',[(1967,105,156)],'Ford_straight-six_engine'),
('ford:windsor302','ford|Mercury|Cyclone',[(1964,210,300)],'Ford_Windsor_engine'),('ford:windsor302','ford|Ford|Fairlane',[(1963,271,312),(1964,271,312),(1964,195,285),(1962,164,258)],'Ford_Windsor_engine'),('ford:windsor302','ford|Mercury|Comet',[(1963,164,258)],'Ford_Windsor_engine'),
('gm:atlas14','gm|Chevrolet|El Camino',[(1975,105,185)],'Chevrolet_Turbo-Thrift_engine'),('gm:atlas14','gm|Chevrolet|Chevy II / Nova',[(1972,110,185),(1976,105,185),(1977,110,195)],'Chevrolet_Turbo-Thrift_engine'),
('gm:atlas14','gm|Chevrolet|Chevy Van',[(1965,140,220),(1967,140,220),(1967,155,235)],'Chevrolet_Turbo-Thrift_engine'),('gm:atlas14','gm|GMC|Handi-Van',[(1965,140,220),(1967,140,220),(1967,155,235)],'Chevrolet_Turbo-Thrift_engine'),
('gm:lb4','gm|Chevrolet|S-10 Blazer',[(1989,160,235)],'Chevrolet_90°_V6_engine'),
('honda:j30na','honda|Acura|CL',[(1997,200,195)],'Honda_J_engine'),('honda:j32','honda|Acura|TL',[(2002,225,217)],'Honda_J_engine'),('honda:j35','honda|Acura|TSX',[(2010,280,254)],'Honda_J_engine'),('honda:j35','honda|Honda|Odyssey',[(2002,240,242)],'Honda_J_engine'),('honda:j37','honda|Acura|RL',[(2009,300,271)],'Honda_J_engine'),
('nissan:l16l20','nissan|Datsun|620 Pickup',[(1972,96,100)],'Nissan_L_engine'),
('nissan:z24','nissan|Nissan|Pathfinder',[(1987,106,137)],'Nissan_Z_engine'),('nissan:z24','nissan|Nissan|Hardbody',[(1986,106,137)],'Nissan_Z_engine'),('nissan:z24','nissan|Datsun|Pickup Long Body Deluxe (720)',[(1983,103,134),(1986,106,137)],'Nissan_Z_engine'),
('stellantis:amcsix','stellantis|AMC|Gremlin',[(1970,128,182)],'AMC_straight-6_engine'),('stellantis:atlas16','stellantis|Dodge|A100',[(1964,145,215)],'Chrysler_Slant-6_engine'),
('stellantis:k22','stellantis|Dodge|Shelby Charger',[(1984,110,129)],'Chrysler_K_engine'),('stellantis:k22','stellantis|Chrysler|LeBaron',[(1985,146,168)],'Chrysler_K_engine'),('stellantis:k22','stellantis|Dodge|Daytona',[(1984,142,160),(1985,146,168)],'Chrysler_K_engine'),('stellantis:k22','stellantis|Dodge|Lancer',[(1988,146,168)],'Chrysler_K_engine'),
('stellantis:k25','stellantis|Chrysler|LeBaron',[(1986,100,136)],'Chrysler_K_engine'),('stellantis:k25','stellantis|Dodge|Daytona',[(1986,100,136)],'Chrysler_K_engine'),('stellantis:k25','stellantis|Dodge|Spirit',[(1989,150,180)],'Chrysler_K_engine'),
('toyota:1gfe','toyota|Toyota|Mark II',[(2000,158,148),(2002,158,148)],'Toyota_G_engine'),('toyota:1gfe','toyota|Toyota|Verossa',[(2001,158,148)],'Toyota_G_engine'),('toyota:1gfe','toyota|Toyota|Altezza',[(1998,158,148),(2001,158,148)],'Toyota_G_engine'),
('toyota:1jzfse','toyota|Toyota|Mark II',[(2000,197,184),(2002,197,184)],'Toyota_JZ_engine'),('toyota:1jzfse','toyota|Toyota|Verossa',[(2001,197,184)],'Toyota_JZ_engine'),('toyota:1jzfse','toyota|Toyota|Brevis',[(2001,197,184)],'Toyota_JZ_engine'),
('toyota:1jzge','toyota|Toyota|Mark II',[(2000,197,185)],'Toyota_JZ_engine'),('toyota:1jzge','toyota|Toyota|Chaser',[(1996,197,185)],'Toyota_JZ_engine'),('toyota:1jzge','toyota|Toyota|Progrès',[(1998,197,185)],'Toyota_JZ_engine'),
('toyota:1jzgte','toyota|Toyota|Mark II',[(2000,276,280),(2002,276,280)],'Toyota_JZ_engine'),('toyota:1jzgte','toyota|Toyota|Verossa',[(2001,276,280)],'Toyota_JZ_engine'),('toyota:1jzgte','toyota|Toyota|Chaser',[(1996,276,280)],'Toyota_JZ_engine'),
('toyota:2jz','toyota|Toyota|Chaser',[(1996,217,217)],'Toyota_JZ_engine'),('toyota:2jz','toyota|Toyota|Altezza',[(2001,217,217)],'Toyota_JZ_engine'),('toyota:2jzfse','toyota|Toyota|Brevis',[(2001,217,217)],'Toyota_JZ_engine'),
('toyota:rtruck','toyota|Toyota|Pickup',[(1989,109,138)],'Toyota_R_engine'),
]
if __name__=='__main__':
    import json,re,fact
    S='/tmp/claude-0/s/476234644542/scratchpad/v232/';R=json.load(open(S+'pw_base.json'))['rows']
    T=json.load(open(S+'tqfix.json'));T=[x for x in T if x[6]!='Wikipedia'];n=0
    for e,k,L,p in HAND:
        t=re.sub(r'\s*\n[\s|]*',' / ',fact.T('https://en.wikipedia.org/wiki/'+p))
        for y,h,q in L:
            r=[r for r in R if r['e']==e and (r['k']==k or k[0]=='*' and r['k'].endswith(k[1:])) and r['a']==y and r['hp']==h and not r['tq']]
            if not r: print('NOROW',e,k,y,h);continue
            assert re.search(r'(?<!\d)%d ?b?(hp|horse)[^@]{0,130}?(?<!\d)%d ?lbf?\W'%(h,q),t) or re.search(r'(?<!\d)%d hp.{0,110}(?<!\d)%d lb'%(h,q),t),(k,y,h,q)
            T.append([e,r[0]['k'],y,h,q,'w'+p,'Wikipedia']);n+=1
    json.dump(T,open(S+'tqfix.json','w'));print('wiki fills',n,'total',len(T))
