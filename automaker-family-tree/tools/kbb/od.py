"""Over-Drive Magazine fact sheets: one record per engine block (title, displacement, hp, lb-ft)"""
import re,json
O='/tmp/claude-0/s/476234644542/scratchpad/v231/other/'
IX=json.load(open(O+'ix.json'))
def text(u):
    t=open(O+IX[u],encoding='utf8').read()
    # drop any model-written summary WebFetch appends after a cut
    return t
NUM=re.compile(r'(\d[\d,]*(?:\.\d+)?)(?: ?\([^)\d]*\))? ?(?:HP|hp|bhp|BHP)? ?(?:lb\S*|ft\S*|foot\S*)? ?(?:lbs?\.?|pounds)? ?(SAE Net|SAE Gross|[Nn]et|[Gg]ross)? ?(?:@|\$|\bat\b) ?([\d,]+(?:[-–][\d,]+)?)')
def blocks(u):
    t=re.sub(r'[\u00a0\u2000-\u200b\u202f\u3000]',' ',text(u).replace('\\','').replace('**','').replace('__',''));out=[];t=re.sub(r' {2,}',' ',t)
    t=re.sub(r'Displacement: *(\d)\s*\n+\s*(\d\d)',r'Displacement: \1\2',t)
    ps=[m.start() for m in re.finditer(r'Displacement ?:',t)]
    for i,p in enumerate(ps):
        end=min(ps[i+1] if i+1<len(ps) else p+1600,p+1600);b=t[p:end]
        q=[m.start() for m in re.finditer(r'\n *\n',b)];b=b[:q[0]] if q and 'Torque' in b[:q[0]] else b   # the next engine's title starts after a blank line
        nt=re.match(r'\s*(?:\n\s*)*((?:NOTE|Note)[^\n]+)',t[p+len(b):p+len(b)+600]) 
        head=[l.strip() for l in t[max(0,p-420):p].split('\n') if l.strip()];title=' '.join(head[-1:])[-260:] if head else ''
        d=re.match(r'Displacement ?: *([\d.]+)',b)
        H=[];Q=[]
        for l in b.split('\n'):
            m=re.match(r' *(?:Gross |Net |SAE |Max\w* )*(Horse ?power|HP|Torque)[^:]*:(.*)',l)
            if m: (Q if m[1]=='Torque' else H).extend((float(x[1].replace(',','')),x[3],x[2] or '') for x in NUM.finditer(m[2]))
        carb=re.search(r'Carburet\w*[^:\n]*: *([^\n]+)',b)
        out.append({'d':float(d[1]) if d else 0,'title':title,'H':H,'Q':Q,'carb':carb[1][:90] if carb else '','raw':b,'note':nt[1] if nt else ''})
    return out
if __name__=='__main__':
    bad=0
    for u in IX:
        if 'over-drive' not in u: continue
        y=re.search(r'/(\d{4})-[a-z]',u);print('##',y and y[1],u.split('/')[-2])
        for b in blocks(u):
            ok=len(b['H'])==len(b['Q'])>0
            print('  ' if ok else ' !',b['d'],b['H'],b['Q'],b['title'][-95:].replace('\n',' '),'|',b['carb'][:40])
