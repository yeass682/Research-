# v239: add the new factory tow charts to TOW_CONFIGS, note where Ford's two 1999-2000 Super Duty charts differ, sort body names
import json,re,sys
def patch(once):
    import tow
    J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
    js="<script id=\"v239-tow\">\n(function(){const T=window.TOW_CONFIGS=window.TOW_CONFIGS||{},N="+J(tow.OUT).replace('</','<\\/')+""";
for(const k in N){const t=T[k]=T[k]||{};for(const y in N[k])t[y]=(t[y]||[]).concat(N[k][y]);}
const D={'F-250':"Sources differ: Ford's owner's guide prints one 10,000 lb limit for the gas engines, for a conventional or Class IV hitch. This guide works the 5.4L V8 out by cab, at 7,100 to 9,800 lb, so its lower figure is the one to use. The owner's guide also gives the 6.8L V10 with the 4.30 axle a GCWR of 18,000 lb, not 20,000.",
'F-350':"Sources differ: Ford's owner's guide prints one 10,000 lb limit for the gas engines, for a conventional or Class IV hitch. This guide works the 5.4L V8 out by cab, at 6,900 to 9,800 lb, so its lower figure is the one to use. The owner's guide also lists the 6.8L V10 with a manual transmission and a 4.10 axle, at a GCWR of 18,500 lb."};
for(const m in D)for(const y of [1999,2000]){const b=((T['ford|Ford|'+m+' Super Duty']||{})[y]||[])[0];if(b)b.r.forEach(r=>{if(/triton/.test(r.e[0]))r.n=[].concat(r.n||[],D[m]);});}
})();
</script>
"""
    once('<script id="tow-config-ui">',js+'<script id="tow-config-ui">')
    once('{"t":"Nite","y":[1991,1992],"d":"A black appearance package."','{"t":"Nite","y":[1991,1992],"d":"Black paint and blacked-out trim with bold decals. Sources differ: Ford says 383 were made for 1991, while Consumer Guide lists it for 1992 only."')
    # this note set KBB's 1999 V6 figure against the V8: not a real disagreement
    once('"ford:windsor302|Explorer|1996|210":"The figure shown is 210 hp / 275 lb-ft. KBB\'s spec tables print 210 hp / 240 lb-ft for 1999.",','')
    once("return [...g.values()].sort((a,b)=>(CABO.indexOf(a.c)-CABO.indexOf(b.c))||","return [...g.values()].sort((a,b)=>(CABO.indexOf(a.c)-CABO.indexOf(b.c))||String(a.c).localeCompare(String(b.c),'en',{numeric:true})||")
