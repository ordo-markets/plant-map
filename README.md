# Plant map — power plants of Europe and North America from open registers

83,733 plants (2,976 GW) in 33 countries, compiled from public registers and
de-duplicated; 75,009 plants (2,849 GW) downloadable under their sources' licences.
A map by fuel and size with the list of each selection (and its CSV, built in the browser), a page per country with
its open capacity beside Ember's installed capacity, tables per source, the downloads with SHA256SUMS, the sources and
their licences, the borders between market zones with their 2025 capacities, how a market model's fleet compares with
the registers, and the market today (observed SMARD.de data, refreshed daily). Published by ordo-markets. Plain static
files: no server, no tracking, no request to another host.

**A research dataset, not an official register.** Data built 2026-12-05.

## Downloads

- `downloads/plants_open_v1.csv` — 75,009 plants, 2,849.4 GW; columns
  `name, country, iso2, fuel, capacity_mw, latitude, longitude, source, license`. Every row keeps its source's licence in `license`.
- `downloads/ATTRIBUTION.md` — the attribution each source requires. `downloads/SHA256SUMS` — check with
  `shasum -a 256 -c SHA256SUMS` inside `downloads/`.
- Not downloadable, counted only: GEM utility-scale solar from TransitionZero (CC BY-NC 4.0) (6,242 plants); OPSD (data licence not stated) (454 plants); OpenStreetMap (ODbL; not in v1) (2,028 plants).

## The market today (`data/live/`, refreshed daily)

`.github/workflows/market-today.yml` runs `scripts/smard_fetch.py` (Python standard library, no key) at 12:30 and
13:30 UTC, after the day-ahead results, and again every hour from 12:45 to 18:45 UTC, because GitHub can start a
scheduled run hours late or drop it when Actions is under load. It commits `data/live/prices.json` and
`data/live/flows.json` only when their data changed (a run that finds the same data writes nothing): day-ahead prices for DE-LU and its neighbouring zones, and Germany's physical flows and scheduled commercial
exchanges per neighbour, the latest day and the last 30 days. Observed data from SMARD.de, not model output. It then
asks GitHub Pages to rebuild (a commit pushed by the workflow's own token may not start one). To publish flows only,
set `PRICES: 'off'` in the workflow. Every run reads SMARD's chart configuration first and stops if a series id no
longer carries the name it is expected to.

## Licences

- The site's own code (the JavaScript in `assets/` that is not a third-party library): MIT, `LICENSE`.
- The text of the pages and the compilation (the union, the de-duplication, the fuel mapping): CC BY 4.0,
  `LICENSE-CONTENT`. Each data row keeps its own source's licence (CC BY 4.0, dl-de/by-2-0, US public domain,
  Licence Ouverte 2.0, opendata.swiss terms_by), as the Sources page and ATTRIBUTION.md set out.
- Third-party libraries in the bundle keep their own licences: `THIRD-PARTY.md` (4 packages). The map
  shapes in `topojson/` come with plotly.js (MIT), drawn from Natural Earth (public domain).
- Contains data from the ENTSO-E Transparency Platform (Article 11.1.a, 2025), licensed under CC BY 4.0. Changes: hourly values reduced to a yearly mean and 95th percentile per border and direction. (CC BY 4.0; see `THIRD-PARTY.md`.) Shown on the borders page only, not
  downloadable.
- Installed capacity per country on the country pages: Ember, Yearly Electricity Data (CC BY 4.0) (CC BY 4.0). Not downloadable.
- The market today: Bundesnetzagentur | SMARD.de, CC BY 4.0 (https://www.smard.de/en/datennutzung).

Impressum and privacy notice: https://ordo-markets.github.io/cbam-planning-aid/#/impressum · https://ordo-markets.github.io/cbam-planning-aid/#/privacy

Exported from Energy-Model-V2 99c9e90.
