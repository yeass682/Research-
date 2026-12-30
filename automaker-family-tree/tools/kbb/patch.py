"""v241: rows split or corrected in place, notes that a source has now settled, tow charts and the tow chart's new filters"""
import json,sys
sys.path.insert(0,'/tmp/claude-0/s/476234644542/scratchpad/gen/v241')
import g1
RENAME={}
DROPALSO=[]
def src(u,site,hp,tq,basis='SAE gross',x=''): return {'source':u,'basis':basis,'coverage':'One year','note':"Checked December 2026 (v241). %s: %d hp / %d lb-ft.%s"%(site,hp,tq,' '+x if x else '')}
NET='SAE net (US market)'
S53=src(g1.B53,"Ford's 1953 truck brochure",106,194);S62={**src(g1.B62,"Ford's 1962 truck brochure",160,270,'Basis not stated in the source',"FORDification lists 135 hp for the same V8 as Ford's certified net figure."),'coverage':'Grouped era'}
E80=src(g1.E0,"Chevrolet's 1980 El Camino brochure",120,215,NET);E81=src(g1.E1,"Chevrolet's 1981 El Camino brochure",145,248,NET)
PRE="""/* v241: older rows split by year, corrected from Ford's and Chevrolet's own brochures, or replaced by the rows below */
{const is=(m,y,h)=>r=>r[0]===m&&r[1]===y&&(h===undefined||r[3]===h),to=(e,m,y,h,y2)=>fixRows(e,is(m,y,h),r=>{r[2]=y2;}),base=(e,m,y,h,b)=>fixRows(e,is(m,y,h),r=>{r[7]={...r[7],basis:b};});
 to('ford:mileage6','Ford|F-100',1954,115,1954);to('ford:yblock','Ford|F-100',1954,130,1954);
 fixRows('ford:flat8',is('Ford|F-100',1953,100),r=>{r[3]=106;r[4]=194;r[7]=%s;});
 fixRows('ford:yblock',is('Ford|F-100',1961,170),r=>{r[3]=160;r[4]=270;r[7]=%s;});
 for(const m of ['F-100','F-250','F-350']){const k='Ford|'+m;dropRows('ford:thrift6',is(k,1967,105));dropRows('ford:i6300',is(k,1967,170));
  to('ford:six240',k,1967,150,1971);to('ford:fetruck',k,1968,215,1971);to('ford:fetruck',k,1968,255,1971);
  for(const [e,y,h] of [['ford:six240',1967,150],['ford:fetruck',1968,215],['ford:fetruck',1968,255]])base(e,k,y,h,'SAE gross');
  if(m==='F-100')to('ford:windsor302',k,1969,205,1971);else dropRows('ford:windsor302',is(k,1969,205));}
 for(const m of ['F-100','F-250'])for(const [e,y,h] of [['ford:six240',1965,150],['ford:i6300',1965,170],['ford:fetruck',1964,208]])base(e,'Ford|'+m,y,h,'SAE gross');
 for(const m of ['F-250','F-350'])for(const h of [114,132])fixRows('ford:mileage6',is('Ford|'+m,1961,h),r=>{r[7]={...r[7],basis:'SAE net',note:(r[7].note||'')+" FORDification's 1961 and 1962 VIN guide lists the same figure as Ford's net horsepower."};});
 to('ford:windsor302','Ford|Bronco',1994,205,1994);
 fixRows('gm:sbc267',is('Chevrolet|El Camino',1980,125),r=>{r[3]=120;r[4]=215;r[5]='El Camino / Super Sport · 267 V8 · not sold in California';r[7]=%s;});
 fixRows('gm:sbc305c',is('Chevrolet|El Camino',1980,155),r=>{r[5]='El Camino · 305 V8 · not the California version';});
 fixRows('gm:sbc305c',is('Chevrolet|El Camino',1981,150),r=>{r[3]=145;r[4]=248;r[7]=%s;});}
"""%tuple(json.dumps(x,ensure_ascii=False) for x in(S53,S62,E80,E81))
DEL=['ford:yblock|F-100|1961|170','gm:sbc267|El Camino|1980|125','ford:mileage6|F-250|1961|114','ford:mileage6|F-250|1961|132','ford:mileage6|F-350|1961|114','ford:mileage6|F-350|1961|132']
SET={'ford:yblock|F-100|1961|160':['S',"Ford's 1962 brochure prints 160 hp / 270 lb-ft, and Auto-Data agrees. Wikipedia's 170 hp and ConceptCarz's 186 hp have no support from Ford. FORDification's 135 and 153 hp are net ratings of the same V8."],
 'ford:flat8|F-100|1953|106':['S',"Ford's 1953 brochure prints 106 hp / 194 lb-ft. Wikipedia gives 100 hp."],
 'gm:sbc267|El Camino|1980|120':['S',"Chevrolet's 1980 brochure prints 120 hp / 215 lb-ft. Wikipedia's articles give 125 hp for the El Camino and 115 hp for the Caprice and Malibu."],
 'gm:sbc305c|El Camino|1981|145':['S',"Chevrolet's 1981 brochure prints 145 hp / 248 lb-ft. Wikipedia gives 150 hp, which is the 1982 figure."],
 'ford:idi|F-250|1988|180':['S',"Ford's 1990 brochure prints 180 hp / 345 lb-ft, as Wikipedia's table does. The 365 lb-ft in the article's text has no support."],
 'ford:triton542v|E-Series|1999|255':['S',"Ford's 2000 towing guide prints 255 hp / 350 lb-ft for the E-Series, as KBB does. Wikipedia's 260 hp is the F-Series Super Duty figure."],
 'ford:triton542v|E-Series|2000|255':['S',"Ford's 2000 towing guide prints 255 hp / 350 lb-ft for the E-Series, as KBB does. Wikipedia's 260 hp is the F-Series Super Duty figure."]}
SET['ford:idi|F-350|1988|180']=SET['ford:idi|F-250|1988|180']
for m in('F-250','F-350'):
    SET['ford:mileage6|%s|1961|114'%m]=['S',"FORDification's 1961 and 1962 VIN guide lists 114 hp as Ford's net rating for the 223 six. The 135 and 137 hp quoted elsewhere are gross ratings of the same engine."]
    SET['ford:mileage6|%s|1961|132'%m]=['S',"FORDification's 1961 and 1962 VIN guide lists 132 hp as Ford's net rating for the 262 six. The 152 hp quoted by Auto-Data is the gross rating of the same engine."]
    for y in(2011,2014): SET['ford:triton68|%s Chassis Cab|%d|362'%({'F-250':'F-450','F-350':'F-550'}[m],y)]=['S',"Ford's guides for 2011 to 2016 all print 362 hp / 457 lb-ft. Ford's 2017 guide explains the later 288 hp / 424 lb-ft: the same V10, re-rated to new SAE test standards."]
for m in('F-100','F-250','F-350'):
    for e,y,h,l,n in(('ford:six240',1967,150,121,'240 six'),('ford:fetruck',1968,215,196,'360 V8'),('ford:fetruck',1968,255,201,'390 V8'),('ford:windsor302',1969,205,154,'302 V8')):
        if e=='ford:windsor302' and m!='F-100': DEL.append('%s|%s|%d|%d'%(e,m,y,h));continue
        SET['%s|%s|%d|%d'%(e,m,y,h)]=['S',"Two different years, not a dispute. Ford's 1970 sales book prints %d hp for the %s, and FORDification's VIN tables show it falling to %d hp for 1972."%(h,n,l)]
    DEL.append('ford:i6300|%s|1967|170'%m)
    SET['ford:i6300|%s|1968|165'%m]=['N',"Ford's own papers differ for 1968: Shop Tips magazine prints 170 hp / 283 lb-ft and the VIN tables give 165 hp. The 1970 sales book has 165 hp / 294 lb-ft."]
DEL=sorted(set(DEL)|set(SET))
NEW={'ford:yblock|%s|1961|170'%m:"Wikipedia, used here, lists 170 hp for the 292 V8. Ford's 1962 F-100 brochure prints 160 hp / 270 lb-ft, and Auto-Data agrees. FORDification's net figures are 135 hp for the medium-duty version and 153 hp for the heavy-duty one." for m in('F-250','F-350')}
for m in('F-250','F-350'): NEW['ford:idi|%s|1993|190'%m]="Horsepower agrees, but torque does not. Wikipedia, used here, prints 390 lb-ft. KBB prints 395 lb-ft, and Blue Oval Trucks prints both 395 and 388."
POST="""
/* v241: notes that a source has now settled, and rewritten ones */
%s.forEach(k=>delete DIFFER[k]);Object.assign(DIFFER,%s);Object.assign(SETTLED,%s);
"""%tuple(json.dumps(x,ensure_ascii=False) for x in(DEL,NEW,SET))
GENS=r"""
/* v241: generation lists written as "1973 to 1991" + one sentence now have the same three parts as the others, so the year view can say which generation a year belongs to */
Object.values(VEH_ABOUT).forEach(a=>(a.g||[]).forEach(x=>{if(x.length>2)return;
 x[0]=String(x[0]).replace(/^(\d{4}) to (\d{4})$/,(m,p,q)=>p+'–'+(p.slice(0,2)===q.slice(0,2)?q.slice(2):q)).replace(/^(\d{4}) on$/,'$1–now');
 const s=String(x[1]),m=s.match(/^(.{4,48}?)(?:; |\. (?=[A-Z])|, (?=(?:with|including|known|the|a|an|larger|much|flat-fender|from|diesel|sold|on)\b))(.+)$/);
 x[1]=(m?m[1]:s).replace(/\.$/,'');x[2]=m?m[2][0].toUpperCase()+m[2].slice(1):'';}));
"""
def patch(once):
    once("/* ---- Batch 238 (v241)",PRE+"/* ---- Batch 238 (v241)")
    A={'independents|Studebaker|Champ':"The 170 six got overhead valves for 1961, and V8s of 180 and 210 hp were offered from the start.",'gm|GMC|Jimmy':"The S-15 prefix was dropped for 1992, when GMC's full-size Jimmy became the Yukon. The full-size truck has its own page. (Wikipedia)"}
    once("\nfunction aboutHTML","\n/* v241 */\nfor(const [k,t] of Object.entries(%s))if(VEH_ABOUT[k])VEH_ABOUT[k].note=t;for(const k of ['ford|Ford|F-250','ford|Ford|F-350'])if(VEH_ABOUT[k])VEH_ABOUT[k].g.unshift(['1957–60','Third generation','With the smooth-sided Styleside bed.']);"%json.dumps(A,ensure_ascii=False)+POST+GENS+"function aboutHTML")
    once("'independents:dd212':'—'","'independents:dd212':'—',/* v241: diesels whose sources don't mention a turbocharger */'gm:lh6':'Naturally aspirated','mazda:bs2d':'Naturally aspirated','vw:rabbitd':'Naturally aspirated','vw:ihd301':'Naturally aspirated','ford:rangerdiesel':'Varies','toyota:ldiesel':'Varies','nissan:sd33':'Varies','mercedes:om606':'Varies','independents:dd159':'—','gm:oldsdiesel':'—','gm:luvd':'—','gm:isu18d':'—','stellantis:perk354':'—','stellantis:fuso243':'—','stellantis:perk192':'—','nissan:sddiesel':'—','tata:lr225d':'—'")
    # tow charts
    once('<script id="tow-config-ui">',open('/tmp/claude-0/s/476234644542/scratchpad/v241/tow.js',encoding='utf8').read()+'<script id="tow-config-ui">')
    # per-engine list: hitch and wheels
    once("const k=[r.c,r.b,r.d,r.x,r.w].join('|');if(!g.has(k))g.set(k,{c:r.c,b:r.b,d:r.d,x:r.x,w:r.w,t:[]});","const k=[r.c,r.b,r.d,r.x,r.w,r.h||''].join('|');if(!g.has(k))g.set(k,{c:r.c,b:r.b,d:r.d,x:r.x,w:r.w,h:r.h||'',t:[]});")
    once("const cfg=[g.c||'',g.b||'',g.d||''].filter(Boolean).join(' · ')+(g.x?' · chassis cab':'');","const cfg=[g.c||'',g.b||'',g.d||''].filter(Boolean).join(' · ')+(g.x?' · chassis cab':'')+(g.h?' · '+g.h.toLowerCase()+' hitch':'');")
    once("map((t,i)=>(i?'or ':'')+E(t)).join('<br>')","map((t,i)=>(i?'or ':'')+E(t.replace(/\\bSRW\\b/,'Single rear wheels').replace(/\\bDRW\\b/,'Dual rear wheels'))).join('<br>')")
    # the chart: hitch switch, rear wheels, bed, and a "More filters" fold
    once("const F=[['s','Source'],['e','Engine'],['c','Cab'],['d','Drive'],['m','Transmission'],['a','Axle ratio']];","const F=[['h','Hitch'],['s','Source'],['e','Engine'],['c','Cab'],['d','Drive'],['q','Rear wheels'],['b','Bed'],['a','Axle ratio'],['m','Transmission']];/* v241: hitch switch, rear wheels, bed */\n const HO=['Conventional','Fifth-wheel','Gooseneck'],full=t=>t.replace(/\\bSRW\\b/,'Single rear wheels').replace(/\\bDRW\\b/,'Dual rear wheels');")
    once("const o={e:eng(r),c:r.c||'',b:r.b||'',d:r.d||'',m,a:ax,w:r.w,x:r.x},k=[o.e,o.c,o.b,o.d,o.m,o.a,o.w,o.x].join('|');","const o={e:eng(r),c:r.c||'',b:r.b||'',d:r.d||'',m,a:ax,w:r.w,x:r.x,h:r.h||'',q:/\\bSRW\\b/.test(t)?'Single':/\\bDRW\\b/.test(t)?'Dual':''},k=[o.e,o.c,o.b,o.d,o.m,o.a,o.w,o.x,o.h,o.q].join('|');")
    once("const W0=R[0].map(r=>r.w).filter(w=>w!=null);","const H0=HO.filter(x=>R[0].some(r=>r.h===x)),mix=H0.length>1,W0=R[0].filter(r=>!mix||r.h==='Conventional').map(r=>r.w).filter(w=>w!=null);let more=false;")
    once("'<small>'+cnt(R[0].length)+'</small></span>","'<small>'+(mix?'conventional'+H0.filter(x=>x!=='Conventional').map(x=>' · '+x.toLowerCase()+' to '+N(Math.max(...R[0].filter(r=>r.h===x).map(r=>r.w||0)))).join(''):cnt(R[0].length))+'</small></span>")
    once("vals(k).length>1&&(k!=='m'&&k!=='a'||!vals(k).includes('')));","vals(k).length>1&&(!'maqh'.includes(k)||!vals(k).includes('')));")
    once("let h=fs.length?'<div class=\"tw2-f\">'+fs.map(([k,n])=>{","""const hs=fs.some(f=>f[0]==='h')?HO.filter(x=>vals('h').includes(x)):[],sf=fs.filter(f=>f[0]!=='h'),fold=sf.length>4,late=sf.slice(3),open=more||late.some(([k])=>sel[k]);
   let h=hs.length?'<div class="tw2-h" role="group" aria-label="Hitch">'+[''].concat(hs).map(x=>'<button type="button" data-h="'+E(x)+'" aria-pressed="'+((sel.h||'')===x)+'">'+(x||'All')+'</button>').join('')+'</div>':'';
   h+=sf.length?'<div class="tw2-f">'+(fold&&!open?sf.slice(0,3):sf).map(([k,n])=>{""")
    once("</select></label>';}).join('')+'</div>':'';","</select></label>';}).join('')+(fold&&!open?'<button type=\"button\" class=\"tw2-o\" data-more>More filters</button>':'')+'</div>':'';")
    once("const cfg=[r.c,r.b,r.d].filter(Boolean).join(' · ')+(r.x?' · chassis cab':'');\n","const cfg=[r.c,r.b,r.d].filter(Boolean).join(' · ')+(r.x?' · chassis cab':'')+(r.h&&mix&&!sel.h?' · '+r.h.toLowerCase():'');\n")
    once("t=ax?r.t.join(' or '):r.t.join(' / ');","t=full(ax?r.t.join(' or '):r.t.join(' / '));")
    once("  B.addEventListener('click',e=>{if(e.target.closest('[data-all]')){","  B.addEventListener('click',e=>{const hb=e.target.closest('[data-h]');if(hb){sel.h=hb.dataset.h;all=false;keep.sel=Object.assign({},sel,{s:0});draw();B.querySelector('[data-h=\"'+sel.h+'\"]')?.focus({preventScroll:true});return;}\n   if(e.target.closest('[data-more]')){more=true;draw();B.querySelectorAll('.tw2-f select')[3]?.focus({preventScroll:true});return;}\n   if(e.target.closest('[data-all]')){")
    once("  if(ctx){if(ctx.nextElementSibling!==el)ctx.after(el);}","  const tb=ctx&&ctx.querySelector(':scope>.yc-towbox');if(tb&&bl.some(b=>b.s==='research')){const d=document.createElement('details');d.className='yc-others';d.innerHTML='<summary>More notes on towing in '+E(y)+'</summary>';tb.querySelector('.yc-tag')?.remove();tb.replaceWith(d);d.append(tb);}\n  if(ctx){if(ctx.nextElementSibling!==el)ctx.after(el);}")
