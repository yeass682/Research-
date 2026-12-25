"""torque fills read from Wikipedia engine pages on disk: (engine, vehicle, [(first year, hp, lb-ft)...], page)"""
HAND=[
('ford:cologne2829','ford|Ford|Pinto',[(1975,97,139),(1976,103,149),(1977,93,140),(1978,90,143),(1979,102,138)],'Ford_Pinto'),
]
if __name__=='__main__':
    import json,re,fact
    S='/tmp/claude-0/s/476234644542/scratchpad/v234/';R=json.load(open(S+'pw1.json'))['rows']
    T=json.load(open(S+'tqfix.json'));T=[x for x in T if x[6]!='Wikipedia'];n=0
    for e,k,L,p in HAND:
        t=re.sub(r'\s*\n[\s|]*',' / ',fact.T('https://en.wikipedia.org/wiki/'+p))
        for y,h,q in L:
            r=[r for r in R if r['e']==e and (r['k']==k or k[0]=='*' and r['k'].endswith(k[1:])) and r['a']==y and r['hp']==h and not r['tq']]
            if not r: print('NOROW',e,k,y,h);continue
            assert re.search(r'(?<!\d)%d ?b?(hp|horse)[^@]{0,130}?(?<!\d)%d ?lbf?\W'%(h,q),t) or re.search(r'(?<!\d)%d hp.{0,110}(?<!\d)%d lb'%(h,q),t),(k,y,h,q)
            T.append([e,r[0]['k'],y,h,q,'w'+p,'Wikipedia']);n+=1
    json.dump(T,open(S+'tqfix.json','w'));print('wiki fills',n,'total',len(T))
