import core
CATS={'T':"Trim names",'E':"Engines & powertrain",'D':"Drivetrain & chassis",'B':"Cabs, beds & bodies",'S':"Special editions",'N':"Names & badges"}
def g(key,wiki,*ts):
    core.cur=dict(key=key,kbb='',wiki=core.W+wiki)
    for t in ts:
        c,n,d=t.split('|',2);core.term(CATS[c],n,d)
