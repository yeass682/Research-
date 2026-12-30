import sys,re,json,importlib
sys.path.insert(0,'.')
from auto import *
import core,auto
OUTDIR='/tmp/claude-0/s/476234644542/scratchpad/v225/'
O6='/tmp/claude-0/s/476234644542/scratchpad/v241/'
SRCF='/home/user/Research-/automaker-family-tree/automaker-family-tree.html'
OUT=sys.argv[1] if len(sys.argv)>1 else O6+'built.html'
for m in ['g1','g2','g3']: importlib.import_module(m)
auto.finish_trims()
import post;post.clean()
import subprocess
H=subprocess.run(['git','-C','/home/user/Research-','show','HEAD:automaker-family-tree/automaker-family-tree.html'],capture_output=True,check=True).stdout.decode()
# v232 numbered its sources s231_1... like v231 did, which sent v231's links to the wrong pages: give v232's own lines their own numbers
_L=H.split('\n');_m=[n for n,l in enumerate(_L) if '"s231_1":"https' in l]
if len(_m)==2:
    _r={}
    for n,l in enumerate(_L):
        if n!=_m[0] and re.search(r'"s231_\d+"',l): _r.setdefault(l[:12],[]).append(n)
    _t=[n for v in _r.values() for n in v if n!=_m[1]];assert len(_t)==6,_t
    for n in [_m[1]]+sorted(_t)[3:]: _L[n]=_L[n].replace('s231_','s232_')
    H='\n'.join(_L)
J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
def once(a,b):
    global H
    assert H.count(a)==1,(H.count(a),a[:80]);H=H.replace(a,b)
TK,TX=json.load(open(O6+'x.json'))[:2]
IX=json.load(open(O6+'other/ix.json'));PDF=[l.split() for l in open(O6+'pdfs/ix.txt')]
# ---- figure check: every KBB row's hp and lb-ft must be on the cited page ----
import os
P=OUTDIR+'pages/';bad=0
ROUND={}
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
            if v and any(int(float(d)+.5)==v and re.search(r'(?<![\d.])%s(?!\d)'%re.escape(d),t) for d in re.findall(r'\d+\.\d',(re.search(r'[Pp]rinted as .*',r[7]['note']) or [''])[0])): continue  # rounded from a printed decimal
            if v and not re.search(r'(?<!\d)%d(?!\d)'%v,t.replace('**','').replace('\u200b','')): print('FIG',e,r[0],r[1],v,r[7]['source']);bad+=1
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
pre="/* v241: engine cards and companies for the new vehicles */\n"
if core.GROUPS: pre+="for(const g of %s){G.push(g);GI[g.id]=g;}\n"%J(core.GROUPS)
pre+="for(const [g,e] of %s) G.find(x=>x.id===g).e.push(e);\n"%J([[g,e] for g,e in core.ENG])
pre+="for(const [i,b] of %s){const g=G.find(x=>x.id===i);if(!g.br.includes(b))g.br.push(b);}\n"%J(core.BRANDS)
once("const ENG=[]; const EI={};",pre+"const ENG=[]; const EI={};")
nv=len(core.VEHS);nr=sum(map(len,core.ROWS.values()));nt=sum(map(len,core.TRIMS.values()));ng=sum(map(len,core.TERMS.values()))
b=["/* ---- Batch 238 (v241): %d vehicles added or deepened from KBB spec pages and Wikipedia. ---- */"%len(set(core.VEHS)|set(sys.modules["deep"].SEENDEEP))]
assert not [k for k in core.SRC if '"%s":'%k in H],"source ids already used"
b.append("Object.assign(B82SRC,%s);"%J(core.SRC))
for e,rs in core.ROWS.items(): b.append("addRows(%s,'',%s);"%(J(e),J(rs)))
once("const NOW=2026;\nconst PW=[];","\n".join(b)+"\nconst NOW=2026;\nconst PW=[];")
c=["/* v241: about, trims, terms, year notes, disagreements */"]
c.append("(function(T){for(const k in T){const a=TRIM_INFO[k]||(TRIM_INFO[k]=[]);for(const t of T[k]) if(!a.some(x=>x.t===t.t)) a.push(t);}})(%s);"%J(core.TRIMS))
c.append("(function(T){for(const k in T){const a=GLOSSARY[k]||(GLOSSARY[k]=[]);for(const t of T[k]) if(!a.some(x=>x.t===t.t)) a.push(t);}})(%s);"%J(core.TERMS))
c.append("(function(A){for(const k in A) if(!VEH_ABOUT[k]) VEH_ABOUT[k]=A[k];})(%s);"%J(core.ABOUT))
c.append("(function(Y){window.YEAR_NOTES=window.YEAR_NOTES||{};for(const k in Y)window.YEAR_NOTES[k]=(window.YEAR_NOTES[k]||[]).concat(Y[k]);})(%s);"%J({k:[list(x) for x in v] for k,v in core.NOTES.items()}))
c.append("(function(D){for(const k in D)DIFFER[k]=DIFFER[k]&&DIFFER[k]!==D[k]?DIFFER[k]+' '+D[k]:D[k];})(%s);"%J(core.DIFF))
once("\nfunction aboutHTML","\n"+"\n".join(c)+"\nfunction aboutHTML")
if core.NOTSOLD:
    m=re.search(r"\n/\* v225 \*/ Object\.assign\(LINEUP_NOT_SOLD",H);assert m
    H=H[:m.start()]+"\n/* v241 */ Object.assign(LINEUP_NOT_SOLD,%s);"%J(core.NOTSOLD)+H[m.start():]
TEF=O6+'trim_eng.json'
AL=json.loads(re.search(r'\nconst ALSO=(\{.*\});\n',H)[1])
sys.path.insert(0,O6);import patch as _p,also2,g1;AL.update(also2.build(AL,core,g1,_p.RENAME));[AL.pop(k,None) for k in list(AL) if k in _p.RENAME or k in _p.DROPALSO]
once("\nfunction aboutHTML","\n// v241: more trims whose engine a source states\n(function(T){for(const k in T)TRIM_ENG[k]=(TRIM_ENG[k]||[]).concat(T[k]);})(%s);\n"%J(json.load(open(TEF)) if os.path.exists(TEF) else {})+"function aboutHTML")
i=H.index('\nconst ALSO={');j=H.index('\nfunction alsoHTML(r)');e=H.index('\n',H.index(' return `<br><span class="also-src">',j))
H=H[:i]+"""
const ALSO=%s;
const alsoU=c=>c[0]==='k'?'https://www.kbb.com/'+c.slice(1).split('@')[0]+'/'+c.split('@')[1]+'/specs/':c[0]==='w'?'https://en.wikipedia.org/wiki/'+c.slice(1):c.slice(1);
const hostOf=u=>(u||'').split('/')[2]||'';
const alsoOf=r=>{const a=ALSO[[r.eid,r.key,r.y1,r.y2,r.hp,r.tq].join('|')];return a&&hostOf(r.source)!==hostOf(alsoU(a[0]))?a:null;}; // never the same site twice
function alsoHTML(r){const a=alsoOf(r),q=r.tqs,c=q?q[0]:a&&a[0];if(!c)return '';const n=(q?q[1]:a[2])||(c[0]==='k'?'KBB':'Wikipedia');
 return `<br><span class="also-src"><a class="src" target="_blank" rel="noopener" href="${esc(alsoU(c))}">Second source: ${esc(n)}</a> prints the same ${q?'horsepower and supplies the torque':'figure'+(a[1]?' for '+esc(a[1]):'')}</span>`;}"""%J(AL)+H[e:]
import g1;TQ=g1.FIX
m=re.search(r"\nconst TQFIX=(\{.*?\});\n",H);assert m
OT=json.loads(m[1]);NT={'|'.join(map(str,x[:4])):x[4:] for x in TQ};print('torque fills',len(OT),'->',len({**OT,**NT}))
H=H[:m.start()]+"\nconst TQFIX=%s;\n"%J({k:v for k,v in {**OT,**NT}.items() if k not in g1.TQDEL})+H[m.end():]
H=H.replace('"DIFFER: ','"Sources differ: ').replace('). DIFFER: ','). Sources differ: ').replace('. DIFFER: ','. Sources differ: ')
sys.path.insert(0,O6);from patch import patch;patch(once)
if os.path.exists(O6+'layer.html'):
    layer=open(O6+'layer.html',encoding='utf8').read()
    i=H.rindex('</body>');H=H[:i]+layer.rstrip()+"\n"+H[i:]
# v241: notes that named Wikipedia although the rating links to another site
SITE={'thirdgen.org':'ThirdGen.org','teufert.net':'Teufert.net','cars101.com':'Cars101','hondanews.com':'Honda','carnut.com':'Carnut','topspeed.com':'TopSpeed','jegs.com':'JEGS','therangerstation.com':'The Ranger Station','fordification.info':'FORDification','automotive-fleet.com':'Automotive Fleet','fordservicecontent.com':'Ford\'s owner\'s guides','blueovaltrucks.com':'Blue Oval Trucks','drivingline.com':'DrivingLine','terryhowe.github.io':'Jeep Tech','hooniverse.com':'Hooniverse','cars.com':'Cars.com','carsales.com.au':'Carsales','thetruthaboutcars.com':'The Truth About Cars','trailer-bodybuilders.com':'Trailer/Body Builders','dieselhub.com':'Diesel Hub','itstillruns.com':'It Still Runs','conceptcarz.com':'ConceptCarz','theautochannel.com':'The Auto Channel','auto-data.net':'Auto-Data','truckinginfo.com':'Heavy Duty Trucking','xr793.com':"Xr793's Corner",'fordification.com':'FORDification','studebakerdriversclub.com':'Studebaker Drivers Club','content.fordpro.com':'Ford','pictures.dealer.com':'Ford','dieselworldmag.com':'Diesel World','kbb.com':'KBB','oldride.com':'OldRide','blog.consumerguide.com':'Consumer Guide','ford.ca':'Ford of Canada','mwsmag.com':'Modern WorkTruck Solutions','slashgear.com':'SlashGear','oldcarsweekly.com':'Old Cars Weekly','autorestorer.com':'Auto Restorer'}
_n=[0]
def _site(m):
    h=re.sub(r'^www\.','',m[2].split('/')[2]);h=SITE.get(h,h);_n[0]+=1
    return m[1]+m[2]+m[3]+h+("'" if h.endswith('s') else "'s")+' '+m[4]+' page:'
H=re.sub(r"""("source":")(https?://(?!en\.wikipedia)[^"]+)("[^{}]*?"note":"[^"]*?)Wikipedia's ([^":]*?) article:""",_site,H);print('notes with the wrong site name fixed',_n[0])
open(OUT,'w',encoding='utf8').write(H)
json.dump({'v':nv,'r':nr,'t':nt,'g':ng},open(O6+'counts.json','w'))
print(nv,'vehicles',nr,'rows',nt,'trims',ng,'terms',len(core.SRC),'sources',len(core.DIFF),'differ',sum(map(len,core.NOTES.values())),'notes',len(H))
