// v239 tow chart: every vehicle-year with data opens, counts match, no overflow; filters behave
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const out=await Promise.all([360,390,820,1280].map(async w=>{const p=await b.newPage({viewport:{width:w,height:900}});const er=[];p.on('pageerror',e=>er.push(e.message));p.on('console',m=>/warn|error/.test(m.type())&&er.push(m.text()));
await p.goto('file://'+__dirname+'/built.html');await p.waitForTimeout(700);
return [w,await p.evaluate(async()=>{const bad=[];let n=0,rows=0;const W=t=>new Promise(r=>setTimeout(r,t));
for(const k in TOW_CONFIGS){const v=VEH[k];if(!v){bad.push(k+' no veh');continue}showPanel({type:'veh',v});await W(30);const s=document.querySelector('#panel .ly-sel');if(!s){bad.push(k+' nosel');continue}
 const ys=[...s.options].map(o=>o.value);for(const y in TOW_CONFIGS[k]){if(!ys.includes(y)){bad.push(k+y+' year not offered');continue}s.value=y;s.dispatchEvent(new Event('change',{bubbles:true}));await W(12);
 let d=document.querySelector('#panel .ly-tow');if(!d||d.dataset.y!==y){await W(150);d=document.querySelector('#panel .ly-tow');if(!d||d.dataset.y!==y){bad.push(k+y+' missing');continue}}
 if(document.querySelectorAll('#panel .ly-tow').length!==1)bad.push(k+y+' dup');if(!d.open){d.open=true;await W(15)}
 const all=d.querySelector('[data-all]');if(all)all.click();n++;const L=d.querySelectorAll('li').length;rows+=L;const c=+d.querySelector('summary small').textContent.match(/\d+/)[0];if(L!==c)bad.push(k+y+' '+L+'!='+c);
 const wide=[...d.querySelectorAll('*'),d].filter(e=>e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline'&&e.clientWidth>0);if(wide.length)bad.push(k+y+' wide '+wide[0].className+wide[0].textContent.slice(0,40));
 for(const q of d.querySelectorAll('select[data-k]')){if(q.options.length>1&&q.dataset.k!=='s'){const kk=q.dataset.k;q.value=q.options[1].value;q.dispatchEvent(new Event('change',{bubbles:true}));if(!d.querySelectorAll('li').length)bad.push(k+y+' empty '+kk);d.querySelector('[data-clear]')?.click();if([...d.querySelectorAll('select')].some(x=>x.value&&x.dataset.k!=='s'))bad.push(k+y+' clear');break;}}
}}return {n,rows,nb:bad.length,bad:bad.slice(0,8)}}),er.length,er.slice(0,2)]}));out.forEach(o=>console.log(JSON.stringify(o)));await b.close()})()
