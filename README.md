# Plant map — power plants of Europe and North America from open registers

83,733 plants (2,976 GW) in 33 countries, compiled from public registers and
de-duplicated; 62,620 plants (2,755 GW) downloadable under their sources' licences.
A map by fuel and size, tables per country and per source, the downloads with SHA256SUMS, the sources and their
licences, the borders between market zones with their 2025 capacities, and how a market model's fleet compares with
the registers. Published by ordo-markets. Plain static files: no server, no tracking, no request to another host.

**A research dataset, not an official register.** Data built 2026-11-30.

## Downloads

- `downloads/plants_open_v1.csv` — 62,620 plants, 2,755.3 GW; columns
  `name, country, iso2, fuel, capacity_mw, latitude, longitude, source, license`. Every row keeps its source's licence in `license`.
- `downloads/ATTRIBUTION.md` — the attribution each source requires. `downloads/SHA256SUMS` — check with
  `shasum -a 256 -c SHA256SUMS` inside `downloads/`.
- Not downloadable, counted only: GEM utility-scale solar (TZ CC BY-NC records not identifiable) (18,631 plants); OPSD (data licence not stated) (454 plants); OpenStreetMap (ODbL; not in v1) (2,028 plants).

## Licences

- The site's own code (the JavaScript in `assets/` that is not a third-party library): MIT, `LICENSE`.
- The text of the pages and the compilation (the union, the de-duplication, the fuel mapping): CC BY 4.0,
  `LICENSE-CONTENT`. Each data row keeps its own source's licence (CC BY 4.0, dl-de/by-2-0, US public domain,
  Licence Ouverte 2.0, opendata.swiss terms_by), as the Sources page and ATTRIBUTION.md set out.
- Third-party libraries in the bundle keep their own licences: `THIRD-PARTY.md` (4 packages). The map
  shapes in `topojson/` come with plotly.js (MIT), drawn from Natural Earth (public domain).
- Contains data from the ENTSO-E Transparency Platform (Article 11.1.a, 2025), licensed under CC BY 4.0. Changes: hourly values reduced to a yearly mean and 95th percentile per border and direction. (CC BY 4.0; see `THIRD-PARTY.md`.) Shown on the borders page only, not
  downloadable.

Impressum and privacy notice: https://ordo-markets.github.io/cbam-planning-aid/#/impressum · https://ordo-markets.github.io/cbam-planning-aid/#/privacy

Exported from Energy-Model-V2 630e556.
