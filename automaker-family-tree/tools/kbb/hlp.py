# helpers shared by the v229 modules
import core
from core import *
T='Trim names';E='Engines & powertrain';D='Drivetrain & chassis';N='Naming & history';P='Packages & badges';BS='Body styles';CB='Cabs, beds & bodies'
NOW=2026
def on(k,wiki): core.cur=dict(key=k,kbb='',wiki=W+wiki)
def tr(L,src='w'):
    for t,a,b,d in L: trim(t,a,b,d,src)
def tm(L,src='w'):
    for c,t,d in L: term(c,t,d,src)
def V(key,wiki,about,note=None,rows=(),trims=(),terms=(),b='m'):
    veh(key,'',wiki,about,note)
    for r in rows: o(r[0],r[1],r[2],r[3],r[4],r[5],b,r[6] if len(r)>6 else '')
    tr(trims);tm(terms)
def C(kw,nm=0): return 'Converted from the printed %d kW%s.'%(kw,' and %d N·m'%nm if nm else '')
