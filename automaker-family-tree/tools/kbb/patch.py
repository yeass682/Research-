# page-code patches for v236 (applied by build.py)
import json
def patch(once):
    once('[1957,1960,"The F-100 continued in these years, but no source read so far gives checked engine ratings for them.",','[1957,1957,"All-new third generation, with a wider front body and the smooth-sided Styleside bed.",')
    A={'ford|Ford|F-100':{'g':[["1953–56","First F-100","A new cab in 1953, and a wraparound windshield for 1956."],["1957–60","Third generation","The Styleside bed, and factory four-wheel drive for 1959."],["1967–72","Fifth generation","Squared-off styling and the Ranger trim."],["1973–79","Sixth generation","The SuperCab arrived for 1974 and the F-150 for 1975."],["1980–83","Seventh generation","The F-100 ended with 1983."]]},
     'gm|Chevrolet|Task Force':{'note':"V8 ratings are listed for 1955 and 1958, the years a source prints them. Horsepower is gross."},
     'gm|Cadillac|Fleetwood':{'s':"Cadillac's finest large cars, sold under one name from the 1940s to 1996. For most of that time Fleetwood meant the long Sixty Special sedan and the Series 75 limousine. A front-wheel-drive Fleetwood followed in 1985, and a last big rear-wheel-drive sedan in 1993.",
       'g':[["1949–64","Series 60 Special and Series 75",""],["1965–76","Sixty Special","A 133 in wheelbase, with Brougham, d'Elegance and Talisman versions."],["1977–86","Fleetwood Brougham","Downsized, still rear-wheel drive."],["1985–92","Front-wheel drive","Related to the DeVille."],["1993–96","Last rear-wheel-drive sedan","5.7L V8, 185 then 260 hp."]]},
     'gm|Cadillac|DeVille':{'note':"Horsepower is gross through 1971 and net from 1972. The Northstar V8 came first in the 1994 Concours and became standard for 1996."}}
    once("\nfunction aboutHTML","\n(function(A){for(const k in A)Object.assign(VEH_ABOUT[k],A[k]);})(%s);\nfunction aboutHTML"%json.dumps(A,ensure_ascii=False))
