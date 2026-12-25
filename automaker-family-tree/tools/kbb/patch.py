# page-code patches for v234 (applied by build.py)
def patch(once):
    # an engine is new (or in its last rated year) only if no earlier (later) year of this vehicle has it: a gap in the ratings is not a launch
    once("const isNew=y>first&&years.includes(y-1)&&!prev.has(eid),isLast=y<last&&years.includes(y+1)&&!next.has(eid);",
         "const isNew=y>first&&years.includes(y-1)&&!prev.has(eid)&&!years.some(z=>z<y&&engAt(rows,z).has(eid)),isLast=y<last&&years.includes(y+1)&&!next.has(eid)&&!years.some(z=>z>y&&engAt(rows,z).has(eid));")
