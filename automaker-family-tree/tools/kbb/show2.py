import od,re,sys
for u in sorted([u for u,n in od.IX.items() if n[0]=='p' and re.search(sys.argv[1],u) and re.search(r'/19\d\d-',u)],key=lambda u:u.split('/')[-2]):
    print('##',u.split('/')[-2])
    for b in od.blocks(u):
        t=re.sub(r'\*|_|Overhead [Vv]alves?\.?|Cast [Ii]ron [Bb]lock\.?|(Five|Seven|Four) main bearings\.?|!?\[[^\]]*\]\([^)]*\)','',b['title']);t=re.sub(r'\s+',' ',t).strip()[-170:]
        ex=re.sub(r'\*|_','',(re.search(r'(Standard|Optional|Fitted|Avail|Used)[^\n]*',b['raw']) or [''])[0])[:110]
        print(' %g %s %s | %s | %s%s%s'%(b['d'],'/'.join(str(int(h[0])) for h in b['H']),'/'.join(str(int(h[0])) for h in b['Q']),t,b['carb'][:32],' ## '+ex if ex else '',' >> '+b['note'][:140] if b['note'] else ''))
