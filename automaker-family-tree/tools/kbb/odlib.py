import re
OD="Over-Drive Magazine's %d %s fact sheet"
W_={1:'one-barrel',2:'two-barrel',4:'four-barrel'}
def barrels(e):
    c=re.sub(r'\*|\\|_|\s+',' ',(e['carb'] or ''));s=c+' '+e['title'][:60]
    if re.search(r'inject',s,re.I): return 'fuel injection'
    f,r,m=(re.search(p,c,re.I) for p in(r'front',r'rear\b',r'center|middle|centre'))
    four=re.search(r'\b(four|4)[ -]*(barrel|bbl)|AFB|WCFB|4 ?GC|4 ?MV|4 ?MC|AVS|Quadra',s,re.I)
    if (m and f) or re.search(r'\b(three|3) (?:\w+ )?(two|2)[ -]*barrel',s,re.I): return 'three two-barrels'
    if (f and r and four) or re.search(r'\b(two|dual) (?:\w+ ){0,2}(four|4)[ -]*barrel|^\W*2 (?:\w+ )?4[ -]*barrel',s,re.I): return 'two four-barrels'
    if re.search(r'\bTwo Carter one-barrel',c): return 'two one-barrels'
    if e['d']==320: return ''  # heading and specification disagree
    k=re.search(r'\b(four|4|two|2|one|1|single)[ -]*(barrel|bbl)',s,re.I)
    if k: return W_[{'four':4,'4':4,'two':2,'2':2,'one':1,'1':1,'single':1}[k[1].lower()]]
    return 'four-barrel' if four else 'two-barrel' if re.search(r'\b2 ?G|BBD',c) else 'one-barrel' if 'BBS' in c else ''
