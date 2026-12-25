# page-code patches for v235 (applied by build.py)
def patch(once):
    # engines whose names mislead the induction guess
    once("function inductionOf(e){\n","""const INDUCTION={'stellantis:gme':'Turbo','stellantis:hurricane':'Naturally aspirated','stellantis:super226':'Naturally aspirated','stellantis:bf161':'Naturally aspirated','gm:turboair':'Varies','gm:lt7d':'Naturally aspirated','ford:rf20':'Naturally aspirated','independents:dd212':'—','independents:stude289':'Varies'}; // v235: read from the sources, not the name
function inductionOf(e){
 for(const k in INDUCTION)if(EI[k]&&EI[k].n===e.n)return INDUCTION[k];
""")
    # short trim names never break inside, and the slash stays with the name before it
    once('''return `<span class="ti" tabindex="0" role="button" data-ti="${esc(slug(e.t))}" title="What ${esc(e.t)} included">${esc(p)}</span>`;}).join(' / ');''','''return `<span class="ti${p.length<19?' sh':''}" tabindex="0" role="button" data-ti="${esc(slug(e.t))}" title="What ${esc(e.t)} included">${esc(p)}</span>`;}).join('\\u00a0/ ');''')
