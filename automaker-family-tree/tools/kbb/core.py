# DSL for v225 additions. Data files call these; build.py writes the page blocks.
import json
GROUPS=[];ABW={};BRANDS=[];ENG=[];ROWS={};TRIMS={};TERMS={};NOTES={};ABOUT={};DIFF={};SRC={};NOTSOLD={};VEHS=[]
cur=None;n=0
BASIS={'n':'SAE net (US market)','g':'SAE gross','u':'Basis not stated in the source','m':'Manufacturer rating as printed in Wikipedia (market not always stated)'}
W='https://en.wikipedia.org/wiki/'
def _key(url):
    for k,u in SRC.items():
        if u==url:return k
    k='s231_%d'%(len(SRC)+1);SRC[k]=url;return k
def eng(gid,eid,name,code,layout,fuel,desc): ENG.append((gid,[eid,name,code,layout,fuel,desc,"",""]))
def GF(g):
    if len(g)==3:return list(g)
    a,b=g[:2];return [str(a) if a==b else '%d–%02d'%(a,b%100) if a//100==b//100 else '%d–%d'%(a,b)]+list(g[2:])
def veh(key,kbb,wiki=None,about=None,note=None,gens=None,ident=None):
    global cur
    cur=dict(key=key,kbb=kbb,wiki=W+wiki if wiki else None);VEHS.append(key)
    if about:
        a={'s':about}
        if note:a['note']=note
        if gens:a['g']=[GF(g) for g in gens]
        if ident:a['id']=ident
        ABOUT[key]=a;ABW[key]=cur['wiki']
def kurl(y,slug=None): return 'https://www.kbb.com/%s/%d/specs/'%(slug or cur['kbb'],y)
def yl(ys):
    ys=[str(y) for y in ys]
    return ys[0] if len(ys)==1 else ' and '.join(ys) if len(ys)==2 else ', '.join(ys[:-1])+' and '+ys[-1]
def row(eid,y1,y2,hp,tq,trims,etxt,ys=None,x='',slug=None,src=None,basis='n'):
    """ys: KBB years read. src='w': figure from the Wikipedia article."""
    gid,b,m=cur['key'].split('|');eg=eid.split(':')[0]
    v=(b+'|'+m) if eg==gid else gid+':'+b+'|'+m
    if ys:
        u=kurl(ys[0],slug);t="KBB's %s %s page%s: %d hp%s."%(yl(ys),m,'s' if len(ys)>1 else '',hp,' / %d lb-ft'%tq if tq else ' (no torque printed)')
        mids=[y for y in range(y1,y2+1) if y not in ys]
        if mids and not x: t+=' Years between are grouped.' if y1 in ys and y2 in ys else ' Other years are grouped from the model\'s documented run.'
    else:
        u=src if src and src!='w' else cur['wiki'];t="Wikipedia's %s article: %d hp%s."%(u.split('/wiki/')[1].replace('_',' ').replace('%C3%A9','é').replace('%C3%A1','á') if '/wiki/' in u else m,hp,' / %d lb-ft'%tq if tq else ' (no torque printed)')
    note='Checked December 2026 (v231). '+t+(' '+x if x else '')
    ROWS.setdefault(eid,[]).append([v,y1,y2,hp,tq,trims+' · '+etxt,'',{'source':u,'basis':BASIS[basis],'coverage':'Grouped era','note':note}])
def _s(src):
    if src in(None,'w'):return _key(cur['wiki'])
    if isinstance(src,int):return _key(kurl(src))
    return _key(src)
def trim(t,y1,y2,d,src='w'): TRIMS.setdefault(cur['key'],[]).append({'t':t,**({'y':[y1,y2]} if y1 and y2 else {}),'d':d,'s':_s(src)})
def term(c,t,d,src='w'): TERMS.setdefault(cur['key'],[]).append({'c':c,'t':t,'d':d,'s':_s(src)})
def tow(y1,y2,text,src=None): NOTES.setdefault(cur['key'],[]).append([y1,y2,'Towing: '+text+' (KBB spec table).',_s(src or y1)])
def yn(y1,y2,text,src='w'): NOTES.setdefault(cur['key'],[]).append([y1,y2,text,_s(src)])
def differ(eid,y1,hp,text): DIFF['%s|%s|%d|%d'%(eid,cur['key'].split('|')[2],y1,hp)]=text
def notsold(years,why): NOTSOLD[cur['key']]=[years,why]

def o(eid,y,hp,tq,trims,label,basis='u',x='',src='w'):
    """one Wikipedia rating; y = year or (first,last)"""
    a,b=(y,y) if isinstance(y,int) else y
    row(eid,a,b,hp,tq,trims,label,src=src,x=x,basis=basis)
def wk(t): return W+t
