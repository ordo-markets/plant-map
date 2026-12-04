#!/usr/bin/env python3
"""The market today: SMARD.de (Bundesnetzagentur) data for the plant map's page "The market today". Standard library
only; no key, no login. Run by the plant-map repository's workflow (.github/workflows/market-today.yml) several times
each afternoon after the day-ahead results (P20), and once locally by Product P18. A run whose data equal the files
already there, apart from the fetch time, writes nothing, so the workflow commits only when the data changed.

    python3 smard_fetch.py --out public/data/live            # prices and flows
    python3 smard_fetch.py --out public/data/live --no-prices  # flows only (the switch: see below)

Writes, only if every check passes (else the old files stay and the script exits 1):
  prices.json  day-ahead prices for DE-LU and the neighbouring zones SMARD publishes: the latest complete delivery day
               hour by hour, and the daily mean of each of the last 30 delivery days (EUR/MWh)
  flows.json   Germany's cross-border physical flows and DE-LU's scheduled commercial exchanges per neighbour: the
               latest complete day (Europe/Berlin) hour by hour net, and the daily export, import and net of each of
               the last 30 days (MWh; net > 0 = out of Germany)

Licence: SMARD's market data are CC BY 4.0, credited "Bundesnetzagentur | SMARD.de" (https://www.smard.de/en/datennutzung).
The same page says the licensing of wholesale prices is being examined in the HEDWIG proceeding; --no-prices drops
prices.json (the page then says why), and the workflow carries that switch as one line.

The series ids are not hard-wired blind: SMARD's own configuration (market_data_configuration.json) is read on every
run and each id must carry the name and region expected here, or the run stops.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
import time
import urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

BASE = 'https://www.smard.de/app'
CONFIG = f'{BASE}/chart_configuration/market_data_configuration.json'
BERLIN = ZoneInfo('Europe/Berlin')
UA = 'ordo-markets-plant-map/1.1 (static site; daily fetch)'
CREDIT = 'Bundesnetzagentur | SMARD.de'
LICENCE = {'name': 'CC BY 4.0', 'url': 'https://creativecommons.org/licenses/by/4.0/',
           'terms': 'https://www.smard.de/en/datennutzung'}
DAYS = 30
# zone -> (SMARD id, SMARD's name for it); all read in region DE-LU (SMARD module "Großhandelspreise")
PRICES = {'DE-LU': (4169, 'Deutchland/Luxembourg'), 'AT': (4170, 'Österreich'), 'BE': (4996, 'Belgien'),
          'NO2': (4997, 'Norwegen 2'), 'DK1': (252, 'Dänemark 1'), 'DK2': (253, 'Dänemark 2'), 'FR': (254, 'Frankreich'),
          'IT-North': (255, 'Italien (Nord)'), 'NL': (256, 'Niederlande'), 'PL': (257, 'Polen'), 'SE4': (258, 'Schweden 4'),
          'CH': (259, 'Schweiz'), 'SI': (260, 'Slowenien'), 'CZ': (261, 'Tschechien'), 'HU': (262, 'Ungarn')}
# neighbour -> ((export id, name), (import id, name)): physical flows, region DE (module "Physikalischer Stromfluss")
PHYSICAL = {'DK': ((4736, 'Dänemark (Export)'), (4880, 'Dänemark (Import)')),
            'FR': ((4737, 'Frankreich (Export)'), (4881, 'Frankreich (Import)')),
            'LU': ((4738, 'Luxemburg (Export)'), (4882, 'Luxemburg (Import)')),
            'NL': ((4739, 'Niederlande (Export)'), (4883, 'Niederlande (Import)')),
            'AT': ((4740, 'Österreich (Export)'), (4884, 'Österreich (Import)')),
            'PL': ((4741, 'Polen (Export)'), (4885, 'Polen (Import)')),
            'SE': ((4742, 'Schweden (Export)'), (4886, 'Schweden (Import)')),
            'CH': ((4743, 'Schweiz (Export)'), (4887, 'Schweiz (Import)')),
            'CZ': ((4744, 'Tschechien (Export)'), (4888, 'Tschechien (Import)')),
            'NO': ((4988, 'Norwegen (Export)'), (4990, 'Norwegen (Import)')),
            'BE': ((4992, 'Belgien (Export)'), (4994, 'Belgien (Import)'))}
# neighbour zone -> scheduled commercial exchanges of the DE-LU zone (module "Kommerzieller Außenhandel")
SCHEDULED = {'DK1': ((4486, 'Dänemark 1 (Export)'), (4504, 'Dänemark 1 (Import)')),
             'DK2': ((4487, 'Dänemark 2 (Export)'), (4505, 'Dänemark 2 (Import)')),
             'FR': ((4488, 'Frankreich (Export)'), (4506, 'Frankreich (Import)')),
             'NL': ((4489, 'Niederlande (Export)'), (4507, 'Niederlande (Import)')),
             'PL': ((4490, 'Polen (Export)'), (4508, 'Polen (Import)')),
             'SE4': ((4491, 'Schweden 4 (Export)'), (4509, 'Schweden 4 (Import)')),
             'CH': ((4492, 'Schweiz (Export)'), (4510, 'Schweiz (Import)')),
             'CZ': ((4493, 'Tschechien (Export)'), (4511, 'Tschechien (Import)')),
             'AT': ((4494, 'Österreich (Export)'), (4512, 'Österreich (Import)')),
             'NO2': ((4718, 'Norwegen 2 (Export)'), (4720, 'Norwegen 2 (Import)')),
             'BE': ((4706, 'Belgien (Export)'), (4708, 'Belgien (Import)'))}


def get(url, tries=4):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'application/json'})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except Exception as e:  # noqa: BLE001 -- network: retry, then raise
            if k == tries - 1:
                raise RuntimeError(f'{url}: {e}') from e
            time.sleep(2 * (k + 1))


def check_ids(cfg):
    """Every id used here must be in SMARD's configuration with the expected name and region."""
    mods = {}

    def walk(o):
        if isinstance(o, dict):
            if 'data_id' in o and 'name' in o:
                mods.setdefault(o['data_id'], []).append((o['name'].split('.', 1)[-1], tuple(o.get('region', []))))
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(cfg)
    want = [(i, n, 'DE-LU', 'DE') for i, n in PRICES.values()]      # prices: SMARD lists DE among their regions
    want += [(i, n, 'DE', 'DE') for pair in PHYSICAL.values() for i, n in pair]
    want += [(i, n, 'DE-LU', 'DE-LU') for pair in SCHEDULED.values() for i, n in pair]
    bad = [(i, n, r) for i, n, _, r in want if not any(name == n and r in regs for name, regs in mods.get(i, []))]
    if bad:
        raise SystemExit(f"SMARD's configuration no longer carries these ids as expected: {bad}")
    return len(want)


def series(fid, region, start_ms, end_ms):
    """Hourly values of one series between two UTC instants: {ms: value}, None dropped."""
    idx = get(f'{BASE}/chart_data/{fid}/{region}/index_hour.json')['timestamps']
    weeks = [t for t in idx if start_ms - 7 * 86400e3 <= t <= end_ms]
    out = {}
    for t in weeks:
        d = get(f'{BASE}/chart_data/{fid}/{region}/{fid}_{region}_hour_{t}.json')
        for ms, v in d['series']:
            if v is not None and start_ms <= ms < end_ms:
                out[ms] = float(v)
        time.sleep(0.15)
    return out


def berlin_day(ms):
    return dt.datetime.fromtimestamp(ms / 1000, dt.timezone.utc).astimezone(BERLIN).date()


def hours_in(day):
    a = dt.datetime.combine(day, dt.time(), BERLIN)
    b = dt.datetime.combine(day + dt.timedelta(days=1), dt.time(), BERLIN)
    return round((b - a).total_seconds() / 3600)


def by_day(s):
    days = {}
    for ms, v in sorted(s.items()):
        days.setdefault(berlin_day(ms), []).append((ms, v))
    return days


def complete(days):
    return sorted(d for d, xs in days.items() if len(xs) == hours_in(d))


def window():
    now = dt.datetime.now(dt.timezone.utc)
    end = dt.datetime.combine(now.astimezone(BERLIN).date() + dt.timedelta(days=2), dt.time(), BERLIN)
    start = end - dt.timedelta(days=DAYS + 3)
    return int(start.timestamp() * 1000), int(end.timestamp() * 1000), now


def prices(start, end):
    raw = {z: by_day(series(i, 'DE-LU', start, end)) for z, (i, _) in PRICES.items()}
    ref = complete(raw['DE-LU'])
    if not ref:
        raise SystemExit('no complete delivery day for DE-LU')
    last = ref[-1]
    days = ref[-DAYS:]
    zones = {}
    for z, d in raw.items():
        if last in complete(d):
            zones[z] = {'day_mean': round(sum(v for _, v in d[last]) / len(d[last]), 2),
                        'hourly': [round(v, 2) for _, v in d[last]]}
    hist = [{'date': day.isoformat(), 'mean': {z: round(sum(v for _, v in d[day]) / len(d[day]), 2)
                                                for z, d in raw.items() if day in complete(d)}} for day in days]
    if 'DE-LU' not in zones or len(zones) < 10:
        raise SystemExit(f'too few zones for {last}: {sorted(zones)}')
    return {'delivery_day': last.isoformat(), 'unit': 'EUR/MWh', 'hours': hours_in(last), 'zones': zones, 'days': hist,
            'series': {z: i for z, (i, _) in PRICES.items()}}


def flows(start, end, table, region):
    raw = {k: (by_day(series(e[0], region, start, end)), by_day(series(i[0], region, start, end)))
           for k, (e, i) in table.items()}
    # a day counts when every neighbour has every hour in both directions
    days_ok = sorted(set.intersection(*[set(complete(e)) & set(complete(i)) for e, i in raw.values()]))
    if not days_ok:
        raise SystemExit(f'no complete day of flows in {region}')
    last = days_ok[-1]
    out = {'day': last.isoformat(), 'hours': hours_in(last), 'neighbours': {}, 'days': []}
    for k, (e, i) in raw.items():
        ex, im = [v for _, v in e[last]], [v for _, v in i[last]]     # SMARD: export >= 0, import <= 0
        out['neighbours'][k] = {'export_mwh': round(sum(ex), 1), 'import_mwh': round(-sum(im), 1),
                                'net_mwh': round(sum(ex) + sum(im), 1),
                                'hourly_net': [round(a + b, 1) for a, b in zip(ex, im)]}
    for day in days_ok[-DAYS:]:
        out['days'].append({'date': day.isoformat(), 'net_mwh': {k: round(sum(v for _, v in e[day]) + sum(v for _, v in i[day]), 1)
                                                                 for k, (e, i) in raw.items()}})
    out['series'] = {k: {'export': e[0], 'import': i[0]} for k, (e, i) in table.items()}
    return out


def same_data(path, body):
    """True if `path` already holds `body` apart from its fetch time. The workflow runs several times an afternoon
    (P20) and commits only what changed; without this every run differs by `fetched_utc` alone and commits. So
    `fetched_utc` says when the data now on the page were fetched."""
    try:
        old = json.loads(path.read_text())
    except (OSError, ValueError):
        return False
    strip = lambda d: {k: v for k, v in d.items() if k != 'fetched_utc'}
    return strip(old) == strip(json.loads(json.dumps(body, ensure_ascii=False)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--no-prices', action='store_true')
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    n_ids = check_ids(get(CONFIG))
    start, end, now = window()
    meta = {'fetched_utc': now.replace(microsecond=0).isoformat().replace('+00:00', 'Z'), 'credit': CREDIT,
            'licence': LICENCE, 'source': 'https://www.smard.de/en', 'observed': True,
            'note': 'Observed market data as SMARD publishes them; not model output.', 'ids_checked': n_ids}
    phys = flows(start, end, PHYSICAL, 'DE')
    sched = flows(start, end, SCHEDULED, 'DE-LU')
    files = {'flows.json': {**meta, 'physical': phys, 'scheduled': sched}}
    if not a.no_prices:
        files['prices.json'] = {**meta, **prices(start, end)}
    changed = [name for name, body in files.items() if not same_data(out / name, body)]
    if changed:                                    # write all or nothing, and only when the data changed (P20)
        for name, body in files.items():
            tmp = out / (name + '.tmp')
            tmp.write_text(json.dumps(body, ensure_ascii=False, separators=(',', ':')))
        for name in files:
            (out / (name + '.tmp')).replace(out / name)
    if a.no_prices and (out / 'prices.json').exists():
        (out / 'prices.json').unlink()
    print(json.dumps({'fetched_utc': meta['fetched_utc'], 'changed': changed, 'ids_checked': n_ids,
                      'physical_day': phys['day'],
                      'scheduled_day': sched['day'],
                      'price_day': files.get('prices.json', {}).get('delivery_day'),
                      'price_zones': sorted(files.get('prices.json', {}).get('zones', {}))}))


if __name__ == '__main__':
    sys.exit(main())
