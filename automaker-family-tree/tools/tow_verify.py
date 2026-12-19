#!/usr/bin/env python3
"""Fact-check a towing CSV against the pages it cites.

Works on the research CSVs in data/tow/research/ (column towing_lb) and on
outside tables such as an uploaded atlas (column config_max_tow_lb). For each
row it looks for the tow figure on the cited source page and grades the match:

  line   figure on a line that also names the row's engine (e.g. "5.7L", "V6")
         and, where the line holds 4x2/4x4 pairs, in the row's drive slot
  slot?  figure on an engine line but in the other drive slot of an "a/b" pair
  col    figure in a spec-matrix column whose header (the text stacked above
         it on the page) names the row's engine, drive and grade
  page   figure somewhere on the cited page only
  doc    figure only on another page of the same document (page reported)
  miss   figure not in the document
  nosrc  no local text for that source (blocked, not fetched)

Usage:
  python3 -I tools/tow_verify.py CSV --src URL_PREFIX=FILE [--src ...] [--rows]

FILE is a PDF (pdftotext must be installed; the page comes from the row's
"#page=N" fragment) or a plain-text copy of a web page (whole file = one page).
URL_PREFIX matches the start of the row's source_url, without the fragment.
--rows lists every row that is not a "line" or "col" match. Exit status is 0 always:
this is a report, not a gate.
"""
import csv, re, subprocess, sys, collections

def norm_num(s):
    return re.sub(r'[,\s]', '', s)

def page_texts(path):
    if path.lower().endswith('.pdf'):
        out = subprocess.run(['pdftotext', '-layout', path, '-'], capture_output=True, text=True).stdout
        return out.split('\f')
    return [open(path, encoding='utf-8', errors='replace').read()]

def engine_tokens(engine):
    e = engine or ''
    toks = set(re.findall(r'\d\.\d\s*L', e))
    toks |= {t.replace(' ', '') for t in toks}
    toks |= {t[:-1].strip() + ' L' for t in list(toks)}
    m = re.search(r'\b(V6|V8|I4|I-4|V-6|V-8)\b', e, re.I)
    if m:
        toks.add(m.group(1).upper().replace('-', ''))
    if re.search(r'\bI4\b|4-cyl|four', e, re.I):
        toks |= {'4-cyl', '4-Cyl', 'I4', 'four-cylinder'}
    if re.search(r'hybrid|i-force max', e, re.I):
        toks |= {'i-FORCE MAX', 'Hybrid', 'hybrid'}
    return {t for t in toks if t}

def nums_in(line):
    return {norm_num(x) for x in re.findall(r'\d{1,2},\d{3}|\d{4,5}', line)}

def drive_slot(drive):
    d = (drive or '').lower()
    if re.search(r'4x2|2wd|rwd|4×2', d): return 0
    if re.search(r'4x4|4wd|awd|4×4', d): return 1
    return None

PAIR = re.compile(r'(\d{1,2},?\d{3}|—|–|-)\s*/\s*(\d{1,2},?\d{3}|—|–|-)')

DRV = {0: re.compile(r'\b(RWD|4x2|2WD|4×2)\b', re.I), 1: re.compile(r'\b(4WD|4x4|AWD|4×4)\b', re.I)}

def column_ok(lines, li, pos, row, toks, slot):
    """Text stacked above character position pos (a spec-matrix column header) names the row."""
    # the nearest block of indented header lines above (data rows start with a label at the margin)
    is_head = lambda ln: re.match(r'\s{20,}\S', ln) and re.search(r'[A-Za-z]{2}', ln)
    j = li - 1
    while j >= 0 and not is_head(lines[j]):
        j -= 1
    head = []
    while j >= 0 and (is_head(lines[j]) or not lines[j].strip()):
        seg = lines[j][max(0, pos - 2):pos + 18].strip()
        if seg:
            head.insert(0, seg)
        j -= 1
    h = ' '.join(head)
    if not h or (toks and not any(t.lower() in h.lower() for t in toks)):
        return False
    hyb = bool(re.search(r'hybrid|max', row.get('engine', ''), re.I))
    if hyb != bool(re.search(r'\bMAX\b', h)):
        return False
    if slot is not None and not DRV[slot].search(h):
        return False
    g = (row.get('grade') or row.get('trim_or_package') or '').split(',')[0].strip()
    return not g or g.lower() in h.lower()

def grade(row, pages, pageno):
    fig = norm_num(row['fig'])
    toks = engine_tokens(row.get('engine', ''))
    slot = drive_slot(row.get('drive', ''))
    def check_page(txt):
        best = None
        lines = txt.split('\n')
        for li, ln in enumerate(lines):
            if fig not in nums_in(ln):
                continue
            has_eng = any(t.lower() in ln.lower() for t in toks) if toks else False
            if not has_eng:
                for m in re.finditer(r'\d{1,2},\d{3}|\d{4,5}', ln):
                    if norm_num(m.group()) == fig and column_ok(lines, li, m.start(), row, toks, slot):
                        best = 'col'
                if best != 'col':
                    best = best or 'page'
                continue
            pairs = [(norm_num(a), norm_num(b)) for a, b in PAIR.findall(ln)]
            if slot is None or not pairs or not any(fig in p for p in pairs):
                return 'line'
            if any(p[slot] == fig for p in pairs):
                return 'line'
            best = 'slot?'
        return best
    if pageno and 1 <= pageno <= len(pages):
        g = check_page(pages[pageno - 1])
        if g:
            return g, pageno
    elif not pageno:
        for i, t in enumerate(pages):
            g = check_page(t)
            if g in ('line', 'col', 'slot?'):
                return g, i + 1
        for i, t in enumerate(pages):
            if fig in nums_in(t):
                return 'page', i + 1
        return 'miss', None
    for i, t in enumerate(pages):
        if fig in nums_in(t):
            return 'doc', i + 1
    return 'miss', None

def main(argv):
    if len(argv) < 2:
        print(__doc__); return
    csv_path = argv[1]; srcs = []; show_rows = '--rows' in argv
    it = iter(argv[2:])
    for a in it:
        if a == '--src':
            k, v = next(it).split('=', 1); srcs.append((k, v))
    cache = {}
    rows = list(csv.DictReader(open(csv_path, encoding='utf-8')))
    figcol = 'towing_lb' if rows and 'towing_lb' in rows[0] else 'config_max_tow_lb'
    per = collections.defaultdict(collections.Counter); bad = []
    for n, r in enumerate(rows, 2):
        url = r.get('source_url', ''); base, _, frag = url.partition('#')
        m = re.search(r'page=(\d+)', frag); pageno = int(m.group(1)) if m else None
        r['fig'] = r.get(figcol, '')
        if 'drive' not in r: r['drive'] = ''
        hit = next((f for p, f in srcs if base.startswith(p)), None)
        if not hit:
            g, pg = 'nosrc', None
        else:
            if hit not in cache: cache[hit] = page_texts(hit)
            g, pg = grade(r, cache[hit], pageno)
        per[base][g] += 1
        if g not in ('line', 'col'):
            bad.append((n, g, pg, r))
    order = ['line', 'col', 'slot?', 'page', 'doc', 'miss', 'nosrc']
    print(f"{'source':70} " + ' '.join(f'{o:>5}' for o in order))
    tot = collections.Counter()
    for b, c in sorted(per.items()):
        tot.update(c)
        print(f'{b[-70:]:70} ' + ' '.join(f'{c[o]:>5}' for o in order))
    print(f"{'TOTAL':70} " + ' '.join(f'{tot[o]:>5}' for o in order))
    checked = sum(v for k, v in tot.items() if k != 'nosrc')
    if checked:
        ok = tot['line'] + tot['col']
        print(f'row-level confirmations (line or col): {ok}/{checked} rows with a local source ({100*ok/checked:.0f}%)')
    if show_rows:
        for n, g, pg, r in bad:
            if g == 'nosrc': continue
            desc = ' '.join(r.get(k, '') for k in ('model', 'model_year', 'cab', 'bed_ft', 'grade', 'drive', 'engine', 'equipment', 'trim_or_package') if r.get(k))
            print(f'  csv line {n}: {g:5} p{pg or "-"}  {r["fig"]}  {desc}')

if __name__ == '__main__':
    main(sys.argv)
