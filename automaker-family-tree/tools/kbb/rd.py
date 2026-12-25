import wv,re,sys
def go(t,a=0,b=9999,w=1000):
    B=wv.body(t);print('##',t);hd=''
    for i,l in enumerate(B[a:b],a):
        if l.startswith('#'): hd=l
        if re.search(r'\d[ -]?(b?hp|horsepower)\b|horsepower',l):
            l=re.sub(r' \((?=[^)]*\b(kW|PS|N⋅m|L|km/h|mm|cc)\b)[^)]*\)','',l)
            s=re.split(r'(?<=[.;]) (?=[A-Z])',l);k=[j for j,x in enumerate(s) if re.search(r'hp\b|horsepower',x)]
            kk=sorted({z for j in k for z in(j-1,j) if z>=0});print(i,hd.strip('# ')[:40],'>',' '.join(s[z] for z in kk)[:w])
if __name__=='__main__':
    for x in sys.argv[1:]:
        p=x.split(':');go(p[0],int(p[1]) if len(p)>1 else 0,int(p[2]) if len(p)>2 else 9999)
