// every rated vehicle: facts strip values equal the maxima in PW; tap opens the year; no overflow at 390 / 360
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const N=6;
const out=await Promise.all([...Array(N).keys()].map(async i=>{const w=i%2?390:360;const p=await b.newPage({viewport:{width:w,height:844}});const er=[];p.on('pageerror',e=>er.push(e.message));p.on('console',m=>/warn|error/.test(m.type())&&er.push(m.text()));
await p.goto('file://'+__dirname+'/built.html');await p.waitForTimeout(900);
const r=await p.evaluate(async([i,N])=>{let n=0,shown=0,bad=[];const K=[...new Set(PW.map(r=>r.key))].filter(k=>VEH[k]||1);
for(let j=i;j<K.length;j+=N){const v=Object.values(VEH).find(v=>vkey(v)===K[j]);if(!v)continue;n++;showPanel({type:'veh',v});const f=document.querySelector('#panel .v-facts');if(!f)continue;shown++;
const R=PW.filter(r=>r.key===K[j]&&!r.prev);const FR=R.filter(r=>!CONVERSION.has(r.eid)),Q=FR.length?FR:R;const mh=Math.max(...Q.map(r=>r.hp||0)),mt=Math.max(...Q.map(r=>r.tq||0));const B=[...f.querySelectorAll('b')].map(x=>+x.firstChild.textContent.replace(/,/g,''));
if(B[0]!==mh||(mt&&B[1]!==mt))bad.push([K[j],B,mh,mt]);if([...f.querySelectorAll('*'),f].some(e=>e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline'))bad.push([K[j],'wide']);
const t=f.querySelector('button');if(t){t.click();const s=document.querySelector('#panel .ly-sel');if(s&&s.value!==t.dataset.y)bad.push([K[j],'year']);}}
return{n,shown,bad:bad.slice(0,8),nb:bad.length}},[i,N]);await p.close();return{...r,er:[...new Set(er)].slice(0,3)}}));
console.log(JSON.stringify(out));await b.close()})()
