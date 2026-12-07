# Tow ratings by configuration

These files add a "Towing by configuration" list to each engine card's **Details, towing & sources** drop-down. The list sits under the rating entry for the selected year. It shows every cab, bed or wheelbase, and drive combination the source lists for that engine, with its trims and tow rating.

Going back to a finished vehicle takes three steps:

1. Drop one raw TSV per source page into `data/tow/raw/`.
2. Add one line per file to `pages.tsv`, and one line per new engine label to `engine-map.tsv`.
3. Run the build.

You never edit the page by hand.

```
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

### `data/tow/pages.tsv`

Columns: `file  key  year  cab`. `key` is the site's vehicle key (`gid|Brand|Model`, as in `#vehicle/...` links).

### `data/tow/engine-map.tsv`

Columns: `key  years  source  label  engines  note`.

- `years`: `2021` or `2019-2024`.
- `source`: `cars` or `kbb`.
- `label`: the engine text exactly as it appears in the raw file.
- `engines`: the site engine ids (`header [data-xe]` on each card) joined with `|`.
- `note`: shown under the list whenever that label's rows are shown. Start it with `Sources differ:` to have it shown as a **Differ:** note.

To list the engine ids for every year of a vehicle, run the scratch helper `engids.js` or read `[data-xe]` in the page.

## Getting the raw rows (agent recipe)

cars.com and kbb.com block scripted access. **Use WebFetch only.** Do not use curl, Playwright or any browser automation, and do not work around the blocking.

WebFetch returns a model's reading of the page, not the raw HTML. So ask for every row, then check the count against the page's own FAQ, which says "N trims with M styles". If the count is off, fetch again with a different prompt.

Prompt template for a general-purpose agent (one agent can do about 8 pages):

> For each URL below, use WebFetch only (no curl, Playwright or browser automation: these sites block bots, and that must not be worked around). Read the trim/style comparison table. Write one TSV per page to `/home/user/Research-/automaker-family-tree/data/tow/raw/<slug>-<year>.tsv` with the header lines `# source: cars.com`, `# url: <url>`, `# page_year: <year the page shows>`, `# complete: yes|no`, then a tab-separated header `title engine drivetrain payload towing` and one row per style, with every value copied exactly as shown (`N/A` if the page shows N/A or nothing). Check the row count against the page FAQ ("N trims with M styles"). If it differs, fetch again with a different prompt, and set `complete: no` if you still can't get every row. If a page has no towing column or does not exist, write no file and say so. Report per file: row count, FAQ count, distinct engine labels with row counts, and any failures.

After the files land:

1. Add them to `pages.tsv`.
2. Run `report`. Every new label shows up under PROBLEMS.
3. Map each one in `engine-map.tsv`, then run `report` again and run `build`.
