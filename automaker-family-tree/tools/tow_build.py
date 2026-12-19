#!/usr/bin/env python3
"""Per-configuration tow ratings: build, inject and report.

Data lives in automaker-family-tree/data/tow/ :
  raw/*.tsv        one file per source page, copied verbatim (see README-tow.md for the format)
  pages.tsv        which vehicle key and model year each raw file belongs to
  engine-map.tsv   which site engine id(s) each source engine label means, per vehicle and year range
  research/*.csv   rows from the outside research AI (one row per rating; format in request/RESEARCH-BRIEF.txt)
  research/notes.tsv, review.tsv   how each research note is shown; research rows held back after review
  engine-cards.json   each vehicle's engine cards per lineup year (node tools/tow_cards.js KEY...), used to match research engines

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
    # A car-based pickup (Ridgeline, Santa Cruz, Maverick) is front-drive or AWD: Cars.com's titles still say 4x2 / 4x4,
    # so the drivetrain column wins when it names front- or all-wheel drive.
    if re.search(r'\bFront Wheel Drive\b', drivetrain or '', re.I):
        out['drive'] = 'FWD'
    elif re.search(r'\bAll Wheel Drive\b', drivetrain or '', re.I):
        out['drive'] = 'AWD'
    # Toyota-style titles spell out the powertrain ('5.7L FFV V8 6-Spd AT SR'): the card already says which engine,
    # so keep only the trim (and FFV, which marks the flex-fuel version).
    t = re.sub(r'\b\d\.\dL\s+(FFV\s+)?V[68]\s+\d-Spd\s+AT\b', lambda m: ' FFV ' if m.group(1) else ' ', t)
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


def flt(v):
    v = (v or '').replace(',', '').strip()
    if not re.match(r'^\d+(?:\.\d+)?$', v):
        return None
    f = float(v)
    return int(f) if f == int(f) and '.' not in v else f


DIESEL = re.compile(r'diesel|duramax|cummins|power\s?stroke|ecodiesel', re.I)


def disp(label):
    m = re.search(r'\b(\d\.\d)\s*-?\s*(?:L\b|liter|litre)', label, re.I)
    if m:
        return m.group(1)
    m = re.search(r'\b([1-9])(\d)00\b', label)        # GM 'Vortec 5300' style
    return '%s.%s' % (m.group(1), m.group(2)) if m else None


HYBRID = re.compile(r'hybrid|eassist', re.I)


def auto_engine(cards, label, extra=''):
    """Match a research engine label to the vehicle-year's cards by displacement and fuel (diesel, hybrid), then RPO code."""
    d, dz, hy = disp(label), bool(DIESEL.search(label)), bool(HYBRID.search(label + ' ' + extra))
    if not d:
        return [], 'no displacement in label'
    c = [(i, t) for i, t in cards if disp(t) == d and bool(DIESEL.search(t + ' ' + i)) == dz and bool(HYBRID.search(t + ' ' + i)) == hy]
    if len(c) > 1:
        codes = [x.lower() for x in re.findall(r'\b(L[A-Z0-9]{2})\b', label)]
        k = [(i, t) for i, t in c if any(x in i.lower() or re.search(r'\b' + x + r'\b', t.lower()) for x in codes)]
        if len(k) == 1:
            c = k
    codes = [x.lower() for x in re.findall(r'\b(L[A-Z0-9]{2})\b', label)]
    if codes and c and all(re.fullmatch(r'gm:l[a-z0-9]{2}', i) for i, _ in c) \
            and not any(i[3:] in codes for i, _ in c):   # label names an RPO (LMM) that none of the RPO-named cards is
        return [], 'NOCARD no %s card' % '/'.join(x.upper() for x in codes)
    if not c:
        return [], 'NOCARD no %sL %s card' % (d, 'diesel' if dz else ('hybrid' if hy else 'gas'))
    if len(c) > 1:
        return [], 'several %sL cards (%s)' % (d, ', '.join(i for i, _ in c))
    return [c[0][0]], ''


def show_label(l):
    """Source engine label as shown on a row when several labels share one card: '4300 V6 (Auto)' -> '4.3L V6, automatic'."""
    l = re.sub(r'\b([1-9])(\d)00\b', r'\1.\2L', l)
    l = re.sub(r'\s*\(Auto\)', ', automatic', l)
    l = re.sub(r'\s*\(Manual\)', ', manual transmission', l)
    l = re.sub(r'\s+(\d+)[ -][Ss]peed [Aa]utomatic', r', \1-speed automatic', l)
    l = re.sub(r'\s*\((\d+)-speed automatic\)', r', \1-speed automatic', l)
    return re.sub(r'\s+(Automatic|Manual) Transmission', lambda m: ', ' + m.group(1).lower() + ' transmission', l)


def bed_of(v):
    v = (v or '').strip()
    m = re.match(r'^(Short|Standard|Long)(?: (Box|Bed))?$', v, re.I)
    if m:
        return m.group(1).capitalize() + ' ' + (m.group(2) or 'box').lower()
    if re.match(r'^(?:short wheel ?base|swb)$', v, re.I):
        return 'Short wheelbase'
    if re.match(r'^(?:long wheel ?base|lwb)$', v, re.I):
        return 'Long wheelbase'
    m = re.match(r'^(\d+(?:\.\d+)?)" ?(?:Wb|wheelbase)$', v, re.I)
    if m:                                    # Ford charts give a wheelbase, not a bed length ('145" Wb')
        return m.group(1) + '-inch wheelbase'
    m = re.match(r'^(\d+(?:\.\d+)?)\s*-?\s*(?:foot|feet|ft)\b', v, re.I)
    if m:
        return feet(m.group(1)) + ' bed'
    m = re.match(r"^(\d+(?:\.\d+)?)'\s*(?:(\d+(?:\.\d+)?)\")?$", v)
    return (feet(m.group(1), m.group(2) or 0) + ' bed') if m else v


notices = []


def collect_research(emap, data, problems, cover, only=None):
    rdir = os.path.join(DATA, 'research')
    if not os.path.isdir(rdir):
        return
    cpath = os.path.join(DATA, 'engine-cards.json')
    cards = json.load(open(cpath, encoding='utf-8')) if os.path.exists(cpath) else {}
    _, nrows = rows_of(os.path.join(rdir, 'notes.tsv')) if os.path.exists(os.path.join(rdir, 'notes.tsv')) else ({}, [])
    notes = {r['raw']: r for r in nrows if not r['raw'].startswith('re:')}
    nres = [(re.compile(r['raw'][3:]), r) for r in nrows if r['raw'].startswith('re:')]
    def one(raw):
        if raw in notes:
            return notes[raw], None
        for rx, r in nres:
            m = rx.fullmatch(raw)
            if m:
                return r, m
        return None, None
    def note_of(raw):
        """Whole-cell match first; otherwise split the cell into clauses ('; ' or '. ') and map each one.
        Returns (dict with basis/note/trim lists, list of unmatched clauses)."""
        def ex(r, m, f):
            v = r.get(f) or ''
            return m.expand(v) if (m and v) else v
        r, m = one(raw)
        parts = [(r, m)] if r is not None else []
        bad = []
        if r is None:
            for c in re.split(r';\s+|(?<! p)(?<!pp)\.\s+', raw.strip()):
                c = c.strip().rstrip('.').strip()
                if not c:
                    continue
                cr, cm = one(c)
                if cr is None:
                    bad.append(c)
                else:
                    parts.append((cr, cm))
        out = {f: [ex(r, m, f) for r, m in parts if ex(r, m, f)] for f in ('basis', 'note', 'trim')}
        return out, bad
    _, drops = rows_of(os.path.join(rdir, 'review.tsv')) if os.path.exists(os.path.join(rdir, 'review.tsv')) else ({}, [])
    _, srows = rows_of(os.path.join(rdir, 'sources.tsv')) if os.path.exists(os.path.join(rdir, 'sources.tsv')) else ({}, [])
    srcs = [(re.compile(x['source']), x) for x in srows]
    def reviewed(r):
        for d in drops:
            if all(not d.get(f) or d[f] == r.get(f, '') or (d[f] == '(none)' and not r.get(f))
                   or (d[f].startswith('re:') and re.search(d[f][3:], r.get(f, ''))) for f in
                   ('site_key', 'model_year', 'engine', 'cab', 'bed', 'drive', 'axle', 'trim_or_package', 'towing_lb')) \
                    and (not d.get('source') or d['source'] in r.get('source_name', '')):
                return d
        return None
    groups, order = {}, []
    for f in sorted(x for x in os.listdir(rdir) if x.endswith('.csv')):
        for r in csv.DictReader(open(os.path.join(rdir, f), encoding='utf-8-sig')):
            r = {k: (v or '').strip() for k, v in r.items()}
            key, year = r['site_key'], r['model_year']
            if only and (key, year) != only:
                continue
            sn = re.sub(r'(?:,?\s+(?:pp?\.|pages?)\s*[\d\u2013-]+)+$', '', r['source_name'])
            base = re.sub(r'[?&]page=\d+|/\d+$', '', r['source_url'].split('#')[0])
            g = (key, year, sn, base)
            if g not in groups:
                groups[g] = {'file': f, 'url': r['source_url'], 'rows': []}
                order.append(g)
            groups[g]['rows'].append(r)
    # the same document split across hosts (no cab tells the copies apart): merge into the first group
    first = {}
    for g in list(order):
        cabs = frozenset(r['cab'] for r in groups[g]['rows'])
        k = g[:3]
        if k in first and (not cabs or cabs == frozenset(r['cab'] for r in groups[first[k]]['rows']) or cabs == {''}):
            groups[first[k]]['rows'] += groups[g]['rows']
            order.remove(g)
            del groups[g]
        else:
            first.setdefault(k, g)
    # several source documents with the same name in one year (e.g. separate cab press kits): tell them apart by cab
    names = {}
    for g in order:
        names.setdefault(g[:3], []).append(g)
    for (key, year, sn, base) in order:
        G = groups[(key, year, sn, base)]
        y = int(year)
        yc = cards.get(key, {}).get(year)
        if year in cards.get(key, {}).get('_twin', []):
            cover.append((key, y, 'rsrch', len(G['rows']), 0, 0, 'held: the site shows %d through its twin, with no sources drop-down' % y))
            continue
        out, bases, held, heldwhy = [], [], 0, set()
        for r in G['rows']:
            tow = flt(r['towing_lb'])
            if tow is None:          # no figure: 'no source found', or a row the researcher left blank on purpose
                continue
            rv = reviewed(r)
            act = (rv or {}).get('action', '') or 'drop'
            if rv and act != 'note' and not act.startswith(('map ', 'set ', 'trim ')):
                held += 1
                continue
            if rv and act.startswith('set '):     # review.tsv corrects a misread figure (checked against the source)
                tow = flt(act[4:])
            sx = next((x for rx, x in srcs if rx.search(r['source_name'])), {})
            if sx.get('basis') and sx['basis'] not in bases:
                bases.append(sx['basis'])
            n, bad = note_of(r['notes'])
            for c in bad:
                problems.append('%s %s research: note clause not in research/notes.tsv: %r' % (key, year, c[:90]))
            fmt = lambda t: re.sub(r'\b(\d{1,2})(\d{3}) lb\b', r'\1,\2 lb', t)
            xtrim = ', '.join(fmt(t) for t in n['trim'])
            for b in n['basis']:
                if b not in bases:
                    bases.append(b)
            m = map_engine(emap, key, y, r['engine'], 'research')
            if rv and act.startswith('map '):     # review.tsv assigns this row's engine card(s)
                m = {'engines': act[4:].strip(), 'note': ''}
            if m and m['engines'].strip() not in ('-', '') and yc is not None:
                have = {i for i, _ in yc}
                keep = [x for x in m['engines'].split('|') if x in have]
                if not keep:
                    held += 1
                    heldwhy.add('%s (no %s card that year)' % (r['engine'], m['engines']))
                    continue
                m = dict(m, engines='|'.join(keep))
            if m and m['engines'].strip() == '-':      # mapped to 'no card on the site': hold
                held += 1
                heldwhy.add('%s (%s)' % (r['engine'], m.get('note') or 'no card'))
                continue
            if m:
                ids = [x for x in m['engines'].split('|') if x]
                note = ''
            elif yc is None:
                ids, note = [], ''
            else:
                ids, why = auto_engine(yc, r['engine'], r.get('trim_or_package', ''))
                note = ''
                if not ids and why.startswith('NOCARD'):
                    held += 1
                    heldwhy.add('%s (%s)' % (r['engine'], why[7:]))
                    continue
                if not ids:
                    problems.append('%s %s research: %r: %s (add a research line to engine-map.tsv)' % (key, year, r['engine'], why))
                    continue
            nl = [x for x in [m.get('note', '') if m else ''] + [fmt(t) for t in n['note']] + [sx.get('note', ''), rv.get('reason', '') if rv and act == 'note' else ''] if x]
            note = nl[0] if len(nl) == 1 else (nl or '')
            ax = r.get('axle', '')
            ptrim = act[5:].strip() if rv and act.startswith('trim ') else r.get('trim_or_package', '')   # review.tsv supplies package text the research row left out (checked against the source)
            parts = [fmt(t).strip() for x in [ptrim.replace('; ', ', '), (ax + ' axle') if ax else '', xtrim] if x for t in x.split(', ')]
            trim = ', '.join(t for i, t in enumerate(parts) if t and t.lower() not in [u.lower() for u in parts[:i]])   # a GCWR given in both the trim and the notes shows once
            cab = r.get('cab', '')
            out.append({'e': ids, 'l': r['engine'], 't': trim, 'c': CABN.get(cab.lower(), cab), 'b': bed_of(r.get('bed', '')),
                        'd': r.get('drive', ''), 'x': 0, 'w': tow, 'n': note})
        if yc is None:
            if key not in cards:
                problems.append('%s: not in engine-cards.json (run node tools/tow_cards.js \'%s\')' % (key, key))
            cover.append((key, y, 'rsrch', len(G['rows']), 0, 0, 'held: the site has no %d lineup year' % y))
            continue
        if heldwhy:
            notices.append('%s %s %s: held %s' % (key, year, sn, '; '.join(sorted(heldwhy))))
        if not out:
            continue
        # one card fed by several source labels in this document (e.g. 5.3L LC9 / LMG / Flex Fuel): name the label on each row
        for eid in {e for o in out for e in o['e']}:
            mine = [o for o in out if eid in o['e']]
            if len({o['l'] for o in mine}) > 1:
                for o in mine:
                    lab = show_label(o['l'])
                    if not o['t'].startswith(lab):
                        o['t'] = ', '.join(x for x in [lab, o['t']] if x)
        label = sn
        if len(names[(key, year, sn)]) > 1:
            cabs = sorted({o['c'] for o in out if o['c']})
            label = sn + (' (' + ', '.join(cabs) + ')' if cabs else '')
        data.setdefault(key, {}).setdefault(year, []).append(
            {'s': 'research', 'sn': label, 'sw': '', 'u': G['url'], 'ok': 'yes', 'inf': '', 'bn': ' '.join(bases), 'r': out})
        cover.append((key, y, 'rsrch', len(G['rows']), len(out), held, G['file']))


def pick_ids(spec, title):
    """engine-map 'engines' cell. Plain form: 'a|b'. Title form (v222): 'title: 4\\.6L=toyota:1urfe ; 5\\.7L=toyota:3ur'
    picks the card(s) whose regular expression matches the style title (all of them when none matches)."""
    if not spec.startswith('title:'):
        return [x for x in spec.split('|') if x]
    pairs = [p.strip().split('=', 1) for p in spec[6:].split(';') if '=' in p]
    hit = [i for rx, ids in pairs if re.search(rx.strip(), title or '', re.I) for i in ids.split('|') if i]
    return hit or [i for _, ids in pairs for i in ids.split('|') if i]


REGION = re.compile(r'^(.*?)\s*\((Natl|GS|SE)\)$')

def merge_regions(out):
    """Cars.com repeats a Toyota style once per distribution region (Natl, GS = Gulf States, SE = Southeast).
    Copies that agree on everything else become one row without the suffix; copies that disagree keep it."""
    groups, order = {}, []
    for o in out:
        m = REGION.match(o.get('t') or '')
        k = (m.group(1) if m else None, json.dumps({x: v for x, v in o.items() if x != 't'}, sort_keys=True))
        if m is None:
            k = (id(o), '')
        if k not in groups:
            groups[k] = []
            order.append(k)
        groups[k].append(o)
    res = []
    for k in order:
        g = groups[k]
        if k[1] and len(g) > 1:
            res.append(dict(g[0], t=k[0]))
        else:
            res.extend(g)
    return res

def load_rowreview():
    """data/tow/rowreview.tsv: file  title  action  reason. Holds back (drop) or annotates (note) one raw-page row
    whose figure doesn't fit the page (checked against the source). The reason is kept for the record.
    A title starting 're:' is a regular expression matched against 'title @ drivetrain' (e.g. the GS/SE/Natl copies of one style)."""
    path = os.path.join(DATA, 'rowreview.tsv')
    rv = {}
    if os.path.exists(path):
        for ln in open(path, encoding='utf-8'):
            if ln.startswith('#') or not ln.strip() or ln.startswith('file\t'):
                continue
            f = (ln.rstrip('\n').split('\t') + ['', '', '', ''])[:4]
            rv[(f[0], f[1])] = (f[2].strip(), f[3].strip())
    return rv


def collect(pages, emap, research=True, only=None):
    data, problems, cover = {}, [], []
    RV = load_rowreview()
    used = set()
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
            rk = (p['file'], r.get('title', ''))
            if rk not in RV:   # 're:' titles: a regular expression over 'title @ drivetrain' (covers regional copies of one style)
                rk = next((k for k in RV if k[0] == p['file'] and k[1].startswith('re:')
                           and re.fullmatch(k[1][3:], '%s @ %s' % (r.get('title', ''), r.get('drivetrain', '')))), rk)
            rvx = RV.get(rk)
            if rvx:
                used.add(rk)
                if rvx[0] == 'drop':
                    continue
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
            ids = pick_ids(m['engines'], r.get('title', ''))
            out.append({'e': ids, 'l': label, 't': cfg['trim'], 'c': cfg['cab'], 'b': cfg['bed'] or cfg['wb'], 'd': cfg['drive'],
                        'x': 1 if cfg['chassis'] else 0, 'w': tow, 'n': ' '.join(x for x in [m.get('note', ''), rvx[1] if rvx and rvx[0] == 'note' else ''] if x)})
        for u in sorted(unm):
            problems.append('%s %d %s: unmapped engine label %r' % (key, year, source, u))
        blk = data.setdefault(key, {}).setdefault(str(year), [])
        sn = meta.get('source name') or {'cars': 'Cars.com', 'kbb': 'KBB'}.get(source, meta.get('source', source))
        sw = meta.get('table') or {'cars': 'trim table', 'kbb': 'spec table'}.get(source, 'towing table')
        out = merge_regions(out)
        blk.append({'s': source, 'sn': sn, 'sw': sw, 'u': url, 'ok': meta.get('complete', 'yes'), 'inf': meta.get('trim mapping inferred from', ''),
                    'bn': ' '.join(x for x in [p.get('basis') or meta.get('basis', ''), ('GM\'s chart names each truck only by its model code (C = 2WD, K = 4WD).' if meta.get('model codes') else '')] if x), 'r': out})
        cover.append((key, year, source, len(rows), len(out), sum(1 for o in out if o['w'] is None), meta.get('complete', '?')))
    for k in RV:
        if k not in used and any(p['file'] == k[0] for p in pages):
            problems.append('rowreview.tsv: no row titled %r in %s' % (k[1], k[0]))
    if research:
        collect_research(emap, data, problems, cover, only)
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
    print('%-34s %4s %-5s %5s %6s %4s %s' % ('', '', '', '', '', '', '(rsrch rows: the N/A column counts rows held back in review.tsv)'))
    for c in sorted(cover):
        print('%-34s %4d %-5s %5d %6d %4d %s' % c)
    if notices:
        print('\nHELD (rows with no engine card on the site; shown once the card exists)')
        for n in notices:
            print(' -', n)
    if problems:
        print('\nPROBLEMS')
        seen = {}
        for p in problems:
            seen[p] = seen.get(p, 0) + 1
        for p, k in seen.items():
            print(' -', p + (' (x%d)' % k if k > 1 else ''))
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
    data, problems, _ = collect([p for p in pages if p['key'] == key and p['year'] == str(year)], emap, only=(key, str(year)))
    for bl in data.get(key, {}).get(str(year), []):
        print('#', bl['s'], bl['sn'], bl['u'])
        if bl['bn']:
            print('  basis:', bl['bn'])
        for r in bl['r']:
            print('  %-22s %-14s %-16s %-4s %-30s %s' % ('|'.join(r['e']), r['c'], r['b'], r['d'], r['t'], r['w']))
        for n in sorted({x for r in bl['r'] for x in ([r['n']] if isinstance(r['n'], str) else r['n']) if x}):
            print('  note:', n)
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
