import sys,re,od
for u in sorted([u for u in od.IX if re.search(r'/19\d\d-',u) and re.search(sys.argv[1],u.split('/')[-2])],key=lambda u:(u.split('/')[-2][5:],u.split('/')[-2])):
    t=od.text(u).replace('\\','').replace('\xa0',' ');t=re.sub(r'!?\[([^\]]*)\]\([^)]*\)',r'\1',t);t=re.sub(r'\*|_','',t);t=t[:t.find('Displacement')]
    print('##',u.split('/')[-2].replace('-fact-sheet',''));seen=set()
    for p in t.split('\n'):
        p=p.strip()
        m=re.match(r'^(?:Buick |Cadillac |Dodge |Plymouth |Mercury |Lincoln |Packard )?((?:SERIES|Series)? ?[A-Z0-9][\w\s/&.’“”"-]{2,45}?) ?(?:\([^)]*\))? ?[–:.-]+ +(.{70,})',p)
        if m and not re.search(sys.argv[3] if len(sys.argv)>3 else 'zzz',p[:60]) and m[1] not in seen and not re.search('NOTE|Click|HERE|Model year|Springs|Clutch|Engine|Transm|Brake|Power|Axle',m[1]):
            seen.add(m[1]);print('  ',m[1],'::',m[2][:int(sys.argv[2])])
