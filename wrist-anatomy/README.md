# Wrist and hand

An interactive 3D right wrist and hand for people with no anatomy background, made for iPhone.

Run it: `cd web && python3 -m http.server`, then open the address it prints. (It needs a server because it loads its own files.)

- **Look at parts**: turn layers on or off, use a quick pick such as "Ligaments + tendons", or filter by wrist, thumb, fingers and side. Tap a part to read about it.
- **See it move**: nine movements with a slider. Muscles at work glow, and straps that hold the joint back light up.

Check it: `node tests/check.js`

## Rebuild the model
1. Get Z-Anatomy's `Startup.blend` and, from BodyParts3D 4.0, `isa_BP3D_4.0_obj_99.zip` and `isa_element_parts.txt`. Put the last two in a data folder.
2. `pip install bpy numpy scipy trimesh fast-simplification embreex mapbox_earcut networkx`
3. `python pipeline/1_extract.py Startup.blend DATA/z.pkl`, then `2_merge.py DATA`, `3_build.py DATA web`, `4_poses.py web`

## What is simplified
- One body's hand. Nerves, vessels and the palm's fascia sheet are left out, and forearm rotation is not animated.
- Shaped by us from published descriptions: long and short radiolunate ligaments, A1 to A5 pulleys, scapholunate and lunotriquetral links.
- Measured averages: scaphoid and lunate share of bending (Wolfe 2000), row share of side tilt (Kaufmann 2005).
- Illustrative: how far the first row tips during side tilt (its direction is sourced), the triquetrum's share, the first row's reduced movement in a dart throw, and up to 3.5 mm of settling at the radius.
- Tendons bend with the hand. Their sliding is shown by moving light.
- For learning only, not diagnosis.

## Sources and licence
Facts: listed with links in `web/anatomy.json` and on the page under About.

Shapes (`web/model-data.json`, `web/model.json`) are adapted from:
- Z-Anatomy, the libre 3D atlas of anatomy, CC BY-SA 4.0, https://www.z-anatomy.com
- BodyParts3D, © The Database Center for Life Science licensed under CC Attribution-Share Alike 2.1 Japan, https://lifesciencedb.jp/bp3d/

Changes: trimmed, smoothed, split into layers, re-thickened, given joints. The adapted model is shared under CC BY-SA 4.0.
