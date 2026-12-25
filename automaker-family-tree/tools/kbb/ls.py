import sys,re,fact
# ls.py Title regex [ctx] : lines matching, with heading
t=fact.T('https://en.wikipedia.org/wiki/'+sys.argv[1]);H='';rx=re.compile(sys.argv[2]);w=int(sys.argv[3]) if len(sys.argv)>3 else 700;seen=set();ph=None
for l in t.split('\n'):
    l=re.sub(r'\s+',' ',l).strip()
    if re.match(r'#+ ',l): H=l;continue
    if rx.search(l) and l not in seen:
        seen.add(l)
        if H!=ph: print('\n'+H);ph=H
        print('  ',l[:w])
