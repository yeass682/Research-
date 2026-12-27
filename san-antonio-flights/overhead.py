#!/usr/bin/env python3
"""List aircraft currently over San Antonio, from live public ADS-B feeds.

No API key or packages needed.
  python3 overhead.py                              # 20 miles around downtown
  python3 overhead.py --radius 10
  python3 overhead.py --lat 29.60 --lon -98.62     # centre on somewhere else
"""
import argparse
import json
import math
import re
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from zoneinfo import ZoneInfo

FEEDS = {
    "adsb.lol": "https://api.adsb.lol/v2/point/{lat}/{lon}/{nm}",
    "adsb.fi": "https://opendata.adsb.fi/api/v3/lat/{lat}/lon/{lon}/dist/{nm}",
}
ROUTES = "https://vrs-standing-data.adsb.lol/routes/{prefix}/{callsign}.json"
SAT = (29.5337, -98.4698)
GROUND_FT = 700  # rough San Antonio elevation
MAX_AGE_S = 60  # ignore positions older than this
AIRLINES = {
    "AAL": "American", "AAY": "Allegiant", "ASA": "Alaska", "DAL": "Delta",
    "EDV": "Endeavor (Delta)", "ENY": "Envoy (American)", "FDX": "FedEx",
    "FFT": "Frontier", "JBU": "JetBlue", "JIA": "PSA (American)",
    "NKS": "Spirit", "RPA": "Republic", "SKW": "SkyWest", "SWA": "Southwest",
    "UAL": "United", "UPS": "UPS", "VOI": "Volaris", "AMX": "Aeromexico",
    "VIV": "Viva", "ASH": "Mesa", "GJS": "GoJet", "EJA": "NetJets",
    "LXJ": "Flexjet",
}
COMPASS = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]


def get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "overhead-script/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def miles(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (*a, *b))
    h = (math.sin((la2 - la1) / 2) ** 2
         + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2)
    return 3958.8 * 2 * math.asin(math.sqrt(h))


def bearing(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (*a, *b))
    y = math.sin(lo2 - lo1) * math.cos(la2)
    x = math.cos(la1) * math.sin(la2) - math.sin(la1) * math.cos(la2) * math.cos(lo2 - lo1)
    return math.degrees(math.atan2(y, x)) % 360


def compass(deg):
    return COMPASS[round(deg / 45) % 8]


def fetch_aircraft(lat, lon, radius):
    """Merge the feeds by aircraft, keeping whichever position is fresher."""
    nm = min(250, math.ceil(radius / 1.15078))
    merged, used, errors = {}, [], []

    def one(name):
        try:
            return name, get_json(FEEDS[name].format(lat=lat, lon=lon, nm=nm))["ac"], None
        except Exception as e:
            return name, [], e

    with ThreadPoolExecutor() as pool:
        for name, planes, err in pool.map(one, FEEDS):
            if err:
                errors.append(f"{name}: {err}")
                continue
            used.append(name)
            for p in planes:
                if "lat" not in p or p.get("seen_pos", 999) > MAX_AGE_S:
                    continue
                old = merged.get(p["hex"], {})
                newer = p["seen_pos"] < old.get("seen_pos", 1e9)
                merged[p["hex"]] = {**old, **p} if newer else {**p, **old}
    return list(merged.values()), used, errors


def route(p):
    """Scheduled route, or None if unknown or at odds with what the plane is doing.

    The database is keyed by callsign and often stale, so it needs this check.
    """
    cs = p.get("flight", "").strip()
    if not re.fullmatch(r"[A-Z]{3}\d\w*", cs):
        return None
    try:
        stops = get_json(ROUTES.format(prefix=cs[:2], callsign=cs))["_airports"]
    except Exception:
        return None
    here = (p["lat"], p["lon"])
    for a, b in zip(stops, stops[1:]):
        pa, pb = (a["lat"], a["lon"]), (b["lat"], b["lon"])
        if miles(pa, here) + miles(here, pb) > 1.15 * miles(pa, pb) + 30:
            continue
        ends_here = min(miles(pa, SAT), miles(pb, SAT)) < 10
        if ends_here:
            # Arrivals and departures turn a lot, so check climb/descent instead.
            arriving, rate = miles(pb, SAT) < 10, p.get("baro_rate") or 0
            if p["alt_baro"] > 20000 or (rate > 500 if arriving else rate < -500):
                continue
        elif p["alt_baro"] < 15000 or "track" not in p or abs(
                (p["track"] - bearing(here, pb) + 180) % 360 - 180) > 40:
            continue
        return f"{a['location']} ({a['iata']}) -> {b['location']} ({b['iata']})"
    return None


def operator(p):
    code = p.get("flight", "")[:3]
    if p.get("flight", "")[3:4].isdigit() and code in AIRLINES:
        return AIRLINES[code]
    if (p.get("dbFlags") or 0) & 1:
        return "Military"
    return ""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--lat", type=float, default=29.4241)
    ap.add_argument("--lon", type=float, default=-98.4936)
    ap.add_argument("--radius", type=float, default=20, help="miles (default 20)")
    args = ap.parse_args()
    centre = (args.lat, args.lon)

    planes, used, errors = fetch_aircraft(args.lat, args.lon, args.radius)
    for e in errors:
        print(f"warning: {e}", file=sys.stderr)
    if not used:
        sys.exit("No live feed could be reached.")

    for p in planes:
        p["mi"] = miles(centre, (p["lat"], p["lon"]))
    planes = [p for p in planes if p["mi"] <= args.radius]
    flying = sorted((p for p in planes if isinstance(p.get("alt_baro"), (int, float))),
                    key=lambda p: p["mi"])
    ground = sum(p.get("alt_baro") == "ground" for p in planes)
    with ThreadPoolExecutor(4) as pool:
        routes = list(pool.map(route, flying))

    now = datetime.now(ZoneInfo("America/Chicago"))
    print(f"{now:%a %b %d %Y, %I:%M:%S %p %Z} | {len(flying)} airborne, {ground} on the ground "
          f"within {args.radius:g} mi of {args.lat}, {args.lon} | {' + '.join(used)}\n")
    for p, r in zip(flying, routes):
        rate = p.get("baro_rate", p.get("geom_rate")) or 0
        trend = "climbing" if rate > 300 else "descending" if rate < -300 else "level"
        height = max(0, p["alt_baro"] - GROUND_FT) / 5280
        angle = math.degrees(math.atan2(height, p["mi"]))
        name = (p.get("flight") or "").strip() or p.get("r") or p["hex"]
        kind = p.get("desc") or p.get("t") or "type unknown"
        move = f"{p['gs'] * 1.15078:.0f} mph" if "gs" in p else "speed ?"
        if "track" in p:
            move += f" heading {compass(p['track'])}"
        bits = [name, operator(p), kind, f"{p['alt_baro']:,} ft {trend}", move,
                f"{p['mi']:.1f} mi {compass(bearing(centre, (p['lat'], p['lon'])))} of centre",
                f"{angle:.0f} deg above horizon", r or ""]
        if p.get("squawk") in ("7500", "7600", "7700"):
            bits.append(f"EMERGENCY SQUAWK {p['squawk']}")
        print(" | ".join(b for b in bits if b))


if __name__ == "__main__":
    main()
