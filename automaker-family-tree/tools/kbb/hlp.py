# helpers shared by the v229 modules
import core
from core import *
T='Trim names';E='Engines & powertrain';D='Drivetrain & chassis';N='Naming & history';P='Packages & badges';BS='Body styles';CB='Cabs, beds & bodies'
NOW=2026
def on(k,wiki): core.cur=dict(key=k,kbb='',wiki=W+wiki)
def tr(L,src='w'):
    for q in L: trim(q[0],q[1],q[2],q[3],q[4] if len(q)>4 else src)
def tm(L,src='w'):
    for q in L: term(q[0],q[1],q[2],q[3] if len(q)>3 else src)
def V(key,wiki,about,note=None,rows=(),trims=(),terms=(),b='m'):
    veh(key,'',wiki,about,note)
    for r in rows: o(r[0],r[1],r[2],r[3],r[4],r[5],b,r[6] if len(r)>6 else '')
    tr(trims);tm(terms)
def C(kw,nm=0): return 'Converted from the printed %d kW%s.'%(kw,' and %d N·m'%nm if nm else '')
