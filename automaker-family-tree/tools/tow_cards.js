/* Cache each vehicle's engine cards per lineup year for the research-CSV importer.
   node tools/tow_cards.js 'nissan|Nissan|Titan' 'gm|Chevrolet|Avalanche 1500' ...
   Merges into data/tow/engine-cards.json : {key: {year: [[engine id, card title], ...]}} */
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const ROOT=path.dirname(__dirname);const OUT=path.join(ROOT,'data','tow','engine-cards.json');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
 const all=fs.existsSync(OUT)?JSON.parse(fs.readFileSync(OUT,'utf8')):{};
 for(const key of process.argv.slice(2)){await p.goto('file://'+path.join(ROOT,'automaker-family-tree.html')+'#vehicle/'+encodeURIComponent(key));await p.waitForTimeout(1200);
  const ys=await p.evaluate(()=>[...document.querySelectorAll('.lineup .ly-sel option')].map(o=>o.value));const out={};
  /* years the site shows through a twin vehicle ("via twin"): their cards have no sources drop-down, so nothing can attach */
  const twin=await p.evaluate(()=>[...document.querySelectorAll('.lineup .ly-sel option')].filter(o=>/twin/.test(o.textContent)).map(o=>o.value));if(twin.length)out._twin=twin;
  for(const y of ys){await p.evaluate(y=>{const s=document.querySelector('.lineup .ly-sel');s.value=y;s.dispatchEvent(new Event('change',{bubbles:true}));},y);await p.waitForTimeout(150);
   out[y]=await p.evaluate(()=>[...document.querySelectorAll('.lineup .ly-body article.ly-eng header [data-xe]')].map(b=>[b.dataset.xe,b.textContent.replace(/\s+/g,' ').trim()]));}
  if(!ys.length)console.log('no lineup for',key);else{all[key]=out;console.log(key,ys.length,'years');}}
 const sorted={};Object.keys(all).sort().forEach(k=>sorted[k]=all[k]);fs.writeFileSync(OUT,JSON.stringify(sorted,null,1)+'\n');await b.close();})();
