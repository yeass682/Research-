// Screenshots at iPhone size. Run: VP=390x740 node tests/screens.js OUTDIR name:'javascript to run first' ...
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const W=path.join(__dirname,'../web'),T={'.html':'text/html','.js':'text/javascript','.css':'text/css','.json':'application/json'};
(async()=>{const s=http.createServer((q,r)=>{const f=path.join(W,q.url==='/'?'index.html':q.url.split('?')[0]);if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':T[path.extname(f)]||'application/octet-stream'});r.end(fs.readFileSync(f))}).listen(0);
const [w,h]=(process.env.VP||'390x740').split('x').map(Number);const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:+process.env.DPR||1,hasTouch:true,isMobile:w<700,reducedMotion:process.env.RM==='0'?'no-preference':'reduce'});
p.on('console',m=>m.type()==='error'&&console.log('ERR',m.text()));p.on('pageerror',e=>console.log('PAGEERR',e.message));
await p.route(/fonts\./,r=>r.abort());const t0=Date.now();await p.goto('http://localhost:'+s.address().port);await p.waitForFunction(()=>window.__hand||document.querySelector('#bar').hidden,{timeout:40000});console.log('ready',Date.now()-t0);
for(const a of process.argv.slice(3)){const i=a.indexOf(':'),n=a.slice(0,i),js=a.slice(i+1);const r=await p.evaluate(async js=>{const r=await eval('(async()=>{'+js+'})()');await new Promise(r=>setTimeout(r,350));return r},js);if(r!==undefined)console.log(n,JSON.stringify(r));if(!n.startsWith('_'))await p.screenshot({path:`${process.argv[2]}/${n}.png`})}
await b.close();s.close()})();
