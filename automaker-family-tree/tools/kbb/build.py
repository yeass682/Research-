import sys,re,json,importlib
sys.path.insert(0,'.')
from auto import *
import core,auto
OUTDIR='/tmp/claude-0/s/476234644542/scratchpad/v225/'
O6='/tmp/claude-0/s/476234644542/scratchpad/v229/'
SRCF='/home/user/Research-/automaker-family-tree/automaker-family-tree.html'
OUT=sys.argv[1] if len(sys.argv)>1 else O6+'built.html'
for m in ['f1','f2','f3','f4','f5']: importlib.import_module(m)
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
        import fact;return fact.T(u)
    return open(f,encoding='utf8').read() if os.path.exists(f) else None
for e,rs in core.ROWS.items():
    for r in rs:
        t=page(r[7]['source'])
        if t is None: print('NOPAGE',e,r[0],r[1],r[7]['source']);bad+=1;continue
        t=t.replace(',','')
        for v in (r[3],r[4]):
            if 'Converted from the printed' in r[7]['note']: continue  # figs.py verifies the arithmetic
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
pre="/* v229: engine cards and companies for the new vehicles */\n"
if core.GROUPS: pre+="for(const g of %s){G.push(g);GI[g.id]=g;}\n"%J(core.GROUPS)
pre+="for(const [g,e] of %s) G.find(x=>x.id===g).e.push(e);\n"%J([[g,e] for g,e in core.ENG])
pre+="for(const [i,b] of %s){const g=G.find(x=>x.id===i);if(!g.br.includes(b))g.br.push(b);}\n"%J(core.BRANDS)
once("const ENG=[]; const EI={};",pre+"const ENG=[]; const EI={};")
nv=len(core.VEHS);nr=sum(map(len,core.ROWS.values()));nt=sum(map(len,core.TRIMS.values()));ng=sum(map(len,core.TERMS.values()))
b=["/* ---- Batch 229 (v229): %d vehicles added or deepened from KBB spec pages and Wikipedia. ---- */"%len(set(core.VEHS)|set(sys.modules["deep"].SEENDEEP))]
b.append("Object.assign(B82SRC,%s);"%J(core.SRC))
for e,rs in core.ROWS.items(): b.append("addRows(%s,'',%s);"%(J(e),J(rs)))
once("const NOW=2026;\nconst PW=[];","\n".join(b)+"\nconst NOW=2026;\nconst PW=[];")
c=["/* v229: about, trims, terms, year notes, disagreements */"]
c.append("(function(T){for(const k in T){const a=TRIM_INFO[k]||(TRIM_INFO[k]=[]);for(const t of T[k]) if(!a.some(x=>x.t===t.t)) a.push(t);}})(%s);"%J(core.TRIMS))
c.append("(function(T){for(const k in T){const a=GLOSSARY[k]||(GLOSSARY[k]=[]);for(const t of T[k]) if(!a.some(x=>x.t===t.t)) a.push(t);}})(%s);"%J(core.TERMS))
c.append("(function(A){for(const k in A) if(!VEH_ABOUT[k]) VEH_ABOUT[k]=A[k];})(%s);"%J(core.ABOUT))
c.append("(function(Y){window.YEAR_NOTES=window.YEAR_NOTES||{};for(const k in Y)window.YEAR_NOTES[k]=(window.YEAR_NOTES[k]||[]).concat(Y[k]);})(%s);"%J({k:[list(x) for x in v] for k,v in core.NOTES.items()}))
c.append("Object.assign(DIFFER,%s);"%J(core.DIFF))
once("\nfunction aboutHTML","\n"+"\n".join(c)+"\nfunction aboutHTML")
if core.NOTSOLD:
    m=re.search(r"\n/\* v225 \*/ Object\.assign\(LINEUP_NOT_SOLD",H);assert m
    H=H[:m.start()]+"\n/* v229 */ Object.assign(LINEUP_NOT_SOLD,%s);"%J(core.NOTSOLD)+H[m.start():]
TEF=O6+'trim_eng.json'
AL={'|'.join(str(x) for x in k):v for k,v in json.load(open(O6+'also_const.json'))} if os.path.exists(O6+'also_const.json') else {}
OLD="The 1971 to 1996 vans with a hood are listed as trims, without ratings."
assert H.count(OLD)==2;H=H.replace(OLD,"Ratings for the vans with a hood start with 1992. No usable source was found for 1971 to 1991.")
once("\nfunction aboutHTML","\n// v229: more trims whose engine a source states\n(function(T){for(const k in T)TRIM_ENG[k]=(TRIM_ENG[k]||[]).concat(T[k]);})(%s);\n"%J(json.load(open(TEF)) if os.path.exists(TEF) else {})+"""// v229: ratings that a second, independent site prints too: engine|vehicle|years|hp|lb-ft -> [site page, model years read]
const ALSO=%s;
const alsoOf=r=>{const a=ALSO[[r.eid,r.key,r.y1,r.y2,r.hp,r.tq].join('|')];return a&&!(r.source||'').includes(a[0][0]==='k'?'kbb.com':'wikipedia.org')?a:null;}; // never the same site twice
function alsoHTML(r){const a=alsoOf(r);if(!a)return '';const k=a[0][0]==='k',u=k?'https://www.kbb.com/'+a[0].slice(1).split('@')[0]+'/'+a[0].split('@')[1]+'/specs/':'https://en.wikipedia.org/wiki/'+a[0].slice(1);
 return `<br><span class="also-src"><a class="src" target="_blank" rel="noopener" href="${esc(u)}">Second source: ${k?'KBB':'Wikipedia'}</a> prints the same figure${k&&a[1]?' for '+esc(a[1]):''}</span>`;}
function aboutHTML"""%J(AL))
H=H.replace('"DIFFER: ','"Sources differ: ').replace('). DIFFER: ','). Sources differ: ').replace('. DIFFER: ','. Sources differ: ')
sys.path.insert(0,O6);from patch import patch;patch(once)
if os.path.exists(O6+'layer.html'):
    layer=open(O6+'layer.html',encoding='utf8').read()
    i=H.rindex('</body>');H=H[:i]+layer.rstrip()+"\n"+H[i:]
open(OUT,'w',encoding='utf8').write(H)
json.dump({'v':nv,'r':nr,'t':nt,'g':ng},open(O6+'counts.json','w'))
print(nv,'vehicles',nr,'rows',nt,'trims',ng,'terms',len(core.SRC),'sources',len(core.DIFF),'differ',sum(map(len,core.NOTES.values())),'notes',len(H))
