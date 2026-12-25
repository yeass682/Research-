"""ratings that now carry their own KBB link: the page they cited before still backs them up if it prints both figures"""
import json,re,fact
S='/tmp/claude-0/s/476234644542/scratchpad/'
f=lambda p:{'|'.join(map(str,k)):(k,v) for k,v in json.load(open(p))}
J=f(S+'v235/also_const.json');K=f(S+'v232/also_const.json');n=0;out=[]
R={(r['e'],r['k'],r['a'],r['b'],r['hp'],r['tq']):r['s'] for r in json.load(open(S+'v235/pw_base.json'))['rows']}
N={(r['e'],r['k'],r['a'],r['b'],r['hp'],r['tq']):r['s'] for r in json.load(open(S+'v235/pw1.json'))['rows']}
for q,(k,v) in K.items():
    if q in J: continue
    e,rest=q.split('|',1);p=rest.split('|');t=(e,'|'.join(p[:-4]),*map(int,p[-4:]))
    old,new=R.get(t),N.get(t)
    if not old or not new or 'kbb.com' not in new or 'kbb.com' in old: continue
    try: x=fact.T(old.split('#')[0]) or ''
    except Exception: x=''
    ok=bool(re.search(r'(?<![\d.,])%d(?![\d.,]\d)[^\n]{0,200}(?<![\d.,])%d(?![\d.,]\d)'%(t[4],t[5]),x))
    print(ok,q,old[:90],len(x))
    if ok: J[q]=(k,['w'+old.split('/wiki/')[1].split('#')[0] if 'wikipedia' in old else 'u'+old,v[1] if 'x' not in v[1] else v[1]]);n+=1
json.dump(list(J.values()),open(S+'v235/also_const.json','w'));print('kept',n)
