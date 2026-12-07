#!/usr/bin/env python3
"""Per-configuration tow ratings: build, inject and report.

Data lives in automaker-family-tree/data/tow/ :
  raw/*.tsv        one file per source page, copied verbatim (see README-tow.md for the format)
  pages.tsv        which vehicle key and model year each raw file belongs to
  engine-map.tsv   which site engine id(s) each source engine label means, per vehicle and year range

Usage:
  python3 tools/tow_build.py sync                   # register new raw files in pages.tsv (names <prefix>-<year>.tsv, prefixes in slugs.tsv)
  python3 tools/tow_build.py report                 # coverage worklist + unmapped engine labels, no changes
  python3 tools/tow_build.py build [page.html]      # inject data + UI into the page (idempotent)
  python3 tools/tow_build.py show KEY YEAR          # print the parsed rows for one vehicle-year
"""
import csv, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data', 'tow')
PAGE = os.path.join(ROOT, 'automaker-family-tree.html')
UI_JS = os.path.join(ROOT, 'tools', 'tow_ui.js')


def rows_of(path):
    """Read a TSV with '#' comment lines; returns (meta dict, list of dict rows)."""
    meta, rows, header = {}, [], None
    with open(path, encoding='utf-8') as f:
        for line in f:
            line = line.rstrip('\n')
            if not line.strip():
                continue
            if line.startswith('#'):
                m = re.match(r'#\s*([\w ]+?)\s*:\s*(.*)$', line)
                if m:
                    meta[m.group(1).strip().lower()] = m.group(2).strip()
                continue
            cells = line.split('\t')
            if header is None:
                header = [c.strip().lower() for c in cells]
                continue
            rows.append({h: (cells[i].strip() if i < len(cells) else '') for i, h in enumerate(header)})
    return meta, rows


def num(v):
    m = re.search(r'(\d{1,3}(?:,\d{3})+|\d{3,6})\s*(?:lbs?\.?)?', v or '')
    return int(m.group(1).replace(',', '')) if m else None


CAB = [(r'\bReg(?:ular)?\.?\s*Cab\b|\bSingle Cab\b', 'Regular cab'), (r'\bSuper\s?Cab\b', 'SuperCab'), (r'\bSuper\s?Crew\b', 'SuperCrew'),
       (r'\bDouble Cab\b', 'Double cab'), (r'\bExt(?:ended)?\.?\s*Cab\b', 'Extended cab'), (r'\bQuad Cab\b', 'Quad Cab'),
       (r'\bMega Cab\b', 'Mega Cab'), (r'\bCrew\s?Max\b', 'CrewMax'), (r'\bKing Cab\b', 'King Cab'), (r'\bAccess Cab\b', 'Access Cab'),
       (r'\bXtra\s?Cab\b', 'XtraCab'), (r'\bCrew Cab\b', 'Crew cab'), (r'\b4dr\b|\b2dr\b', None)]
DRIVE = [(r'\be4WD\b', '4WD'), (r'\b4WD\b|\b4x4\b|\bFour Wheel Drive\b', '4WD'), (r'\b2WD\b|\b4x2\b', '2WD'), (r'\bAWD\b|\bAll Wheel Drive\b', 'AWD'),
         (r'\bRWD\b|\bRear Wheel Drive\b', 'RWD'), (r'\bFWD\b|\bFront Wheel Drive\b', 'FWD')]


def feet(f, inch=0.0):
    """6.5, 0 -> '6 ft 6 in' ; 5, 7 -> '5 ft 7 in' ; 8, 0 -> '8 ft'"""
    tot = round(float(f) * 12 + float(inch or 0))
    a, b = divmod(tot, 12)
    return '%d ft' % a + (' %d in' % b if b else '')


def ft(s):
    """5'7" -> 5 ft 7 in ; 6.5' -> 6 ft 6 in"""
    m = re.match(r"(\d+(?:\.\d+)?)'\s*(?:(\d+(?:\.\d+)?)\")?", s)
    if not m:
        return s
    return feet(m.group(1), m.group(2) or 0)


def parse_title(title, drivetrain=''):
    t = ' ' + re.sub(r'\*[^*]*\*', ' ', title) + ' '
    out = {'cab': '', 'bed': '', 'wb': '', 'drive': '', 'chassis': False}
    for rx, name in CAB:
        m = re.search(rx, t, re.I)
        if m:
            if name and not out['cab']:
                out['cab'] = name
            t = t[:m.start()] + ' ' + t[m.end():]
    m = re.search(r"(\d+(?:\.\d+)?'\s*(?:\d+(?:\.\d+)?\")?)\s*(?:Box|Bed)\b", t)
    if m:
        out['bed'] = ft(m.group(1)) + ' bed'
        t = t[:m.start()] + ' ' + t[m.end():]
    else:
        m = re.search(r'\b(\d+(?:\.\d+)?)\s*(?:ft\.?|feet)\s*(?:Box|Bed)?\b', t, re.I)
        if m:
            out['bed'] = feet(m.group(1)) + ' bed'
            t = t[:m.start()] + ' ' + t[m.end():]
    m = re.search(r'\b(\d{2,3}(?:\.\d)?)"\s*CA\b', t)
    if m:
        out['chassis'] = True
        t = t[:m.start()] + ' ' + t[m.end():]
    m = re.search(r'\b(\d{3}(?:\.\d)?)"\s*(?:WB)?', t)
    if m:
        out['wb'] = m.group(1).replace('.0', '') + ' in WB'
        t = t[:m.start()] + ' ' + t[m.end():]
    for rx, name in DRIVE:
        m = re.search(rx, t, re.I)
        if m:
            if not out['drive']:
                out['drive'] = name
            t = t[:m.start()] + ' ' + t[m.end():]
    if not out['drive']:
        for rx, name in DRIVE:
            if re.search(rx, drivetrain or '', re.I):
                out['drive'] = name
                break
    trim = re.sub(r'\s+', ' ', re.sub(r'\b(?:w/|with)\s*$', '', t)).strip(' ,-/')
    out['trim'] = trim
    return out


CABN = {'regular cab': 'Regular cab', 'double cab': 'Double cab', 'crew cab': 'Crew cab', 'extended cab': 'Extended cab'}


def load_index():
    _, pages = rows_of(os.path.join(DATA, 'pages.tsv'))
    _, emap = rows_of(os.path.join(DATA, 'engine-map.tsv'))
    return pages, emap


def years_of(spec):
    a, _, b = spec.partition('-')
    return int(a), int(b or a)


def map_engine(emap, key, year, label, source):
    hits = []
    for m in emap:
        if m['key'] != key or m.get('source', 'cars') != source:
            continue
        y1, y2 = years_of(m['years'])
        if y1 <= year <= y2 and m['label'] == label:
            hits.append(m)
    return hits[0] if hits else None


def collect(pages, emap):
    data, problems, cover = {}, [], []
    for p in pages:
        if p.get('skip'):
            cover.append((p['key'], int(p['year']), 'skip', 0, 0, 0, 'left out: ' + p['skip'][:60]))
            continue
        path = os.path.join(DATA, 'raw', p['file'])
        if not os.path.exists(path):
            problems.append('missing file ' + p['file'])
            continue
        meta, rows = rows_of(path)
        key, year = p['key'], int(p['year'])
        source = meta.get('source', 'cars.com').lower().replace('.com', '').strip()
        url = meta.get('url', '')
        if meta.get('page_year') and meta['page_year'][:4] != str(year):
            problems.append('%s: page_year %s != %d' % (p['file'], meta['page_year'], year))
        if not any(num(r.get('towing', '')) for r in rows):
            # the page lists no tow figure at all: leave it out so the older one-line summary keeps showing
            cover.append((key, year, source, len(rows), 0, len(rows), 'no tow figures, skipped'))
            continue
        out = []
        unm = set()
        for r in rows:
            label = r.get('engine', '')
            tow = num(r.get('towing', ''))
            if 'cab' in r:   # engine-specific table: engine cab bed drive [axle] [trim] towing
                r = {k: ('' if v in ('-', 'N/A') else v) for k, v in r.items()}
                bm = re.match(r'(\d+(?:\.\d+)?)\s*(?:feet|ft)', r.get('bed', '') or '')
                bed = feet(bm.group(1)) + ' bed' if bm else (r.get('bed', '') or '').lower()
                ax = r.get('axle', '')
                cab = r.get('cab', '')
                cab = ('GM model ' + cab) if re.match(r'^T[CK]\d{5}$', cab) else CABN.get(cab.lower(), cab)
                var = [v for v in re.findall(r'\b(\d+-speed|YK9)\b', label)]
                cfg = {'cab': cab, 'bed': bed, 'wb': '', 'drive': r.get('drive', ''), 'chassis': False,
                       'trim': ', '.join(x for x in [r.get('trim', '')] + var + [(ax + ' axle') if ax else ''] if x)}
            elif source == 'kbb':
                bm = re.match(r'(\d+(?:\.\d+)?)\s*(?:feet|ft)', r.get('bed_length', '') or '')
                trim = re.sub(r'\s*(?:Pickup|Chassis)\b.*$', '', r.get('trim_guess', '')).strip()
                cfg = {'cab': p.get('cab', ''), 'bed': feet(bm.group(1)) + ' bed' if bm else '', 'wb': '',
                       'drive': r.get('drivetrain', ''), 'chassis': False, 'trim': trim}
            else:
                cfg = parse_title(r.get('title', ''), r.get('drivetrain', ''))
                cfg['trim'] = cfg['trim'] or 'Base trim'
            if label in ('', '-', 'N/A') and tow is None:
                continue
            m = map_engine(emap, key, year, label, source)
            if not m:
                unm.add(label)
                continue
            ids = [x for x in m['engines'].split('|') if x]
            out.append({'e': ids, 'l': label, 't': cfg['trim'], 'c': cfg['cab'], 'b': cfg['bed'] or cfg['wb'], 'd': cfg['drive'],
                        'x': 1 if cfg['chassis'] else 0, 'w': tow, 'n': m.get('note', '')})
        for u in sorted(unm):
            problems.append('%s %d %s: unmapped engine label %r' % (key, year, source, u))
        blk = data.setdefault(key, {}).setdefault(str(year), [])
        sn = meta.get('source name') or {'cars': 'Cars.com', 'kbb': 'KBB'}.get(source, meta.get('source', source))
        sw = meta.get('table') or {'cars': 'trim table', 'kbb': 'spec table'}.get(source, 'towing table')
        blk.append({'s': source, 'sn': sn, 'sw': sw, 'u': url, 'ok': meta.get('complete', 'yes'), 'inf': meta.get('trim mapping inferred from', ''),
                    'bn': ' '.join(x for x in [p.get('basis') or meta.get('basis', ''), ('GM\'s chart names each truck only by its model code (C = 2WD, K = 4WD).' if meta.get('model codes') else '')] if x), 'r': out})
        cover.append((key, year, source, len(rows), len(out), sum(1 for o in out if o['w'] is None), meta.get('complete', '?')))
    return data, problems, cover


def cmd_sync():
    _, slugs = rows_of(os.path.join(DATA, 'slugs.tsv'))
    pre = {r['prefix']: r['key'] for r in slugs}
    have = {r['file'] for r in rows_of(os.path.join(DATA, 'pages.tsv'))[1]}
    add = []
    for f in sorted(os.listdir(os.path.join(DATA, 'raw'))):
        m = re.match(r'(.+)-(\d{4})\.tsv$', f)
        if f in have or not m:
            continue
        if m.group(1) not in pre:
            print('no prefix in slugs.tsv for', f)
            continue
        add.append('%s\t%s\t%s\t\t\t\n' % (f, pre[m.group(1)], m.group(2)))
    with open(os.path.join(DATA, 'pages.tsv'), 'a', encoding='utf-8') as fh:
        fh.writelines(add)
    print('%d raw file(s) registered' % len(add))


def cmd_report():
    pages, emap = load_index()
    data, problems, cover = collect(pages, emap)
    print('%-34s %4s %-5s %5s %6s %4s %s' % ('vehicle', 'year', 'src', 'rows', 'mapped', 'N/A', 'complete'))
    for c in sorted(cover):
        print('%-34s %4d %-5s %5d %6d %4d %s' % c)
    if problems:
        print('\nPROBLEMS')
        for p in problems:
            print(' -', p)
    return 1 if problems else 0


def block(s, sid, content):
    tag = '<script id="%s">' % sid
    new = tag + '\n' + content + '\n</script>\n'
    if tag in s:
        a = s.index(tag)
        b = s.index('</script>', a) + len('</script>\n')
        return s[:a] + new + s[b:]
    i = s.rindex('</body>')
    return s[:i] + new + s[i:]


def cmd_build(page):
    pages, emap = load_index()
    data, problems, cover = collect(pages, emap)
    for p in problems:
        print('warning:', p)
    s = open(page, encoding='utf-8').read()
    s = block(s, 'tow-config-data', 'window.TOW_CONFIGS=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';')
    s = block(s, 'tow-config-ui', open(UI_JS, encoding='utf-8').read().strip())
    open(page, 'w', encoding='utf-8').write(s)
    print('tow configs injected: %d vehicles, %d vehicle-years, %d rows' % (
        len(data), sum(len(v) for v in data.values()), sum(len(b['r']) for v in data.values() for bl in v.values() for b in bl)))


def cmd_show(key, year):
    pages, emap = load_index()
    data, problems, _ = collect([p for p in pages if p['key'] == key and p['year'] == str(year)], emap)
    for bl in data.get(key, {}).get(str(year), []):
        print('#', bl['s'], bl['u'])
        for r in bl['r']:
            print('  %-22s %-14s %-16s %-4s %-30s %s' % ('|'.join(r['e']), r['c'], r['b'], r['d'], r['t'], r['w']))
    for p in problems:
        print('problem:', p)


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] == 'report':
        sys.exit(cmd_report())
    if a[0] == 'sync':
        cmd_sync()
    elif a[0] == 'build':
        cmd_build(a[1] if len(a) > 1 else PAGE)
    elif a[0] == 'show':
        cmd_show(a[1], int(a[2]))
    else:
        print(__doc__)
