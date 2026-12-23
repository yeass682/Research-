import sys,re,json,importlib
sys.path.insert(0,'.')
from auto import *
import core,auto
OUTDIR='/tmp/claude-0/s/476234644542/scratchpad/v225/'
O6='/tmp/claude-0/s/476234644542/scratchpad/v227/'
SRCF='/home/user/Research-/automaker-family-tree/automaker-family-tree.html'
OUT=sys.argv[1] if len(sys.argv)>1 else O6+'built.html'
for m in ['e1','e2','e3','e4','e5']: importlib.import_module(m)
e5=sys.modules['e5']
auto.finish_trims()
import subprocess
H=subprocess.run(['git','-C','/home/user/Research-','show','HEAD:automaker-family-tree/automaker-family-tree.html'],capture_output=True,check=True).stdout.decode()
J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
def once(a,b):
    global H
    assert H.count(a)==1,(H.count(a),a[:80]);H=H.replace(a,b)
TK,TX=json.load(open(O6+'x.json'))[:2]
# ---- figure check: every KBB row's hp and lb-ft must be on the cited page ----
import os
P=OUTDIR+'pages/';bad=0
def page(u):
    m=re.match(r'https://www\.kbb\.com/([^/]+)/([^/]+)/(\d+)/specs/',u)
    if not m and '/wiki/' not in u: print('ODD URL',u);return None
    if m: f=P+'kbb.com_%s_%s_%s_specs_.txt'%m.groups()
    else:
        t=u.split('/wiki/')[1];t=re.sub('[/%]','_',t);f=P+'en.wikipedia.org_wiki_%s.txt'%t
        fs=[g for g in {f,re.sub('[()]','_',f)} if os.path.exists(g)]
        return ''.join(open(g,encoding='utf8').read() for g in fs) if fs else None
    return open(f,encoding='utf8').read() if os.path.exists(f) else None
for e,rs in core.ROWS.items():
    for r in rs:
        t=page(r[7]['source'])
        if t is None: print('NOPAGE',e,r[0],r[1],r[7]['source']);bad+=1;continue
        t=t.replace(',','')
        for v in (r[3],r[4]):
            if v and not re.search(r'(?<!\d)%d(?!\d)'%v,t): print('FIG',e,r[0],r[1],v,r[7]['source']);bad+=1
for k,L in core.NOTES.items():
    for y1,y2,tx,sk in L:
        if tx.startswith('Towing'):
            t=(page(core.SRC[sk]) or '').replace(',','')
            for v in re.findall(r'(\d[\d,]+) lb',tx):
                if v.replace(',','') not in t: print('TOW',k,y1,v,core.SRC[sk]);bad+=1
print('figure problems',bad)
# ---- engine ids unique ----
known={re.sub(r'^\d+:','',l).split('=')[0] for l in open(O6+'engs.txt')}
for g,e in core.ENG: assert g+':'+e[0] not in known,(g,e[0])
new={}
for g,e in core.ENG: assert (g,e[0]) not in new;new[g,e[0]]=1
used={e for e in core.ROWS}
print('unused new engines',[g+':'+e for g,e in new if g+':'+e not in used])
pre="/* v227: engine cards and companies for the new vehicles */\n"
if core.GROUPS: pre+="for(const g of %s){G.push(g);GI[g.id]=g;}\n"%J(core.GROUPS)
pre+="for(const [g,e] of %s) G.find(x=>x.id===g).e.push(e);\n"%J([[g,e] for g,e in core.ENG])
pre+="for(const [i,b] of %s){const g=G.find(x=>x.id===i);if(!g.br.includes(b))g.br.push(b);}\n"%J(core.BRANDS)
once("const ENG=[]; const EI={};",pre+"const ENG=[]; const EI={};")
nv=len(core.VEHS);nr=sum(map(len,core.ROWS.values()));nt=sum(map(len,core.TRIMS.values()));ng=sum(map(len,core.TERMS.values()))
b=["/* ---- Batch 227 (v227): %d vehicles added or deepened from KBB spec pages and Wikipedia. ---- */"%len(set(core.VEHS)|set(sys.modules["deep"].SEENDEEP))]
b.append("Object.assign(B82SRC,%s);"%J(core.SRC))
for e,rs in core.ROWS.items(): b.append("addRows(%s,'',%s);"%(J(e),J(rs)))
once("const NOW=2026;\nconst PW=[];","\n".join(b)+"\nconst NOW=2026;\nconst PW=[];")
c=["/* v227: about, trims, terms, year notes, disagreements */"]
c.append("(function(T){for(const k in T){const a=TRIM_INFO[k]||(TRIM_INFO[k]=[]);for(const t of T[k]) if(!a.some(x=>x.t===t.t)) a.push(t);}})(%s);"%J(core.TRIMS))
c.append("(function(T){for(const k in T){const a=GLOSSARY[k]||(GLOSSARY[k]=[]);for(const t of T[k]) if(!a.some(x=>x.t===t.t)) a.push(t);}})(%s);"%J(core.TERMS))
c.append("(function(A){for(const k in A) if(!VEH_ABOUT[k]) VEH_ABOUT[k]=A[k];})(%s);"%J(core.ABOUT))
c.append("(function(Y){window.YEAR_NOTES=window.YEAR_NOTES||{};for(const k in Y)window.YEAR_NOTES[k]=(window.YEAR_NOTES[k]||[]).concat(Y[k]);})(%s);"%J({k:[list(x) for x in v] for k,v in core.NOTES.items()}))
c.append("Object.assign(DIFFER,%s);"%J(core.DIFF))
once("\nfunction aboutHTML","\n"+"\n".join(c)+"\nfunction aboutHTML")
if core.NOTSOLD:
    m=re.search(r"\n/\* v225 \*/ Object\.assign\(LINEUP_NOT_SOLD",H);assert m
    H=H[:m.start()]+"\n/* v227 */ Object.assign(LINEUP_NOT_SOLD,%s);"%J(core.NOTSOLD)+H[m.start():]
once("\nfunction aboutHTML","\n/* v227: brand badges shared by every vehicle of a brand */\n(function(S){for(const k in VEH)for(const p in S)if(k.startsWith(p))GLOSSARY_SHARE[k]=[].concat(GLOSSARY_SHARE[k]||[],S[p].filter(x=>![].concat(GLOSSARY_SHARE[k]||[]).includes(x)));})(%s);\nfunction aboutHTML"%J(e5.BRAND))
sys.path.insert(0,O6);from patch import patch;patch(once)
if os.path.exists(O6+'layer.html'):
    layer=open(O6+'layer.html',encoding='utf8').read()
    i=H.rindex('</body>');H=H[:i]+layer.rstrip()+"\n"+H[i:]
open(OUT,'w',encoding='utf8').write(H)
json.dump({'v':nv,'r':nr,'t':nt,'g':ng},open(O6+'counts.json','w'))
print(nv,'vehicles',nr,'rows',nt,'trims',ng,'terms',len(core.SRC),'sources',len(core.DIFF),'differ',sum(map(len,core.NOTES.values())),'notes',len(H))
