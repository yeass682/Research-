"""verbatim-only Wikipedia text: every fetched part up to its cut mark, in page order"""
import re,sys
P='/tmp/claude-0/s/476234644542/scratchpad/v225/pages/en.wikipedia.org_wiki_%s.txt'
def body(t):
    s=open(P%t,errors='replace').read();parts={}
    for p in re.split(r'(?=Fetched https?://)',s):
        if 'fetched-web-content' not in p: continue
        m=re.search(r'from character ([\d,]+)',p[:700]);a=int(m[1].replace(',','')) if m else 0
        x=p.split('<fetched-web-content>',1)[1];c=x.find('[The verbatim page text stops here')
        x=x[:c] if c>0 else x.split('</fetched-web-content>')[0]
        if len(x)>len(parts.get(a,'')): parts[a]=x
    out='';end=0
    for a in sorted(parts):
        x=parts[a]
        if a<end: x=x[end-a:]   # overlap
        out+=x;end=max(end,a+len(parts[a]))
    s=re.sub(r'\]\((?:[^()\\]|\\.|\([^()]*\))*\)',']',out)
    s=re.sub(r'!\[[^\]]*\]','',s);s=re.sub(r'\\?\[\\?\[[^\]]*\]\\?\]?','',s);s=re.sub(r'[\[\]\\]','',s)
    L=[re.sub(r'\s*\((?:[\d,.]+ (?:kW|PS|N⋅m|kg⋅m)[;,]? ?)+\)','',l).strip() for l in s.split('\n')]
    L=[re.sub('[\u00a0\u202f\u2009]',' ',l) for l in L]
    b=next((i for i,l in enumerate(L) if i>20 and re.match(r'^(#+ )?References$',l)),len(L))
    return [l for l in L[:b] if l and l!='edit' and not l.startswith('---')]
if __name__=='__main__':
    r=sys.argv[2] if len(sys.argv)>2 else '.';w=int(sys.argv[3]) if len(sys.argv)>3 else 400
    for i,l in enumerate(body(sys.argv[1])):
        if re.search(r,l): print(i,l[:w])
