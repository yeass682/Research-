/* Tow ratings by configuration (data: window.TOW_CONFIGS, built by tools/tow_build.py from data/tow/).
   For the selected year, each engine card's "Details, towing & sources" drop-down gets a "Towing by configuration"
   list attached directly under that year's rating entry: every cab / bed / drive combination the source lists for this
   engine, with its trims and tow rating. When a vehicle-year has no configuration data, the older one-line tow summary
   (v167 script) is moved under the year's rating entry instead of sitting at the top of the drop-down. */
(function(){
 if(!document.getElementById('tc-css')){const st=document.createElement('style');st.id='tc-css';st.textContent=
  '.ly-src .tc{margin:6px 0 14px;padding:10px 12px;border:1px solid var(--line,rgba(127,127,127,.25));border-radius:10px;background:color-mix(in srgb,var(--accent,#7dd3fc) 6%,transparent)}'+
  '.ly-src .tc,.ly-src .tc *{text-align:left}'+
  '.ly-src .tc h5{margin:0 0 2px;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--ink-3,inherit);font-weight:600}'+
  '.ly-src .tc .tc-rng{margin:0 0 8px;font-size:14px;color:var(--ink,inherit)}'+
  '.ly-src .tc .tc-rng b{font-weight:650}'+
  '.ly-src .tc ul{margin:0;padding:0;list-style:none}'+
  '.ly-src .tc li{display:flex;gap:10px;justify-content:space-between;align-items:baseline;margin:0;padding:6px 0;border:0;border-top:1px solid var(--line,rgba(127,127,127,.18));background:none;font-size:13.5px;line-height:1.35}'+
  '.ly-src .tc li::before{content:none}'+
  '.ly-src .tc li:first-child{border-top:0}'+
  '.ly-src .tc li .k{flex:1;min-width:0;color:var(--ink,inherit)}'+
  '.ly-src .tc li .k small{display:block;margin-top:1px;font-size:12px;color:var(--ink-2,inherit)}'+
  '.ly-src .tc li .v{flex:none;color:var(--ink,inherit);font-variant-numeric:tabular-nums;font-weight:650;white-space:nowrap}'+
  '.ly-src .tc li .v.na{font-weight:400;color:var(--ink-2,inherit)}'+
  '.ly-src .tc details.tc-more>summary{cursor:pointer;margin:6px 0 0;font-size:12.5px;color:var(--accent,#7dd3fc);list-style:none}'+
  '.ly-src .tc details.tc-more>summary::-webkit-details-marker{display:none}'+
  '.ly-src .tc details.tc-more[open]>summary{margin-bottom:2px}'+
  '.ly-src .tc .tc-sub{margin:10px 0 4px;font-size:11.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--ink-3,inherit)}'+
  '.ly-src .tc .tc-note{margin:8px 0 0;font-size:12.5px;line-height:1.45;color:var(--ink-2,inherit)}'+
  '.ly-src .tc .tc-note b{color:var(--warn,#e0b36a);font-weight:650}'+
  '.ly-src .tc a{color:var(--accent,#7dd3fc)}';
  document.head.append(st);}
 const E=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
 const LB=n=>n.toLocaleString('en-US')+' lb';
 const CABO=['Regular cab','Single Cab','Extended cab','SuperCab','Double cab','Quad Cab','King Cab','Access Cab','XtraCab','Crew cab','SuperCrew','CrewMax','Mega Cab',''];
 const DRO=['2WD','RWD','FWD','4WD','AWD',''];
 function yrs(t){const m=String(t).match(/(\d{4})(?:\s*[–-]\s*(\d{4}|now))?/);if(!m)return null;return [+m[1],m[2]?(m[2]==='now'?9999:+m[2]):+m[1]];}
 function groups(rows){const g=new Map();rows.forEach(r=>{const k=[r.c,r.b,r.d,r.x,r.w].join('|');if(!g.has(k))g.set(k,{c:r.c,b:r.b,d:r.d,x:r.x,w:r.w,t:[]});const t=r.t||'';if(!g.get(k).t.includes(t))g.get(k).t.push(t);});
  return [...g.values()].sort((a,b)=>(CABO.indexOf(a.c)-CABO.indexOf(b.c))||String(a.b).localeCompare(String(b.b),'en',{numeric:true})||(DRO.indexOf(a.d)-DRO.indexOf(b.d))||((b.w||0)-(a.w||0)));}
 function li(g){const cfg=[g.c||'',g.b||'',g.d||''].filter(Boolean).join(' · ')+(g.x?' · chassis cab':'');
  return '<li><span class="k">'+E(cfg||'Configuration not stated')+(g.t.filter(Boolean).length?'<small>'+g.t.filter(Boolean).map((t,i)=>(i?'or ':'')+E(t)).join('<br>')+'</small>':'')+'</span><span class="v'+(g.w==null?' na':'')+'">'+(g.w==null?'not listed':LB(g.w))+'</span></li>';}
 function blockHTML(y,blocks,eid){let h='',any=false;const notes=new Set();
  blocks.forEach(bl=>{const rows=bl.r.filter(r=>r.e.includes(eid));if(!rows.length)return;any=true;rows.forEach(r=>{[].concat(r.n||[]).forEach(n=>{if(n)notes.add(n);});});
   const gs=groups(rows);const ws=rows.map(r=>r.w).filter(w=>w!=null);const lo=Math.min(...ws),hi=Math.max(...ws);
   const src=bl.sn||(bl.s==='kbb'?'KBB':'Cars.com');const what=bl.sw!=null?bl.sw:(bl.s==='kbb'?'spec table':'trim table');
   h+=(h?'<div class="tc-sub">'+E((src+' '+what).trim())+'</div>':'');
   h+='<p class="tc-rng">'+(ws.length?'<b>'+(lo===hi?LB(lo):lo.toLocaleString('en-US')+'–'+LB(hi))+'</b> across '+gs.length+' configuration'+(gs.length===1?'':'s'):'No tow figure listed')+
     ' · <a href="'+E(bl.u)+'" target="_blank" rel="noopener">'+E(bl.s==='cars'||bl.s==='kbb'?src+' '+y+' '+what:src)+'</a></p>';
   const head=gs.slice(0,8),rest=gs.slice(8);
   h+='<ul>'+head.map(li).join('')+'</ul>';
   if(rest.length)h+='<details class="tc-more"><summary>Show '+rest.length+' more configuration'+(rest.length===1?'':'s')+'</summary><ul>'+rest.map(li).join('')+'</ul></details>';
   if(bl.ok==='no')h+='<p class="tc-note">'+(bl.s==='cars'||bl.s==='kbb'?'The copy of this table that was read stopped before its last rows.':'The source gives figures only for the configurations it names; others aren\'t listed.')+'</p>';
   if(bl.bn){const df=/^Sources differ:\s*/.test(bl.bn);h+='<p class="tc-note">'+(df?'<b>Differ:</b> ':'')+E(bl.bn.replace(/^Sources differ:\s*/,''))+'</p>';}
   if(bl.inf)h+='<p class="tc-note">KBB prints no column headers; trims are matched to columns from '+E(bl.inf)+'.</p>';});
  notes.forEach(n=>{const df=/^Sources differ:\s*/.test(n);h+='<p class="tc-note"><b>'+(df?'Differ:':'Note:')+'</b> '+E(n.replace(/^Sources differ:\s*/,''))+'</p>';});
  return any?'<h5>Towing by configuration · '+y+'</h5>'+h:'';}
 function targetRow(d,y){const prs=[...d.querySelectorAll(':scope>.pr')].filter(pr=>{const r=yrs(pr.querySelector('.py')?.textContent||'');return r&&r[0]<=y&&y<=r[1];});return prs[prs.length-1]||null;}
 function apply(v){const box=panel.querySelector('.lineup');if(!box)return;const body=box.querySelector('.ly-body');const y=+box.querySelector('.ly-sel')?.value;if(!body||!y)return;
  const blocks=((window.TOW_CONFIGS||{})[vkey(v)]||{})[String(y)]||null;
  body.querySelectorAll('article.ly-eng').forEach(a=>{const d=a.querySelector(':scope>details.ly-src');if(!d)return;
   const eid=a.querySelector('header [data-xe]')?.dataset.xe||'';
   if(blocks){const old=d.querySelector(':scope>.tb:not(.tc):not(.tb-other)');const cur=d.querySelector(':scope>.tb.tc');if(cur&&cur.dataset.tc===String(y))return;if(cur)cur.remove();
    /* keep figures the older summary took from a source the configuration list doesn't cover (e.g. KBB when the list is Cars.com) */
    let keep=null;if(old){const have=new Set(blocks.map(b=>{try{return new URL(b.u).hostname.replace(/^www\./,'');}catch(e){return '';}}));
     const lis=[...old.querySelectorAll('li')].filter(li=>{const a=li.querySelector('a.tb-src');if(!a)return false;try{return !have.has(new URL(a.href).hostname.replace(/^www\./,''));}catch(e){return false;}});
     if(lis.length){keep=document.createElement('div');keep.className='tb tb-other';keep.dataset.y=y;keep.innerHTML='<h5>Other sources · '+y+'</h5><ul></ul>';lis.forEach(li=>keep.querySelector('ul').append(li));}
     old.remove();}
    d.querySelectorAll(':scope>.tb-other').forEach(x=>x.remove());
    let html=blockHTML(y,blocks,eid);
    if(!html){const sl=[...new Set(blocks.map(b=>b.sn||(b.s==='kbb'?'KBB':'Cars.com')))];const srcs=sl.length<2?sl[0]:sl.length===2?'Neither '+sl[0]+' nor '+sl[1]:'None of '+sl.slice(0,-1).join(', ')+' or '+sl[sl.length-1];html='<h5>Towing by configuration · '+y+'</h5><p class="tc-note">'+srcs+' lists any '.replace(' any ',sl.length<2?' no ':' a ')+y+' configuration with this engine.</p>';}
    const el=document.createElement('div');el.className='tb tc';el.dataset.y=y;el.dataset.tc=String(y);el.innerHTML=html;
    const tr=targetRow(d,y);if(tr)tr.after(el);else d.append(el);if(keep)el.after(keep);
   }else{d.querySelectorAll(':scope>.tb.tc,:scope>.tb-other').forEach(x=>x.remove());const tb=d.querySelector(':scope>.tb:not(.tc):not(.tb-other)');if(!tb||tb.dataset.moved===String(y))return;const tr=targetRow(d,y);if(tr){tr.after(tb);}tb.dataset.moved=String(y);}
  });
  }
 function hook(v){const box=panel.querySelector('.lineup');if(!box||box.dataset.tcHooked)return;box.dataset.tcHooked='1';const body=box.querySelector('.ly-body');if(!body)return;
  let q=0;const run=()=>{if(q)return;q=setTimeout(()=>{q=0;try{apply(v);}catch(err){console.warn('tow configs',err);}},0);};
  new MutationObserver(run).observe(body,{childList:true,subtree:true});box.querySelector('.ly-sel')?.addEventListener('change',()=>setTimeout(run,80));run();setTimeout(run,120);}
 const before=showPanel;
 showPanel=function(n){before(n);if(n.type==='veh'&&!panel.hidden){try{hook(n.v);}catch(err){console.warn('tow configs',err);}}};
 if(!panel.hidden&&typeof RECENT!=='undefined'&&RECENT[0]&&RECENT[0].t==='v'&&VEH[RECENT[0].id]){try{hook(VEH[RECENT[0].id]);}catch(err){console.warn('tow configs',err);}}
})();
