// links that point at a page about some other vehicle
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://'+process.env.F);await p.waitForTimeout(900);
console.log(JSON.stringify(await p.evaluate(()=>{let n=0,x=0;const bad=[],un={};const slugs={};
 const chk=(k,s,w)=>{if(!s)return;n++;const u=B82SRC[s]||(/^http/.test(s)?s:'');if(!u){un[s.slice(0,14)]=(un[s.slice(0,14)]||0)+1;return;}const m=u.match(/kbb\.com\/([^\/]+)\/([^\/]+)\//);if(!m)return;x++;const br=k.split('|')[1].toLowerCase().replace(/ /g,'-');if(m[1]!==br&&!(/^(range|land|discovery|defender)/.test(br)&&m[1]==='land-rover'))bad.push(w+' '+k+' '+u);};
 for(const k in TRIM_INFO)for(const t of TRIM_INFO[k])chk(k,t.s||t.src,'T');for(const k in GLOSSARY)for(const t of GLOSSARY[k])chk(k,t.s||t.src,'G');for(const k in YEAR_NOTES)for(const t of YEAR_NOTES[k])chk(k,t[3],'N');
 return {n,kbb:x,bad:bad.length,un,ex:bad.slice(0,25)}}),null,1));await b.close()})()
