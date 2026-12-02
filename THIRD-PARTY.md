# Third-party code in `assets/` and `topojson/`

Each package keeps the licence its own package.json declares:

| package | version | licence |
|---|---|---|
| plotly.js (dist/plotly-geo.min.js, topojson) | 3.3.0 | MIT |
| react | 19.2.0 | MIT |
| react-dom | 19.2.0 | MIT |
| scheduler | 0.27.0 | MIT |

# Third-party data shown on the pages

**ENTSO-E.** Contains data from the ENTSO-E Transparency Platform (Article 11.1.a, 2025), licensed under CC BY 4.0. Changes: hourly values reduced to a yearly mean and 95th percentile per border and direction. Licence: https://creativecommons.org/licenses/by/4.0/. Source: https://transparencyplatform.zendesk.com/hc/en-us/articles/40921911218961-Legal-Terms-and-Conditions. Not shown for FR–GB and BE–GB (ENTSO-E's open-data list excludes data provided by IFA and Nemo Link). Not in `downloads/`.

**Ember.** Installed capacity by fuel per country on the country pages: Ember, Yearly Electricity Data (CC BY 4.0), https://files.ember-energy.org/public-downloads/generation/outputs/release_generation_yearly_global.csv (read 2026-12-02). Not in `downloads/`.

**SMARD.de.** The page "The market today" and `data/live/` (fetched daily by `.github/workflows/market-today.yml`): Bundesnetzagentur | SMARD.de, licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/; terms: https://www.smard.de/en/datennutzung). Changes: hourly values reduced to daily means and sums; the latest day hour by hour.
