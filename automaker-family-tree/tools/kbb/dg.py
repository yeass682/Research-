import sys,re,fact,os
LIM=int(os.environ.get('LIM','235'))
KW=re.compile(r"stands for|meaning|means |named (?:after|for)|name (?:is|was|comes|refers)|refers? to|denot|known as|called|dubbed|nicknam|trim (?:level|line)|trims|editions?\b|package|platform|badge|acronym|abbreviat|derive|signif|marketed as|codenam|limited to|homage|standard on|all-wheel|four-wheel|suspension|battery|hybrid",re.I)
S1=re.compile(r"stands for|meaning|means |named (?:after|for)|name (?:is|was|comes|refers)|denot|acronym|abbreviat|signif|homage|known as|nicknam|limited to|dubbed|codenam|marketed as",re.I)
def dg(T,n=9,rx=None):
    t=fact.T('https://en.wikipedia.org/wiki/'+T)
    if not t: print('##',T,'NONE');return
    b=t.split('Edit links')[-1]
    b=re.split(r'\n#+ (?:References|Notes|Citations)',b)[0];ss=[]
    for l in b.split('\n'):
        l=re.sub(r'\s+',' ',l).strip()
        if len(l)<60 or l.startswith('#'): continue
        for s in re.split(r'(?<=[a-z)\d]\.) (?=[A-Z])',l):
            if 50<=len(s)<=420 and KW.search(s) and '↑' not in s and not re.search('Retrieved|concept car',s): ss.append(s)
    ss=list(dict.fromkeys(ss))
    sc=lambda s:3*bool(S1.search(s))+2*bool(re.search(r'trim|edition|package',s))+bool(rx and re.search(rx,s))*4
    top=sorted(range(len(ss)),key=lambda i:-sc(ss[i]))[:n]
    print('##',T)
    for i in sorted(top): print(' -',ss[i][:LIM])
if __name__=='__main__':
    n=int(sys.argv[1])
    for a in sys.argv[2:]: dg(a,n)
