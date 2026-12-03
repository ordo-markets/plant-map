# plants_open_v1.csv — sources, licences and attribution

Built 2026-12-03. 75,009 plants, 2,849.4 GW. A research dataset, not an official register. Every row carries its own `source` and `license`; the attribution each source requires:

- **GEM-GIPT** (25,487 rows) — CC BY 4.0. Global Energy Monitor, Global Integrated Power Tracker, March 2026 release. CC BY 4.0.
- **WRI** (6,006 rows) — CC BY 4.0. World Resources Institute, Global Power Plant Database v1.3.0. CC BY 4.0.
- **MaStR** (7,458 rows) — dl-de/by-2-0. Bundesnetzagentur für Elektrizität, Gas, Telekommunikation, Post und Eisenbahnen, Marktstammdatenregister (https://www.marktstammdatenregister.de/MaStR/Datendownload), Datenlizenz Deutschland – Namensnennung – Version 2.0 (www.govdata.de/dl-de/by-2-0). Aggregated and geolocated by this project.
- **EIA-860** (8,308 rows) — US public domain. U.S. Energy Information Administration, Form EIA-860 (public domain).
- **ODRE-RTE** (27,711 rows) — Licence Ouverte 2.0. RTE, Enedis, EDF SEI, ELD via ODRÉ, Registre national des installations de production et de stockage d'électricité (fetched 2026-06-06). Licence Ouverte 2.0 (Etalab).
- **opendata.swiss BFE/Pronovo** (39 rows) — opendata.swiss terms_by. Swiss Federal Office of Energy (BFE), Electricity production plants (https://www.bfe.admin.ch/elektrizitaetsproduktionsanlagen). Open use; source must be provided.

Not in this file: the GEM utility-scale solar records taken from TransitionZero's Solar Asset Mapper (CC BY-NC 4.0; marked by an Other-IDs entry beginning "TZ:" in GEM's Global Solar Power Tracker, February 2026, matched to the integrated tracker by GEM unit ID), OPSD rows (no data licence stated), OpenStreetMap rows (ODbL; not in v1). They are counted on the site.

The compilation (the union, the de-duplication and the fuel mapping) is offered under CC BY 4.0; cite it as "ordo-markets plant map v1.2 (2026-12-03)" together with the sources above.

## Figures shown on the site, not in this file

- **ENTSO-E** — Contains data from the ENTSO-E Transparency Platform (Article 11.1.a, 2025), licensed under CC BY 4.0. Changes: hourly values reduced to a yearly mean and 95th percentile per border and direction. Licence: https://creativecommons.org/licenses/by/4.0/. Source: https://transparencyplatform.zendesk.com/hc/en-us/articles/40921911218961-Legal-Terms-and-Conditions. Not shown for FR–GB and BE–GB (IFA and Nemo Link are excepted from ENTSO-E's open-data list).
