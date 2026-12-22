# Plan

Goal: a beginner can open this on an iPhone, see what moves the wrist and fingers, and check any part of it.

| Step | What it does | How it is kept accurate |
|---|---|---|
| 1. Reference file | `web/anatomy.json` holds every part, its plain name, medical name, job, attachments, movements and sources | The model and the page both read this one file, so they cannot disagree |
| 2. Shapes | `1_extract.py` takes the right hand from Z-Anatomy. `2_merge.py` lines up BodyParts3D with it and brings over three pieces | Fit error on ten bones is 0.15 to 0.42 mm |
| 3. Model | `3_build.py` trims the forearm, splits muscle from tendon, thickens ligaments, shapes the missing pieces and attaches everything to 22 moving bone groups | Pieces shaped by us are marked `built` and say so on the page |
| 4. Movement | `4_poses.py` solves the finger and thumb poses. `web/pose.js` moves the bones | Shares and ranges come from the papers cited in the reference file |
| 5. Page | `index.html`, `style.css`, `gl.js`, `app.js`. No outside libraries | Screenshots at iPhone sizes with `tests/screens.js` |
| 6. Checks | `node tests/check.js` | Muscles must get shorter, and straps longer, in the movements they are listed for |
