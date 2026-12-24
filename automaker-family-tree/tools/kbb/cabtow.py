import json,re
KD=json.load(open('/tmp/claude-0/s/476234644542/scratchpad/v225/kbb.json'))
def num(x):
    m=re.match(r'([\d,]+)',x or '');return int(m[1].replace(',','')) if m else 0
CAB=[('ford|Ford|F-150','ford/f150-super-cab','SuperCab',[2005,2008,2012,2016,2018,2021,2023]),('ford|Ford|F-150','ford/f150-regular-cab','Regular Cab',[2006,2010,2015,2018,2022]),
('gm|Chevrolet|Silverado 1500','chevrolet/silverado-1500-double-cab','Double Cab',[2014,2017,2019,2022,2024]),('gm|Chevrolet|Silverado 1500','chevrolet/silverado-1500-regular-cab','Regular Cab',[2016,2021]),
('stellantis|Ram|1500','ram/1500-quad-cab','Quad Cab',[2012,2015,2018,2020,2023])]
def lab(e):
    d=re.search(r'\d\.\d',e);d=d[0]+'L' if d else ''
    x='EcoBoost ' if 'EcoBoost' in e else ''
    if 'PowerBoost' in e or 'Hybrid' in e: x='hybrid '
    if re.search('eTorque',e): x='eTorque '
    if re.search('Turbo Dsl|Diesel|Duramax|Dsl',e): return d+' diesel'
    if 'eAssist' in e: x='eAssist '
    if 'HEMI' in e: x='HEMI '+x
    c=re.search(r'V8|V6|4-Cyl|I4|V10',e);c={'4-Cyl':'four','I4':'four'}.get(c[0],c[0]) if c else ''
    return re.sub(' +',' ',f'{d} {x}{"turbo " if "Turbo" in e and "Eco" not in e else ""}{c}')
def run(dbg=0):
    out=[]
    for k,sl,cab,ys in CAB:
        for y in ys:
            v=KD.get(f'{sl}/{y}')
            if not v: out.append((k,y,cab,sl,None,'NOPAGE'));continue
            g={}
            for c in v['cols']:
                t=num(c['tow'])
                if t: g.setdefault(lab(c['e'] or ''),set()).add(t)
            if dbg: print(y,cab,k,sorted({(c['e'],c['hp'],c['tow']) for c in v['cols']})[:14])
            if not g: out.append((k,y,cab,sl,None,'NOTOW'));continue
            inv={}
            for l,s in g.items(): inv.setdefault((min(s),max(s)),[]).append(l)
            P=[]
            for (a,b),ls in sorted(inv.items(),key=lambda q:-q[0][1]):
                r='{:,} lb'.format(b) if a==b else '{:,} to {:,} lb'.format(a,b)
                P.append(r if len(inv)==1 else r+' with the '+' or '.join(sorted(ls)))
            out.append((k,y,cab,sl,'Towing: %s: %s (KBB spec table).'%(cab,'; '.join(P)),''))
    return out
if __name__=='__main__':
    import sys
    for r in run(len(sys.argv)>1): print(r[0].split('|')[2],r[1],r[4] or r[5])
