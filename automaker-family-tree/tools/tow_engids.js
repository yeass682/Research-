const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const key of process.argv.slice(2)){await p.goto('file:///home/user/Research-/automaker-family-tree/automaker-family-tree.html#vehicle/'+encodeURIComponent(key));await p.waitForTimeout(1200);
const ys=await p.evaluate(()=>[...document.querySelectorAll('.lineup .ly-sel option')].map(o=>o.value));const out={};
for(const y of ys){await p.evaluate(y=>{const s=document.querySelector('.lineup .ly-sel');s.value=y;s.dispatchEvent(new Event('change',{bubbles:true}));},y);await p.waitForTimeout(150);
out[y]=await p.evaluate(()=>[...document.querySelectorAll('.lineup .ly-body article.ly-eng header [data-xe]')].map(b=>b.dataset.xe+'='+b.textContent.slice(0,38)).join(' ; '));}
console.log('==',key);for(const y in out)console.log(y,out[y]);}
await b.close();})();
