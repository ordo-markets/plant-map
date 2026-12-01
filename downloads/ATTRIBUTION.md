# plants_open_v1.csv — sources, licences and attribution

Built 2026-11-30. 62,620 plants, 2,755.3 GW. A research dataset, not an official register. Every row carries its own `source` and `license`; the attribution each source requires:

- **GEM-GIPT** (13,098 rows) — CC BY 4.0. Global Energy Monitor, Global Integrated Power Tracker, March 2026 release. CC BY 4.0.
- **WRI** (6,006 rows) — CC BY 4.0. World Resources Institute, Global Power Plant Database v1.3.0. CC BY 4.0.
- **MaStR** (7,458 rows) — dl-de/by-2-0. Bundesnetzagentur für Elektrizität, Gas, Telekommunikation, Post und Eisenbahnen, Marktstammdatenregister (https://www.marktstammdatenregister.de/MaStR/Datendownload), Datenlizenz Deutschland – Namensnennung – Version 2.0 (www.govdata.de/dl-de/by-2-0). Aggregated and geolocated by this project.
- **EIA-860** (8,308 rows) — US public domain. U.S. Energy Information Administration, Form EIA-860 (public domain).
- **ODRE-RTE** (27,711 rows) — Licence Ouverte 2.0. RTE, Enedis, EDF SEI, ELD via ODRÉ, Registre national des installations de production et de stockage d'électricité (fetched 2026-06-06). Licence Ouverte 2.0 (Etalab).
- **opendata.swiss BFE/Pronovo** (39 rows) — opendata.swiss terms_by. Swiss Federal Office of Energy (BFE), Electricity production plants (https://www.bfe.admin.ch/elektrizitaetsproduktionsanlagen). Open use; source must be provided.

Not in this file: GEM utility-scale solar (the release marks some solar records as CC BY-NC 4.0 and the file does not say which), OPSD rows (no data licence stated), OpenStreetMap rows (ODbL; not in v1). They are counted on the site.

The compilation (the union, the de-duplication and the fuel mapping) is offered under CC BY 4.0; cite it as "ordo-markets plant map v1 (2026-11-30)" together with the sources above.

## Figures shown on the site, not in this file

- **ENTSO-E** — Contains data from the ENTSO-E Transparency Platform (Article 11.1.a, 2025), licensed under CC BY 4.0. Changes: hourly values reduced to a yearly mean and 95th percentile per border and direction. Licence: https://creativecommons.org/licenses/by/4.0/. Source: https://transparencyplatform.zendesk.com/hc/en-us/articles/40921911218961-Legal-Terms-and-Conditions. Not shown for FR–GB and BE–GB (IFA and Nemo Link are excepted from ENTSO-E's open-data list).
