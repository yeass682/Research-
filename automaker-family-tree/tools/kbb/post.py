# v233: tidy the trim names found on KBB pages, drop bed names and names the atlas already has
import re,json,core,deep
S='/tmp/claude-0/s/476234644542/scratchpad/v233/'
BT={k:[t for t in v] for k,v in json.load(open(S+'btrims.json')).items()}
SUBS=[(r'^All New ',''),(r' \(JK\)$',''),(r'"Sport"','Sport'),(r'^(2|4) Door ',''),(r'^Unlimited (4xe )?',r'\1'),(r'^4xe (\w.*) 4xe$',r'\1 4xe'),('TrailHawk','Trailhawk'),('Prem Lux Platinum','Premium Luxury Platinum'),('AT4-X','AT4X'),('SRT8 Superbee','SRT8 Super Bee'),(r'^All New ','')]
def nz(t):
    for a,b in SUBS: t=re.sub(a,b,t)
    return re.sub(r'\s+',' ',t).strip()
BED=re.compile(r'^((C3 )?(Short|Long) Bed|Super Charger|Denali 4D|Convertible|Coupe|Wagon|Hatchback|Unlimited|4xe)$')
low=lambda s:s.lower().replace('’',"'")
def clean():
    n=0;m=0
    for k,L in core.TRIMS.items():
        if k not in deep.SEENDEEP: continue
        have={low(t) for t in BT.get(k,[])};out=[]
        for t in L:
            q=nz(t['t']);
            if q!=t['t']: m+=1
            if BED.match(q) or low(q) in have: n+=1;continue
            t['t']=q;have.add(low(q));out.append(t)
        core.TRIMS[k]=out
    for k,L in core.NOTES.items():
        if k in deep.SEENDEEP:
            for x in L:
                x[2]=x[2].replace('Unlimited All New ','').replace('All New ','').replace('"Sport"','Sport').replace('TrailHawk','Trailhawk').replace('Unlimited 4xe X 4xe','X 4xe')
    for e,rs in core.ROWS.items():
        for r in rs:
            r[5]=r[5].replace('Short Bed / Long Bed','Extended Cab')
    for k in core.DIFF:
        if k.startswith('gm:lr4|Yukon') and '285' in core.DIFF[k]: core.DIFF[k]=re.sub(r"(; )?285 hp / 325 lb-ft for [\d, and]+","",core.DIFF[k]).replace('print ; ','print ');print('YUKON',core.DIFF[k])
    X=[(k,y,e,h,nz(t),s) for k,y,e,h,t,s in deep.LINK if nz(t)!=t];deep.LINK.extend(X)
    print('trims dropped as beds or known',n,'renamed',m,'extra link names',len(X))
