"""gap rows (hp, no torque) against the Wikipedia engine pages on disk"""
import json,re,sys
S='/tmp/claude-0/s/476234644542/scratchpad/';sys.path.insert(0,S+'gen/v232')
import fact
W='https://en.wikipedia.org/wiki/'
M={'stellantis:amcv8':'AMC_V8_engine','stellantis:amcsix':'AMC_straight-6_engine','ford:windsor302':'Ford_Windsor_engine','ford:windsor58':'Ford_Windsor_engine','gm:atlas15':'Chevrolet_Gemini_small-block_engine',
'ford:fetruck':'Ford_FE_engine','ford:fe':'Ford_FE_engine','gm:atlas14':'Chevrolet_Turbo-Thrift_engine','gm:sbc':'Chevrolet_Gemini_small-block_engine','ford:thrift6':'Ford_straight-six_engine','ford:six240':'Ford_straight-six_engine','ford:i6300':'Ford_straight-six_engine',
'stellantis:k2':'Chrysler_K_engine','stellantis:edz24':'Chrysler_K_engine','toyota:2jz':'Toyota_JZ_engine','toyota:1jz':'Toyota_JZ_engine','ford:crown462v':'Ford_Modular_engine','ford:m335':'Ford_335_engine','ford:v460':'Ford_385_engine','gm:oldsv8':'Oldsmobile_V8_engine','gm:buickv8':'Buick_V8_engine',
'nissan:vq':'Nissan_VQ_engine','toyota:1gfe':'Toyota_G_engine','gm:ls4bb':'Chevrolet_big-block_engine','gm:l72':'Chevrolet_big-block_engine','ford:cologne':'Ford_Cologne_engine','nissan:z24':'Nissan_Z_engine','nissan:l16':'Nissan_L_engine','toyota:rtruck':'Toyota_R_engine','toyota:a25':'Toyota_Dynamic_Force_engine','toyota:2az':'Toyota_AZ_engine','toyota:ths':'Toyota_AR_engine',
'toyota:3sge':'Toyota_S_engine','honda:j':'Honda_J_engine','vw:p944':'Porsche_944','vw:p928':'Porsche_928','stellantis:atlas18':'Chrysler_LA_engine','stellantis:atlas17':'Chrysler_LA_engine','stellantis:atlas1':'Chrysler_Slant-6_engine','gm:lb4':'Chevrolet_90°_V6_engine','ford:pinto':'Ford_Pinto_engine','ford:vulcan':'Ford_Vulcan_engine','stellantis:pt':'Chrysler_PowerTech_engine','gm:pontiacv8':'Pontiac_V8_engine','gm:stove':'Chevrolet_Stovebolt_engine'}
R=json.load(open(S+'v232/pw_base.json'))['rows'];n=0
for r in sorted((r for r in R if r['hp'] and not r['tq'] and r['f']!='e'),key=lambda r:r['e']):
    p=[M[k] for k in sorted(M,key=len,reverse=True) if r['e'].startswith(k)][:1]
    if not p: continue
    try: t=re.sub(r'\s*\n[\s|]*',' / ',fact.T(W+p[0]))
    except Exception as x: continue
    L=set()
    for m in re.finditer(r'(?<![\d.,–-])%d(?!\d|\.\d)'%r['hp'],t):
        if not (re.match(r'\d+ ?(b?hp|horse)',t[m.start():]) or re.search(r'PS; $|kW; $',t[max(0,m.start()-5):m.start()])): continue
        s=t[max(0,m.start()-75):m.start()+125]
        if re.search(r'\d (?:lb|pound)|\d N.m',t[m.start():m.start()+110]): L.add(s)
    if L: n+=1;print('[%s|%s|%d-%s|%d|%s]'%(r['e'],r['m'],r['a'],r['b'],r['hp'],(r['t'] or '')[:50]),' ~~ '.join(sorted(L)[:4]))
print(n)
