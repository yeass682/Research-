# Upper Bhadra Lift Network (3D)

Interactive 3D model of Karnataka's Upper Bhadra Project: the Tunga lift, Bhadra reservoir, the two Stage-2 pump houses, the Ajjampura tunnel, and the Chitradurga, Tumkur and Jagalur branch canals. The land is drawn as a translucent contoured surface so the canals, rising mains and tunnels show through it.

- `index.html` + `data.json`: the viewer (Three.js). Serve the folder over HTTP (for example `python3 -m http.server`) and open `index.html`.
- `tools/`: scripts that built `data.json` from AWS Terrain Tiles (elevation) and OpenStreetMap (canals, reservoirs, tanks, rivers via Overpass).
  `dem.py` fetches the elevation grids and `build.py` assembles terrain, hydraulic levels, terrain-derived approximate routes and the profile.

Confidence levels used in the model:
- Mapped: the Stage-2 canal and the Chitradurga Branch come from OpenStreetMap geometry. The two Stage-2 pump houses (hall, forebay, rising mains, delivery cistern, switchyard) were traced from Esri World Imagery and their levels checked against the elevation tiles.
- Reported: lift heights, lengths, areas and status come from VJNL, news reports and the 2015 project note. These are cited in the Sources tab.
- Approximate: the Tunga lift, Tumkur Branch and Jagalur Branch alignments are not in open data. They were routed along the terrain.
- Illustrative: tank-filling pipe networks connect real OSM tanks to the canal, to show how the last mile works.

Pump-station models are drawn at real footprint size, with heights following the vertical exaggeration. Open one from the Info tab ("See the pumps up close") or by tapping a pump house. The Last mile tab explains how the water reaches people: through tanks and wells, drip outlets, and drinking-water taps fed from Vani Vilas Sagar.
