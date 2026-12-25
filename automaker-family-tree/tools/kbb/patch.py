# page-code patches for v238 (applied by build.py): settled disagreements, wrong-year rows, orphan notes
import json
V='/tmp/claude-0/s/476234644542/scratchpad/v238/'
W9='https://en.wikipedia.org/wiki/Ford_F-Series_(ninth_generation)'
W8='https://en.wikipedia.org/wiki/Ford_F-Series_(eighth_generation)'
F='ford|Ford|F-150';w='ford:windsor302'
# [key, engine, first year, hp, part of the label ('' = any), changes or null (drop)]
ROWEDIT=[
 [F,w,1987,185,'',{'y2':1991,'note':"Checked December 2026 (v227, v238). Wikipedia's Ford F-Series (eighth generation) article: 185 hp / 270 lb-ft for 1987 to 1991."}],
 [F,w,1990,185,'5.0L pushrod V8',None],
 [F,w,1991,205,'5.0L pushrod V8',None],
 [F,w,1992,205,'Custom',{'y2':1992,'hp':185,'tq':270,'t':'Custom / XL / XLT / Nite · 5.0L V8','note':"Corrected December 2026 (v238). Wikipedia's ninth-generation table and KBB's 1992 page both give 185 hp / 270 lb-ft. The Nite package was V8 only and came in black."}],
 [F,w,1993,205,'XL',{'y1':1994,'note':"Corrected December 2026 (v238). Wikipedia's ninth-generation table starts the 205 hp / 275 lb-ft rating with 1994 and gives 195 hp with the automatic. The Eddie Bauer trim is 1995 and 1996 only."}],
 ['gm|Chevrolet|Trax','gm:cruze14mpi',2016,138,'',{'y2':2021}],
 ['toyota|Toyota|Corolla','toyota:2zz',2005,170,'',{'y2':2005}],
 ['gm|Chevrolet|Chevelle','gm:ls5c3',1972,270,'',{'tq':390,'note':"Corrected December 2026 (v238). Over-Drive Magazine's 1972 sheet prints 270 hp / 390 lb-ft, both net. Wikipedia's engine article prints 468 lb-ft beside the 270 net hp, which matches the gross torque of earlier years."}],
 ['stellantis|Dodge|C Series','stellantis:polya',1959,200,'',None],
 ['stellantis|Jeep|CJ','stellantis:amcv8',1976,125,'',{'y1':1980,'note':"Checked December 2026 (v238). Wikipedia's Jeep CJ article gives 125 hp / 218 lb-ft without dates. Jeep Tech's CJ page dates 125 hp to 1980 and 1981, after 150 hp to 1978 and 130 hp in 1979."}],
]
GONE=['ford:windsor302|F-150|1991|205','ford:windsor302|F-150|1992|205','gm:cruze14mpi|Trax|2016|138','toyota:2zz|Corolla|2005|170','gm:ls5c3|Chevelle|1972|270','stellantis:polya|C Series|1959|200','stellantis:amcv8|CJ|1976|125',
 'stellantis:pent|Grand Caravan|2008|251','stellantis:pent|Grand Caravan|2001|180','stellantis:pt47|Dakota|2005|260','gm:ld8|Seville|2000|275']
ADD={'stellantis:polya|C Series|1959|205':"ConceptCarz lists the 1959 318 V8 at 205 hp and 290 lb-ft for the D100. Wikipedia gives 200 hp."}
def patch(once):
    J=lambda x:json.dumps(x,ensure_ascii=False).replace('</','<\\/')
    S={k:v for k,v in json.load(open(V+'settled.json')).items() if k not in GONE}
    kill=[k for k,v in S.items() if v[0]=='X']+GONE
    S={k:v for k,v in S.items() if v[0]!='X'}
    once('const PW_INDEX=new Map(PW.map((row,index)=>[row,index]));',
     '// v238: rows whose years or torque did not match their own sources\n'
     'const ROWEDIT='+J(ROWEDIT)+';ROWEDIT.forEach(([k,e,y,h,t,c])=>{const L=PW.filter(r=>r.key===k&&r.eid===e&&r.y1===y&&r.hp===h&&(!t||(r.t||"").includes(t)));if(L.length!==1){console.error("row edit",k,e,y,h,L.length);return;}if(c)Object.assign(L[0],c);else PW.splice(PW.indexOf(L[0]),1);});\n'
     '// v238: ratings whose own text says gross, DIN or nothing at all were labelled SAE net\n'
     'const BASISFIXED=[];PW.forEach(r=>{if(r.y1>1971||!/^SAE net/.test(r.basis||""))return;const t=r.t||"",n=r.note||"";let b="";if(/\\(SAE gross|hp SAE gross \\//.test(t)||/gross/i.test(t)&&!/net/i.test(t))b="SAE gross";else if(r.y1<=1970&&/gross[- ](era )?rating/i.test(n))b="SAE gross";else if(/PS DIN/.test(t))b="DIN (metric horsepower converted to hp)";else if(/Cobra 427|Big Twin|Indian\\|Scout/.test(r.key))b="Basis not stated in the source";if(b){r.basis=b;BASISFIXED.push(r);}});\n'
     'const PW_INDEX=new Map(PW.map((row,index)=>[row,index]));')
    once('function diff(r){for(const [k,v] of Object.entries(DIFFER)){',
     '// v238: notes that evidence has closed (S) and plain explanations (N) no longer count as disagreements\n'
     'const SETTLED={};function settledOf(r){return noteIn(SETTLED,r)||null;}\n'
     'function diff(r){return noteIn(DIFFER,r)||"";}\nfunction noteIn(M,r){for(const [k,v] of Object.entries(M)){')
    once('${d?`<small class="difn">${esc(d)}</small>`:""}<i class="f-${r.f}"','${d?`<small class="difn">${esc(d)}</small>`:""}${settledHTML(r)}<i class="f-${r.f}"')
    once('function HASPW(eid){','function settledHTML(r){const s=settledOf(r);return s?`<details class="setn"><summary>${s[0]==="S"?"Why this figure":"Worth knowing"}</summary><p>${esc(s[1])}</p></details>`:"";}\nfunction HASPW(eid){')
    once('function aboutHTML(v){const a=VEH_ABOUT[vkey(v)];',
     '/* v238: settled and explained notes (runs after every DIFFER block) */ Object.assign(SETTLED,'+J(S)+');Object.keys(SETTLED).forEach(k=>delete DIFFER[k]);'+J(kill)+'.forEach(k=>delete DIFFER[k]);Object.assign(DIFFER,'+J(ADD)+');\n'
     'function aboutHTML(v){const a=VEH_ABOUT[vkey(v)];')
    once('model years<br>${a}–${b}','model years<span class="fs">, </span><br>${a}–${b}')
