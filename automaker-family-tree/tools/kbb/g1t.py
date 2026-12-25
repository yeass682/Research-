import g1,core,auto
auto.finish_trims()
for e,rs in core.ROWS.items():
    for r in rs: print('ROW',e,r[:6])
for k,L in core.TRIMS.items(): print('##',k,' ; '.join('%s[%s]'%(t['t'],'-'.join(str(y)[2:] for y in t['y'])) for t in L))
