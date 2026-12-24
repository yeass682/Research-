"""torque fills read from Wikipedia engine pages on disk: (engine, vehicle, [(first year, hp, lb-ft)...], page)"""
HAND=[
('ford:crown462v','ford|Mercury|Cougar',[(1994,205,265)],'Ford_Modular_engine'),('ford:crown462v','ford|Ford|Thunderbird',[(1994,205,265)],'Ford_Modular_engine'),
('ford:thrift6','ford|Ford|Maverick (1970)',[(1970,105,156)],'Ford_straight-six_engine'),
('gm:buickv8','gm|Buick|LeSabre',[(1964,210,310)],'Buick_V8_engine'),
('gm:pontiacv8','gm|Pontiac|Chieftain / Star Chief',[(1956,205,294),(1956,227,312)],'Pontiac_V8_engine'),
('stellantis:atlas16','stellantis|Dodge|Diplomat',[(1977,110,180)],'Chrysler_Slant-6_engine'),('stellantis:atlas16','stellantis|Dodge|Dart (classic A-body)',[(1963,145,215)],'Chrysler_Slant-6_engine'),
('stellantis:k25','stellantis|Dodge|Dakota',[(1989,100,136)],'Chrysler_K_engine'),
]
if __name__=='__main__':
    import json,re,fact
    S='/tmp/claude-0/s/476234644542/scratchpad/v233/';R=json.load(open(S+'pw1.json'))['rows']
    T=json.load(open(S+'tqfix.json'));T=[x for x in T if x[6]!='Wikipedia'];n=0
    for e,k,L,p in HAND:
        t=re.sub(r'\s*\n[\s|]*',' / ',fact.T('https://en.wikipedia.org/wiki/'+p))
        for y,h,q in L:
            r=[r for r in R if r['e']==e and (r['k']==k or k[0]=='*' and r['k'].endswith(k[1:])) and r['a']==y and r['hp']==h and not r['tq']]
            if not r: print('NOROW',e,k,y,h);continue
            assert re.search(r'(?<!\d)%d ?b?(hp|horse)[^@]{0,130}?(?<!\d)%d ?lbf?\W'%(h,q),t) or re.search(r'(?<!\d)%d hp.{0,110}(?<!\d)%d lb'%(h,q),t),(k,y,h,q)
            T.append([e,r[0]['k'],y,h,q,'w'+p,'Wikipedia']);n+=1
    json.dump(T,open(S+'tqfix.json','w'));print('wiki fills',n,'total',len(T))
