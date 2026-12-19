# Tow ratings by configuration

These files add a "Towing by configuration" list to each engine card's **Details, towing & sources** drop-down. The list sits under the rating entry for the selected year. It shows every cab, bed or wheelbase, and drive combination the source lists for that engine, with its trims and tow rating.

Going back to a finished vehicle takes three steps:

1. Drop one raw TSV per source page into `data/tow/raw/`.
2. Add one line per file to `pages.tsv`, and one line per new engine label to `engine-map.tsv`.
3. Run the build.

You never edit the page by hand.

```
python3 tools/tow_build.py sync                    # register new raw files (<prefix>-<year>.tsv; prefixes in data/tow/slugs.tsv) in pages.tsv
python3 tools/tow_build.py report                  # coverage per vehicle-year + PROBLEMS (unmapped labels, year mismatches, missing files)
python3 tools/tow_build.py show 'gm|GMC|Sierra 1500' 2021   # parsed rows for one vehicle-year
python3 tools/tow_build.py build                   # inject data + UI into automaker-family-tree.html (idempotent)
```

`build` replaces two scripts before `</body>`: `tow-config-data` (the `window.TOW_CONFIGS` data) and `tow-config-ui` (copied from `tools/tow_ui.js`). Run `report` until it prints no PROBLEMS, then run `build`.

## Files

### `data/tow/raw/<name>.tsv`

Each file holds one source page. Values are copied as the page shows them. Lines starting with `#` are metadata:

```
# source: cars.com            (or kbb)
# url: https://www.cars.com/research/gmc-sierra_1500-2021/
# page_year: 2021
# complete: yes               (no = the copy that was read stopped early; the UI says so)
# trim mapping inferred from ...   (KBB only: how columns were matched to trims; the UI shows it)
```

The column headers depend on the source:

- **Cars.com** trim table: `title  engine  drivetrain  payload  towing`.
  - `title` is the style name as printed, for example `4WD Crew Cab 157" AT4` or `XL 2WD SuperCab 8' Box`. The build reads the cab, bed or wheelbase, drive and trim from it.
- **KBB** spec table: `col  trim_guess  engine  drivetrain  bed_length  towing  payload`.
  - Each KBB page covers one cab, so give that cab in the `cab` column of `pages.tsv`.

Write `N/A` or `-` when the page shows no figure. The UI shows "not listed" for those.

Cars.com lists only each trim's **standard** engine, and it uses generic labels ("Gas V8", "Twin Turbo Regular Gasoline V-6"). When a label could mean more than one engine card, map it to every card it could be and add a note that says so.

- **Engine-specific table** (GM trailering guides and charts, articles): `engine  cab  bed  drive  axle  trim  towing`. Add `# source name:` (the link text), `# table: towing table` and `# basis:` lines. A cab of the form `TC10543` is shown as "GM model TC10543".

### `data/tow/pages.tsv`

Columns: `file  key  year  cab  skip  basis`.

- `key`: the site's vehicle key (`gid|Brand|Model`, as in `#vehicle/...` links). `sync` fills this from `slugs.tsv`.
- `skip`: if non-empty, the page is left out, and the reason appears in `report`.
- `basis`: one plain sentence shown under the list, saying what the figures are.

A page with no tow figure on any row is left out automatically. That vehicle-year keeps its older one-line summary.

### Which sources work for which trucks

- **Ford and Ram:** Cars.com trim tables give each trim's figure with its listed standard engine. They are usable.
- **GM (Sierra, Silverado):** Cars.com and KBB print each style's *top* rating with any engine it can have, not the listed engine. For example, the 2021 Sierra "V6" rows reach 9,900 lb, while GM's 2021 chart rates the V6 at 7,400–7,800 lb. Those pages are kept in `raw/` but skipped. For GM, use GM's trailering guides, charts or brochures (`gmtt-*` files), or a Cars.com editorial article that ties figures to engines.
- **Blocked sources:** GM Authority and some gm.com PDFs refuse automated fetches. Don't work around that. Use another copy (dealer-hosted GM PDFs have worked) or leave the year out.
- **Toyota (v223):** Cars.com has per-style Tacoma figures for 2014–26, but 2010–13 show "N/A" on every row. For 2014–17 its V6 rows give the rating *without* the V6 Tow Package (3,500 lb); `pages.tsv` says so on each year, and Toyota's own brochures (research batch 29) give the packaged figures. The 2024–26 tables leave out the i-FORCE MAX hybrid. The 4Runner (2010–26) and Sequoia (2010–26) pages have no towing column at all, so don't send agents to them. Toyota's own PDFs on toyota.com, toyotacertified.com and the dealereprocess CDN returned 403 in v223. Copies that worked: xr793.com brochure mirrors, a dealer-hosted S3 copy (2017 Tundra) and the engage.toyota.com source book (2026 Tundra).
- **Agent scratch space:** give each agent its own scratch folder. In v172, two agents sharing `/tmp/claude-0/s` wrote F-150 rows into Ram files. A cross-check against each model's trim names caught it.

### `data/tow/rowreview.tsv` (v221)

Columns: `file  title  action  reason`. The title is the style name exactly as in the raw file.

- `drop`: the row is left out. Use it for a figure that doesn't fit the listed engine, after a second read confirms the page prints it (2024 Ram 2500/3500 gas rows with diesel-level towing).
- `note`: the reason is added to the row's note.

`report` lists an entry whose title matches no row in its file.

A title starting `re:` (v223) is a regular expression matched against `title @ drivetrain`. One line can then cover a style's regional copies, or only one drivetrain of a style whose name is the same for 2WD and 4WD. Example: `re:Limited Double Cab 5' Bed V6 AT \((GS|SE|Natl)\) @ Rear Wheel Drive`.

### Regional copies (v223)

Cars.com lists each Toyota style once per distribution region: `(Natl)`, `(GS)` for Gulf States and `(SE)` for Southeast. When the copies agree on everything else, the build merges them into one row without the suffix. Copies that disagree keep it. This cut the injected rows from 14,824 to 13,703 without dropping any configuration.

### Fact-checking a table against its sources: `tools/tow_verify.py` (v223)

`python3 -I tools/tow_verify.py CSV --src URL_PREFIX=FILE [--src ...] [--rows]`

This works on a research CSV (`towing_lb`) or on an outside table such as an uploaded atlas (`config_max_tow_lb`, `model`, `grade`). For each row, the tool looks for the tow figure on the page the row cites (`#page=N`) in a local copy of the source (a PDF via `pdftotext -layout`, or a text file). Each row gets one of these grades:

- `line`: the figure is on a line that also names the row's engine. Where the line holds 4x2/4x4 pairs, the figure is in the row's drive slot.
- `col`: the figure sits in a spec-matrix column whose stacked header names the engine, the drive, the grade and hybrid or not (Toyota source books).
- `slot?`: the figure is on an engine line, but in the other drive slot.
- `page`: the figure appears somewhere on the cited page, but no engine line or column header ties it to the row.
- `doc`: the figure appears only on another page of the same document.
- `miss`: the figure doesn't appear in the document.
- `nosrc`: there is no local copy of the source.

The tool prints a per-source table and the share of rows confirmed at row level. `--rows` lists every row that isn't confirmed. Keep fetched PDFs in their own folder, and run the tool with `-I`.

In v223, Toyota research batch 29 scored 177/178 at row level. The one exception is on a page whose column header sits at the foot of the page before, and it was checked by hand. In the uploaded atlas, 78 of the 99 rows whose source could be fetched were confirmed at row level; the other 21 rest on a dealer page that groups configurations. The remaining 489 rows cite pages that returned 403/404 or sit on hosts we don't fetch.

### `data/tow/engine-map.tsv`

Columns: `key  years  source  label  engines  note`.

- `years`: `2021` or `2019-2024`.
- `source`: `cars` or `kbb`.
- `label`: the engine text exactly as it appears in the raw file.
- `engines`: the site engine ids (`header [data-xe]` on each card) joined with `|`.
- `note`: shown under the list whenever that label's rows are shown.
- `engines` can also pick by style name (v222): `title: 4\.6L=toyota:1urfe ; 5\.7L=toyota:3ur` puts each row on the card whose regular expression matches its title (on every listed card when none matches). The Tundra 2014–21 V8 rows use it.
- Drive: when Cars.com's drivetrain column says front- or all-wheel drive, that wins over the 4x2 / 4x4 in the title (Ridgeline). Start it with `Sources differ:` to have it shown as a **Differ:** note.

To list the engine ids for every year of a vehicle, run `node tools/tow_engids.js 'gm|GMC|Sierra 1500'`.

## Getting the raw rows (agent recipe)

cars.com and kbb.com block scripted access. **Use WebFetch only.** Do not use curl, Playwright or any browser automation, and do not work around the blocking.

WebFetch returns a model's reading of the page, not the raw HTML. So ask for every row, then check the count against the page's own FAQ, which says "N trims with M styles". If the count is off, fetch again with a different prompt.

Prompt template for a general-purpose agent (one agent can do about 8 pages):

> For each URL below, use WebFetch only (no curl, Playwright or browser automation: these sites block bots, and that must not be worked around). Read the trim/style comparison table. Write one TSV per page to `/home/user/Research-/automaker-family-tree/data/tow/raw/<slug>-<year>.tsv` with the header lines `# source: cars.com`, `# url: <url>`, `# page_year: <year the page shows>`, `# complete: yes|no`, then a tab-separated header `title engine drivetrain payload towing` and one row per style, with every value copied exactly as shown (`N/A` if the page shows N/A or nothing). Check the row count against the page FAQ ("N trims with M styles"). If it differs, fetch again with a different prompt, and set `complete: no` if you still can't get every row. If a page has no towing column or does not exist, write no file and say so. Report per file: row count, FAQ count, distinct engine labels with row counts, and any failures.

After the files land:

1. Add them to `pages.tsv`.
2. Run `report`. Every new label shows up under PROBLEMS.
3. Map each one in `engine-map.tsv`, then run `report` again and run `build`.

## Research CSVs (outside research AI)

The research AI works from `request/tow-models.csv` and `request/RESEARCH-BRIEF.txt` and returns one CSV per batch, one row per rating:
`site_key,model_year,engine,cab,bed,drive,axle,trim_or_package,towing_lb,source_name,source_url,notes`.

1. **Spot-check first.** Open a few random rows' sources and compare the figures (v173 checked Nissan's 2008 towing guide, the 2016 Titan manual and the 2008 Avalanche manual). Large PDFs come back from WebFetch as a saved file: run `pdftotext -layout` on it in its own scratch folder.
2. Copy the CSV unchanged to `data/tow/research/batch-NN-<name>.csv`.
3. Cache the vehicles' engine cards: `node tools/tow_cards.js 'nissan|Nissan|Titan' ...` (writes `data/tow/engine-cards.json`).
4. Run `report`. Then fix each PROBLEM:
   - **Note not in `notes.tsv`:** add a line to `research/notes.tsv` (`raw  basis  note`). `raw` is the CSV note exactly. `basis` is one plain sentence about what the figures are, shown once under the source's list. `note` is shown on the cards whose rows carry it. Start it with `Sources differ:` to show it as **Differ:**.
   - **Engine not matched:** engines are matched to the year's cards by displacement (`5.3L`, `5.6-liter`, GM `5300`) and fuel (diesel or not), then by RPO code (`LC9`, `L76`). If that finds none or several, add an `engine-map.tsv` line with source `research` and the CSV's engine text as `label`.
   - **A row shouldn't be shown** (a source's typo, an engine the site has no card for that year): add it to `research/review.tsv` with the reason.
5. Run `build`.

Rows from one document (same `source_name` without its "p. NN", same URL without `#page=`) become one list. When two documents share a name (separate cab press kits), the list names the cab. When several source engine labels land on one card (2009 Avalanche 5.3L, LC9, LMG and Flex Fuel), each row names its label. Rows for a year the site's lineup doesn't have are held; `report` lists them as `held`.

### More review tools (v174)

- `research/sources.tsv`: `source` (a regular expression searched in `source_name`), `basis`, `note`. Use it for a sentence about a whole document, or a Differ note on every row from it.
- `research/notes.tsv`: a `raw` starting `re:` is a regular expression for the whole notes cell. The `trim` column adds text to the row's trim line (`GCWR \1 lb`).
- `research/review.tsv`: `action` is `drop` (left out; reason kept for the record) or `note` (the reason is shown on the card). `(none)` in a field matches a blank cell.
- `engine-map.tsv` research line with engines `-`: hold that label (for example, a Classic-body engine on a year whose site lineup has only the new body).
- Rows whose engine has no card that year are held, not errors; `report` lists them under HELD.
- Twin trucks (Silverado/Sierra) make a quick check: their charts should agree row for row, so compare the two and look closely at any row that differs.

### More review tools (v175)

- `notes.tsv` clause matching: if the whole notes cell has no row, it is split into clauses (at `; ` and at sentence ends, not after "p."/"pp.") and each clause is looked up on its own. Clauses with no row are listed under PROBLEMS as "note clause not in research/notes.tsv". A row with all columns blank ignores that clause.
- `review.tsv` fields take `re:` (a regular expression search) as well as exact values, `(none)` and blank. The `source` field is a substring of `source_name`.
- `review.tsv` action `map <ids>` assigns the row's engine card(s) (`gm:lq4`, `gm:lm7|gm:ho5300`); `map -` holds it. Use it for engines the label alone can't place (1500HD 6.0L = LQ4, SS / Denali / C3 6.0L = LQ9).
- A note about one configuration (a Differ between the twins, say) belongs in a `review.tsv` `note` row matched on that configuration, not in `notes.tsv`: a `notes.tsv` note applies to every row whose cell carries the clause, and the research AI often repeats a clause across a whole page.
- One manual split across two hosts (or page anchors) is merged into one block when the source name and cab sets match.
- `review.tsv` action `set <lb>` replaces a misread figure. Use it only after reading the figure on the source itself (render the page if the text layer is unclear), and say so in the reason.
- Heavy-duty charts: only conventional (ball-hitch) columns are imported; fifth-wheel / gooseneck columns are left out. `DRW` in a notes cell shows as "dual rear wheels"; `SRW` shows nothing. GVWR and wheel sizes go on the trim line like GCWR.
- RPO codes in an engine label decide the card when the candidate cards are RPO-named (`gm:lbz`): a label naming LMM is held if the year has no LMM card, instead of falling back to the other 6.6L card. Cards with descriptive ids (`gm:gen4vortec53`) still match by displacement.
- Rows that share a configuration and tow figure are shown once, with each variant's trim text on its own line ("or …").
- When WebFetch can't read a PDF because it is over 10 MB (not because the site refused), it can be downloaded directly and read with `pdftotext -layout`; `pdftoppm -r 300` renders a page to check a figure. Never do this for a site that refused (403).
- `tools/tow_cards.js` records the lineup years the site shows through the twin truck (`_twin` in `engine-cards.json`). Those cards have no sources drop-down, so their research rows are held with that reason (Sierra 2000, 2004, 2006, 2027).

### Checking a whole chart by word position (v180)
- `pdftotext -f N -l N -bbox guide.pdf page.html` gives each word's box. `tools/tow_wordgrid_check.py` (written for Ford's 2011–13 F-150 charts) takes the column centres from the 13 wheelbase headers, puts every figure in its nearest column, and compares figures, GCWRs and footnote packages with the research CSV. Stacked cells ('11,100(3)/11,000(2)') straddle two text lines; read those on the rendered page.
- Ford footnotes such as "(6) Conventional weight rating, 11,000-lb. 5th-wheel weight rating" mean the printed figure is the conventional one.
- Bed values like `145" Wb` render as '145-inch wheelbase' (`bed_of`).

### Transcriptions and Ford chart layouts (v181)
- A dealer or editorial transcription of a GM order guide (DieselTrucks.ca 2025, Carter Chevrolet 2027) is accepted only with a source note saying so; where GM's own chart for the same year can be read, prefer it and compare.
- Ford's 1999 guide prints the F-150 chart across a two-page spread, and `pdftotext -layout` scrambles it: render the page (`pdftoppm -r 150`) and read the image.
- Ford's 2002–03 Super Duty charts give F-350 figures for SRW; sources.tsv notes that the F-250 can be 100–200 lb higher (2002) or within 100 lb (2003).
- WebFetch saves PDFs under arbitrary names: match them to URLs by the byte size from a `curl -sIL` HEAD check.

### Super Duty charts by text layer (v182)
- Ford's 2000–01 Super Duty charts have a clean text layer: each data line is `engine axle GCWR` then 18 cells (Regular Cab, SuperCab, Crew Cab × F-250 4x2 / 4x4, F-350 4x2 SRW / DRW, 4x4 SRW / DRW), with '–' for combinations not offered. Match on the `axle GCWR` pattern anywhere in the line, because a two-page spread puts other text before it. The 2004–05 charts must be read from the rendered page.
- A new engine card (`addRows` plus an entry in the engine list) makes held research rows attach on the next `tow_cards.js` run; v182's `gm:l8s` released the 24 held 2027 gas rows.

### Years whose source can't be read (v185)
- Where a guide link is dead (Ford's 2021 and 2022 guides return 404), compare the rows with the nearest checked year by configuration; report how many match and what changed, and say the year is unchecked.
- An odd figure that can't be checked (a GCWR of 11,607 lb where every other chart says 11,600) keeps the research value and gets a `review.tsv` `note` row saying so, rather than a silent correction.
- `review.tsv` rows with a blank `model_year` match every year; widen a wording row that way once the same text turns up in another year.

### Package text and repeated clauses (v184)
- A `review.tsv` row with the action `trim <text>` replaces the research row's `trim_or_package` (use `(none)` in that column to match a blank one). Use it when the row leaves out a package the source requires, such as GM's Trailering Package (Z82), or to reword odd text ("SRW; Unmarked tire rating" → "SRW, standard tires").
- The trim is built from the package text, the axle and the trims mapped from notes, split on commas; a clause that appears twice (a GCWR given in both the trim and the notes) shows once.
- Where GM's own hosts refuse, check GMC rows against the Chevrolet twin's charts (Colorado for Canyon), and read the footnotes: a package footnote can cover more cells than the research row marks.

### Super Duty 2006–17 charts (v183)
- From 2008 the chart's SRW columns are shared: check the guide's note for whose figure is printed (F-350 in 2006–07, F-250 in 2008–11) and keep only that model's rows.
- Rows printed without an axle ratio (a second GCWR line) belong to the axle above them; check odd cases on the rendered page (`pdftotext -bbox` gives each word's position).
- The 2017 charts have weight-carrying and weight-distributing columns for each cab / wheelbase / box; research rows take the distributing figure, and footnoted tire alternates ("13,100/13,000(1)") become separate rows with the tire size in the trim.

### More review tools (v179)
- A `review.tsv` row with a blank `site_key` matches every truck. Give each row a site key (or a `re:` pattern such as `re:1500`) so it can't hide rows from another truck. (A 2006 1500 row had been hiding the 2006 2500HD 6.0L Crew Cab rows.)
- Scanned guides (GM Canada 2004 / 2006) have no text layer: WebFetch saves the PDF, and `pdftoppm -f 10 -l 10 -r 100` renders the chart to read.
- Where a source's host refuses automated fetches (GM's manual host, chevrolet.com, gmc.com, device.report), check its rows against neighbouring years or another edition that can be read, such as the 2025 Chevrolet guide for 2024, or GM's Special Applications sheet for the 2005 manuals.
