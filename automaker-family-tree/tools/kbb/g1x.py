import g1,core,auto
auto.finish_trims()
for k,v in core.DIFF.items(): print('DIFF',k,v)
for k,L in core.NOTES.items():
    print('##',k)
    for q in L: print('  N',q[0],q[1],q[2][:330])
