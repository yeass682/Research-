import sys,re,json,importlib
sys.path.insert(0,'.')
from auto import *
import core,auto
OUTDIR='/tmp/claude-0/s/476234644542/scratchpad/v225/'
O6='/tmp/claude-0/s/476234644542/scratchpad/v230/'
SRCF='/home/user/Research-/automaker-family-tree/automaker-family-tree.html'
OUT=sys.argv[1] if len(sys.argv)>1 else O6+'built.html'
for m in ['g1','g2']: importlib.import_module(m)
auto.finish_trims()
import post;post.clean()
import subprocess
H=subprocess.run(['git','-C','/home/user/Research-','show','HEAD:automaker-family-tree/automaker-family-tree.html'],capture_output=True,check=True).stdout.decode()
J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
def once(a,b):
    global H
    assert H.count(a)==1,(H.count(a),a[:80]);H=H.replace(a,b)
TK,TX=json.load(open(O6+'x.json'))[:2]
import wrong;H,NW,_=wrong.fix(H);print('wrong-model trims removed',NW)
IX=json.load(open(O6+'other/ix.json'));PDF=[l.split() for l in open(O6+'pdfs/ix.txt')]
# ---- figure check: every KBB row's hp and lb-ft must be on the cited page ----
import os
P=OUTDIR+'pages/';bad=0
import g2;ROUND={(g2.AE,65):'65.5',(g2.BS,69):'68.6'}   # printed with a decimal
def page(u):
    m=re.match(r'https://www\.kbb\.com/([^/]+)/([^/]+)/(\d+)/specs/',u)
    if not m and '/wiki/' not in u:
        for n,q in PDF:
            if q==u: return open(O6+'pdfs/%s/d.txt'%n).read()
        if u in IX: return open(IX[u] if IX[u].startswith('/') else O6+'other/'+IX[u],encoding='utf8').read()
        print('ODD URL',u);return None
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
            if v and (r[7]['source'],v) in ROUND: assert ROUND[r[7]['source'],v] in t;continue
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
pre="/* v230: engine cards and companies for the new vehicles */\n"
if core.GROUPS: pre+="for(const g of %s){G.push(g);GI[g.id]=g;}\n"%J(core.GROUPS)
pre+="for(const [g,e] of %s) G.find(x=>x.id===g).e.push(e);\n"%J([[g,e] for g,e in core.ENG])
pre+="for(const [i,b] of %s){const g=G.find(x=>x.id===i);if(!g.br.includes(b))g.br.push(b);}\n"%J(core.BRANDS)
once("const ENG=[]; const EI={};",pre+"const ENG=[]; const EI={};")
nv=len(core.VEHS);nr=sum(map(len,core.ROWS.values()));nt=sum(map(len,core.TRIMS.values()));ng=sum(map(len,core.TERMS.values()))
b=["/* ---- Batch 230 (v230): %d vehicles added or deepened from KBB spec pages and Wikipedia. ---- */"%len(set(core.VEHS)|set(sys.modules["deep"].SEENDEEP))]
b.append("Object.assign(B82SRC,%s);"%J(core.SRC))
for e,rs in core.ROWS.items(): b.append("addRows(%s,'',%s);"%(J(e),J(rs)))
once("const NOW=2026;\nconst PW=[];","\n".join(b)+"\nconst NOW=2026;\nconst PW=[];")
c=["/* v230: about, trims, terms, year notes, disagreements */"]
c.append("(function(T){for(const k in T){const a=TRIM_INFO[k]||(TRIM_INFO[k]=[]);for(const t of T[k]) if(!a.some(x=>x.t===t.t)) a.push(t);}})(%s);"%J(core.TRIMS))
c.append("(function(T){for(const k in T){const a=GLOSSARY[k]||(GLOSSARY[k]=[]);for(const t of T[k]) if(!a.some(x=>x.t===t.t)) a.push(t);}})(%s);"%J(core.TERMS))
c.append("(function(A){for(const k in A) if(!VEH_ABOUT[k]) VEH_ABOUT[k]=A[k];})(%s);"%J(core.ABOUT))
c.append("(function(Y){window.YEAR_NOTES=window.YEAR_NOTES||{};for(const k in Y)window.YEAR_NOTES[k]=(window.YEAR_NOTES[k]||[]).concat(Y[k]);})(%s);"%J({k:[list(x) for x in v] for k,v in core.NOTES.items()}))
c.append("Object.assign(DIFFER,%s);"%J(core.DIFF))
once("\nfunction aboutHTML","\n"+"\n".join(c)+"\nfunction aboutHTML")
if core.NOTSOLD:
    m=re.search(r"\n/\* v225 \*/ Object\.assign\(LINEUP_NOT_SOLD",H);assert m
    H=H[:m.start()]+"\n/* v230 */ Object.assign(LINEUP_NOT_SOLD,%s);"%J(core.NOTSOLD)+H[m.start():]
TEF=O6+'trim_eng.json'
AL={'|'.join(str(x) for x in k):v for k,v in json.load(open(O6+'also_const.json'))} if os.path.exists(O6+'also_const.json') else {}
once("\nfunction aboutHTML","\n// v230: more trims whose engine a source states\n(function(T){for(const k in T)TRIM_ENG[k]=(TRIM_ENG[k]||[]).concat(T[k]);})(%s);\n"%J(json.load(open(TEF)) if os.path.exists(TEF) else {})+"function aboutHTML")
i=H.index('\nconst ALSO={');j=H.index('\nfunction alsoHTML(r)');e=H.index('\n',H.index(' return `<br><span class="also-src">',j))
H=H[:i]+"""
const ALSO=%s;
const alsoU=c=>c[0]==='k'?'https://www.kbb.com/'+c.slice(1).split('@')[0]+'/'+c.split('@')[1]+'/specs/':c[0]==='w'?'https://en.wikipedia.org/wiki/'+c.slice(1):c.slice(1);
const hostOf=u=>(u||'').split('/')[2]||'';
const alsoOf=r=>{const a=ALSO[[r.eid,r.key,r.y1,r.y2,r.hp,r.tq].join('|')];return a&&hostOf(r.source)!==hostOf(alsoU(a[0]))?a:null;}; // never the same site twice
function alsoHTML(r){const a=alsoOf(r),q=r.tqs,c=q?q[0]:a&&a[0];if(!c)return '';const n=(q?q[1]:a[2])||(c[0]==='k'?'KBB':'Wikipedia');
 return `<br><span class="also-src"><a class="src" target="_blank" rel="noopener" href="${esc(alsoU(c))}">Second source: ${esc(n)}</a> prints the same ${q?'horsepower and supplies the torque':'figure'+(a[1]?' for '+esc(a[1]):'')}</span>`;}"""%J(AL)+H[e:]
TQ=json.load(open(O6+'tqfix.json'))
once("\nconst NOW=2026;\nconst PW=[];","\n// v230: torque from a page that prints the same horsepower: engine|vehicle|first year|hp -> [lb-ft, source, site]\nconst TQFIX=%s;\nconst NOW=2026;\nconst PW=[];"%J({'|'.join(map(str,x[:4])):x[4:] for x in TQ}))
once("r=>{const x=" if False else "const x=r[7]||{};PW.push({eid,","const x=r[7]||{},tf=r[4]?0:TQFIX[eid+'|'+gid+'|'+b+'|'+m+'|'+r[1]+'|'+r[3]];PW.push({tqs:tf?tf.slice(1):null,eid,")
once("hp:r[3],tq:r[4],t:r[5]","hp:r[3],tq:r[4]||(tf?tf[0]:r[4]),t:r[5]")
# year notes that said no output was known
for a,b in [("The 240 cu in six became an option in 1965. The article prints no output for it.","The 240 cu in six became an option in 1965."),(YN69:=re.search(r'The second generation went on sale in January 1968 as a 1969 model\.[^"]*',H)[0],"The second generation went on sale in January 1968 as a 1969 model. Its engines were the 240 and 300 cu in sixes and the 302 V8. No source was found for the output of the 300 six.")]: print(a);once(a,b)
H=H.replace('"DIFFER: ','"Sources differ: ').replace('). DIFFER: ','). Sources differ: ').replace('. DIFFER: ','. Sources differ: ')
sys.path.insert(0,O6);from patch import patch;patch(once)
if os.path.exists(O6+'layer.html'):
    layer=open(O6+'layer.html',encoding='utf8').read()
    i=H.rindex('</body>');H=H[:i]+layer.rstrip()+"\n"+H[i:]
open(OUT,'w',encoding='utf8').write(H)
json.dump({'v':nv,'r':nr,'t':nt,'g':ng},open(O6+'counts.json','w'))
print(nv,'vehicles',nr,'rows',nt,'trims',ng,'terms',len(core.SRC),'sources',len(core.DIFF),'differ',sum(map(len,core.NOTES.values())),'notes',len(H))
