"""v242: rows corrected in place, notes that a source has now settled, older notes and trims corrected, and page polish"""
import json,sys
sys.path.insert(0,'/tmp/claude-0/s/476234644542/scratchpad/gen/v242')
import g1
RENAME={}
DROPALSO=[]
def src(u,site,hp,tq,basis='SAE gross',x=''): return {'source':u,'basis':basis,'coverage':'One year','note':"Checked December 2026 (v242). %s: %d hp / %d lb-ft.%s"%(site,hp,tq,' '+x if x else '')}
A290,A325=src(g1.A70,"AMC's 1970 brochure",290,395),src(g1.A70,"AMC's 1970 brochure",325,420)
PRE="""/* v242: Javelin figures corrected from AMC's 1970 brochure, and a 1976 Caprice row that repeated the 1974 figure removed */
{const is=(m,y,h)=>r=>r[0]===m&&r[1]===y&&r[3]===h;
 fixRows('stellantis:amcv8',is('AMC|Javelin',1970,285),r=>{r[3]=290;r[4]=395;r[7]=%s;});
 fixRows('stellantis:amcv8',is('AMC|Javelin',1970,325),r=>{r[4]=420;r[7]=%s;});
 dropRows('gm:sbc400',is('Chevrolet|Caprice',1976,180));}
"""%tuple(json.dumps(x,ensure_ascii=False) for x in(A290,A325))
SET={'gm:sbc400|Caprice|1976|175':['S',"ConceptCarz and the engine table in Wikipedia's article both list 175 hp / 305 lb-ft. The 180 hp in the article's text is the 1974 figure."],
 'gm:sbc400|Caprice|1974|150':['S',"Two versions, not a dispute. Wikipedia's engine table lists a 150 hp two-barrel and a 180 hp four-barrel 400 V8 for 1974."],
 'ford:windsor302|Mustang|1983|175':['S',"Steeda's Ford-based table and Wikipedia both list 175 hp / 245 lb-ft for the 1983 and 1984 HO V8."],
 'ford:windsor302|Mustang|1985|210':['S',"Steeda's Ford-based table and Wikipedia both list 210 hp / 270 lb-ft for the 1985 HO V8 with a manual gearbox. Automatic cars had a 180 hp version."],
 'stellantis:amcv8|Javelin|1970|290':['S',"AMC's 1970 brochure prints 290 hp / 395 lb-ft for the four-barrel 360. Wikipedia's 285 hp is the 1971 figure."],
 'stellantis:amcv8|Javelin|1970|325':['S',"AMC's 1970 brochure prints 420 lb-ft for the 390 V8, the same as in the AMX, Rebel and Ambassador. Wikipedia lists 425."],
 'ford:windsor302|Comet|1971|210':['N',"Horsepower agrees. Mercury's 1971 brochure prints 296 lb-ft for the 302 V8, and Wikipedia, used here, lists 295."]}
DEL=sorted(set(SET))
NEW={}
NOTE92=["gm|Chevrolet|C/K 1500","gm|Chevrolet|C/K 2500"]
POST="""
/* v242: notes that a source has now settled, and rewritten ones */
%s.forEach(k=>delete DIFFER[k]);Object.assign(DIFFER,%s);Object.assign(SETTLED,%s);
/* v242: the 1992 crew cab was a 3500 only, so that note moves to the 3500; two trims get their missing years and equipment */
%s.forEach(k=>{YEAR_NOTES[k]=(YEAR_NOTES[k]||[]).filter(n=>!/^Crew cab added \\(the basis/.test(n[2]));});
{const a=VEH_ABOUT['gm|Chevrolet|C/K (1960–91)'];(a&&a.g||[]).forEach(x=>{if(x[0]==='1973–91')x[2]='The square-body trucks. From 1987 they were called R (two-wheel drive) and V (four-wheel drive).';});}
{const t=(k,n,f)=>(TRIM_INFO[k]||[]).filter(x=>x.t===n).forEach(f);
 t('ford|Mercury|Monterey','Monterey Custom',x=>{x.y=[1969,1971];x.d+=' For 1971 the 400 V8, an automatic and power steering were standard.';});
 t('stellantis|Jeep|CJ','Golden Eagle',x=>{x.d+=' It included a tachometer and a clock.';});}
"""%(json.dumps(DEL,ensure_ascii=False),json.dumps(NEW,ensure_ascii=False),json.dumps(SET,ensure_ascii=False),json.dumps(NOTE92))
def patch(once):
    once("/* ---- Batch 239 (v242)",PRE+"/* ---- Batch 239 (v242)")
    once("\nfunction aboutHTML",POST+"function aboutHTML")
    # headline figures and the vehicle list: factory engines first, tuner and dealer conversions named separately
    once("\nfunction vkey(v)","\n/* v242: engines that a tuner or dealer builds after the car leaves the factory */\nconst CONVERSION=new Set(['ford:shelby50','ford:shelby52se','ford:shelbykr','ford:shelby62','ford:shelby54','ford:shelby58','ford:roush50','ford:roush3','ford:codered','ford:saleen54','ford:saleen50','ford:tuner46sc','gm:callaway62','gm:yenko53','gm:yenko62','stellantis:magnum59sc']);\nfunction vkey(v)")
    once("o.lo=Math.min(...rs.map(r=>r.hp));o.hi=Math.max(...rs.map(r=>r.hp));","{const fr=rs.filter(r=>!CONVERSION.has(r.eid)),q=fr.length?fr:rs;o.lo=Math.min(...q.map(r=>r.hp));o.hi=Math.max(...q.map(r=>r.hp));}")
    once("const top=f=>R.filter(r=>r[f]).sort((a,b)=>b[f]-a[f]||b.y1-a.y1)[0];","const FR=R.filter(r=>!CONVERSION.has(r.eid)),top=(f,Q=FR.length?FR:R)=>Q.filter(r=>r[f]).sort((a,b)=>b[f]-a[f]||b.y1-a.y1)[0];")
    once("  box.before(el);}\n function join()","  box.before(el);const cv=top('hp',R);if(FR.length&&cv&&cv.hp>h.hp){const p=document.createElement('p');p.className='v-facts-x';const nm=(cv.t||'').split(' · ')[0].split(' / ')[0].trim();p.textContent='Factory figures. Tuner conversions go up to '+fmt(cv.hp)+' hp'+(nm&&nm.length<=40?' ('+nm+', '+cv.y1+').':'.');el.after(p);}}\n function join()")
    once("!/ \\/ |[,(;]/.test(nm)&&nm!==r.m?","!/ \\/ |[,(;]|^Replaces /.test(nm)&&nm!==r.m?")
