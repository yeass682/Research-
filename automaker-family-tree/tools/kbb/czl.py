import re,sys
def load():
    P={};cur=None
    for f in ['cz291.txt','c2.txt','c3.txt','c4.txt','c5.txt','c6.txt']:
        try:T=open(f).read().split('\n')
        except: continue
        for l in T:
            m=re.match(r'== (\S+) (\S+?)[ ]+(\d{4}) ([^|]*?) \|(.*)',l)
            if m:
                cur=m[2];P[cur]={'f':m[1],'y':int(m[3]),'t':m[4],'tr':m[5].split('|')[0].strip(),'e':[]};continue
            if l.startswith('   ') and cur:
                p=[x.strip() for x in l.split('|')]
                hp=re.match(r'([\d.]+)',p[1]);tq=re.match(r'([\d.]+)',p[2])
                P[cur]['e'].append((p[0],float(hp[1]) if hp else 0,float(tq[1]) if tq else 0,p[1],p[3],p[4]))
    return P
if __name__=='__main__':
    for k,v in load().items():
        print(k,v['y'],v['t'],'|',v['tr'][:60]);
        for i,e in enumerate(v['e']): 
            b=re.search(r'(\d)-?(?: |-)?(?:barrel|bbl)',e[4],re.I)
            print('  %d) %s %g/%g %s'%(i,e[0].rstrip('0').rstrip('.'),e[1],e[2],(b[1]+'bbl' if b else e[4][:28])))
