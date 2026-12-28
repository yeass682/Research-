"""v240: rows split or corrected in place, their second sources, and notes that a source has now settled"""
TG=lambda y:'https://www.thirdgen.org/%d-pontiac-firebird/'%y;TE=lambda y:'https://www.teufert.net/camaro/%d.htm'%y
# rows that changed years, so their second-source key changes with them
RENAME={'gm:gen4vortec53|gm|Chevrolet|Suburban|2007|2011|320|340':'gm:gen4vortec53|gm|Chevrolet|Suburban|2007|2008|320|340','gm:gen4vortec53|gm|Chevrolet|Tahoe|2008|2014|320|340':'gm:gen4vortec53|gm|Chevrolet|Tahoe|2008|2009|320|340','gm:gen4vortec53|gm|GMC|Yukon|2007|2014|320|340':'gm:gen4vortec53|gm|GMC|Yukon|2007|2009|320|340',
'gm:tpi|gm|Chevrolet|Camaro|1985|1986|215|275':'gm:tpi|gm|Chevrolet|Camaro|1985|1985|215|275'}
DROPALSO=['mazda:millenia25|mazda|Mazda|MX-6|1993|1995|164|0','mazda:millenia25|mazda|Mazda|MX-6|1997|1997|164|0'] # now a torque fill from the same article
import json
def src(u,site,y1,y2,hp,tq): return {'source':u,'basis':'SAE net (US market)','coverage':'Grouped era','note':"Checked December 2026 (v240). %s's %s: %d hp / %d lb-ft."%(site,'%d page'%y1 if y1==y2 else '%d to %d pages'%(y1,y2),hp,tq)}
CAM=[]  # eid, y1, hp, tq, url, site
for e,y1,y2,hp,tq in[('gm:atlas15',1976,1976,165,260),('gm:atlas15',1977,1977,170,270),('gm:atlas15',1978,1978,185,280),('gm:sbc305c',1977,1977,145,245),('gm:sbc305c',1981,1981,165,245)]: CAM.append([e,y1,hp,tq,src(TE(y1),'Teufert.net',y1,y2,hp,tq)])
for e,y1,y2,hp,tq,p in[('gm:gm60v6',1982,1982,102,142,1982),('gm:gm60v6',1983,1984,107,145,1984),('gm:gm60v6',1985,1985,135,165,1985),('gm:gm60v6',1986,1989,135,160,1986),('gm:gm60v6',1990,1992,140,180,1990),('gm:ironduke',1983,1984,92,134,1984),('gm:ironduke',1985,1985,88,132,1985),
  ('gm:sbc305c',1983,1984,150,240,1984),('gm:sbc305c',1986,1986,165,250,1986),('gm:l03',1988,1988,170,255,1988),('gm:l03',1989,1992,170,255,1989),('gm:tpi',1988,1989,230,330,1988),('gm:tpi',1990,1992,245,345,1990),('gm:tpi',1988,1988,220,290,1988),('gm:tpi',1988,1988,195,295,1988),('gm:tpi',1989,1989,230,300,1989),('gm:tpi',1990,1990,210,285,1990),('gm:tpi',1991,1992,205,285,1991)]:
    s=src(TG(p),'ThirdGen.org',y1,y2,hp,tq)
    if e=='gm:gm60v6' and y1==1990: s['note']+=' Its 1991 page prints 185 lb-ft.'
    CAM.append([e,y1,hp,tq,s])
PRE="""/* v240: older rows split by year, given a source, or replaced by the rows below */
{const is=(m,y,h)=>r=>r[0]===m&&r[1]===y&&(h===undefined||r[3]===h),to=(e,m,y,h,y2)=>fixRows(e,is(m,y,h),r=>{r[2]=y2;}),v='gm:gen4vortec53';
 to(v,'Chevrolet|Suburban',2007,320,2008);dropRows(v,is('Chevrolet|Suburban',2010));dropRows(v,is('Chevrolet|Suburban',2012));
 to(v,'Chevrolet|Tahoe',2008,320,2009);dropRows(v,is('Chevrolet|Tahoe',2010));dropRows(v,is('Chevrolet|Tahoe',2012));
 to(v,'GMC|Yukon',2007,320,2009);dropRows(v,is('GMC|Yukon',2012));
 dropRows('cummins:c67',is('stellantis:Dodge|Ram 3500',2007,325));dropRows('ford:windsor302',is('Ford|Explorer',1996,210));
 to('subaru:ej25','Subaru|Impreza',1998,165,1998);to('vw:tdi19','Volkswagen|New Beetle',1998,90,1998);
 fixRows('gm:tpi',is('Chevrolet|Camaro',1985,215),r=>{r[2]=1985;r[5]='IROC-Z · 5.0L LB9 TPI · automatic';});
 fixRows('gm:sbc305c',is('Chevrolet|Camaro',1986,165),r=>{r[5]='Z28 / IROC-Z · 5.0L four-barrel (LG4)';});
 fixRows('gm:atlas15',is('Chevrolet|Camaro',1975,145),r=>{r[5]='Sport Coupe / Type LT · 350 V8, two-barrel (L65) · not sold in California';});
 fixRows('gm:atlas15',is('Chevrolet|Camaro',1975,155),r=>{r[5]='Sport Coupe / Type LT · 350 V8, four-barrel (LM1)';});
 fixRows('gm:atlas15',is('Chevrolet|Camaro',1976,165),r=>{r[5]='Sport Coupe / Type LT · 350 V8, four-barrel (LM1)';});
 for(const h of [114,132])fixRows('ford:mileage6',is('Ford|F-100',1961,h),r=>{r[7]={...r[7],basis:'SAE net',note:(r[7].note||'')+" FORDification's 1961 and 1962 VIN guide lists the same figure as Ford's net horsepower."};});
 for(const h of [235,245,276])fixRows('gm:b38t',r=>r[0]==='Buick|Grand National'&&r[3]===h,r=>{r[7]=%s;});
 for(const [e,y,h,q,s] of %s)fixRows(e,is('Chevrolet|Camaro',y,h),r=>{r[4]=q;r[7]=s;});}
"""%(json.dumps({'source':'https://en.wikipedia.org/wiki/Buick_Regal','basis':'SAE net (US market)','coverage':'One year','note':"Checked December 2026 (v240). Wikipedia's Buick Regal article."}),json.dumps(CAM,ensure_ascii=False))
DEL=['gm:gen4vortec53|Tahoe|2010|320','gm:gen4vortec53|Tahoe|2008|320','gm:gen4vortec53|Yukon|2007|320','cummins:c67|Ram 3500|2007|325','ford:mileage6|F-100|1961|114','ford:mileage6|F-100|1961|132','gm:tpi|Camaro|1985|215','gm:tpi|Camaro|1988|230','gm:tpi|Camaro|1990|245','gm:tpi|Camaro|1988|195']
SET={'ford:mileage6|F-100|1961|114':['S',"FORDification's 1961 and 1962 VIN guide lists 114 hp as Ford's net rating for the 223 six. The 135 and 137 hp quoted by Auto-Data and ConceptCarz are gross ratings of the same engine."],
 'ford:mileage6|F-100|1961|132':['S',"FORDification's 1961 and 1962 VIN guide lists 132 hp as Ford's net rating for the 262 six. The 152 hp quoted by Auto-Data is the gross rating of the same engine."],
 'cummins:c59|Ram 3500|2007|325':['S',"Wikipedia gives the 5.9L 325 hp / 610 lb-ft to the end in 2007. KBB's 2007 page prints those numbers against the 6.7L and 350 hp against the 5.9L, so it has the two engines swapped."],
 'cummins:c67|Ram 3500|2008|350':['N',"There are two torque ratings: 650 lb-ft with the automatic and 610 lb-ft with the six-speed manual. KBB prints only the 610."],
 'gm:gen4vortec53|Tahoe|2010|320':['S',"KBB's 2011 to 2014 pages and Cars.com's 2010 to 2012 pages all print 335 lb-ft. KBB's 2010 page and Carvana print 348 lb-ft, which is the figure on E85."],
 'gm:tpi|Camaro|1988|230':['S',"ThirdGen.org's year-by-year table confirms 230 hp / 330 lb-ft for 1988 and 1989. For 1989 the performance axle version makes 240 hp / 345 lb-ft."],
 'gm:tpi|Camaro|1990|245':['S',"ThirdGen.org's year-by-year table gives 245 hp / 345 lb-ft for 1990, 1991 and 1992. KBB's 1992 page agrees."],
 'gm:tpi|Camaro|1988|195':['S',"ThirdGen.org's 1988 table prints 295 lb-ft, as Wikipedia's table does. The 290 in Wikipedia's text belongs to the 220 hp manual version."]}
NEW={'gm:gen4vortec53|Suburban|2007|320':"Wikipedia, used here, gives 320 hp / 340 lb-ft for 2007 and 2008. KBB's 2007 page prints 310 hp / 335 lb-ft. From 2009 on, KBB and Cars.com agree.",
 'ford:yblock|F-100|1961|170':"Wikipedia, used here, lists 170 hp for the 292 V8. FORDification's VIN guide gives net ratings of 135 hp for the medium-duty 292 and 153 hp for the heavy-duty one. Auto-Data lists 160 hp, and ConceptCarz lists 186 hp for 1961."}
POST="""
/* v240: notes that a source has now settled, and two rewritten ones */
%s.forEach(k=>delete DIFFER[k]);Object.assign(DIFFER,%s);Object.assign(SETTLED,%s);
"""%tuple(json.dumps(x,ensure_ascii=False) for x in(DEL,NEW,SET))
ABOUT={'gm|Pontiac|Firebird':[['1967–69','First generation','Overhead-cam six, 326, 350 HO and 400 Ram Air V8s; the first Trans Am in 1969.'],['1970–81','Second generation','Esprit, Formula and Trans Am; 455 HO, then the turbo 301.'],['1982–92','Third generation','2.5L four, V6s and 5.0L V8s, with Tuned Port Injection from 1985; Formula and GTA from 1987; 1989 Turbo Trans Am.'],['1993–2002','Fourth generation','3.4 then 3.8 V6, LT1 and then LS1 V8s; WS6 and Firehawk.']],
 'gm|Buick|Regal':[['1973–77','First generation','Sold as the Century Regal until it became its own line for 1976.'],['1978–87','Second generation','Rear-wheel drive; turbo V6 Sport Coupe, T-Type, Grand National and GNX.'],['1988–96','Third generation','Front-wheel drive; 2.8 and 3.1 V6s, then the 3.8.'],['1997–2004','Fourth generation','3.8 V6, supercharged in the GS.'],['2011–17','Opel Insignia','2.4 four and 2.0 turbo.'],['2018–20','Regal Sportback and TourX','2.0 turbo; 3.6 V6 in the GS.']]}
REGNOTE="The GS badge has meant a supercharged V6 (1997–2004), a 270 hp turbo four (2012–13) and a 310 hp V6 (2018–20). (Wikipedia, KBB)"
SZ="""/* v240: when one engine card covers two or more sizes, sort the ratings by size and label each group */
  {const L=[...levels.values()],sz=g=>{const t=g.details.concat(g.trims).join(' · '),m=t.match(/(?<![\\d.])(\\d{1,2}\\.\\d)\\s?L\\b/);if(m)return m[1]+'L';const c=t.match(/(?<![\\d.])(\\d{3})(?= (?:cu in|V8|V6|six|straight|inline))/);return c?c[1]+' cu in':'';},K=L.map(sz),n=new Set(K);
   if(L.length>2&&n.size>1&&n.size<L.length&&!K.includes('')){L.forEach((g,i)=>g.sz=K[i]);const o=[...n].sort((a,b)=>parseFloat(a)-parseFloat(b));L.sort((a,b)=>o.indexOf(a.sz)-o.indexOf(b.sz)||a.hp-b.hp);levels.clear();L.forEach((g,i)=>{g.szHead=!i||L[i-1].sz!==g.sz;levels.set(i,g);});}}
  const trimsHTML=[...levels.values()].map(g=>{"""
def patch(once):
    once("b.dataset.orig=b.textContent;const parts=b.dataset.orig.split(' / ');","b.dataset.orig=b.textContent;const parts=b.dataset.orig.split(/ \\/ (?![^()]*\\))/);/* v240: a slash inside brackets is not a break */")
    once("/* ---- Batch 237 (v240)",PRE+"/* ---- Batch 237 (v240)")
    once("  const trimsHTML=[...levels.values()].map(g=>{",SZ.replace('\\\\','\\'))
    once('return `<li><span><b class="ly-trim">${esc(g.trims.join(\' / \'))}</b>','return `<li${g.szHead?` data-sz="${esc(g.sz)}"`:\'\'}><span><b class="ly-trim">${esc(g.trims.join(\' / \'))}</b>')
    once("\nfunction aboutHTML","\n/* v240: fuller generation lists */\nfor(const [k,g] of Object.entries(%s))if(VEH_ABOUT[k])VEH_ABOUT[k].g=g;VEH_ABOUT['gm|Buick|Regal'].note=%s;"%(json.dumps(ABOUT,ensure_ascii=False),json.dumps(REGNOTE,ensure_ascii=False))+POST+"function aboutHTML")
