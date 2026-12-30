# HeatShield Vancouver — Data Sources

## 1. Drinking fountains

- Publisher: City of Vancouver
- Dataset: Drinking fountains
- Source: https://opendata.vancouver.ca/explore/assets/drinking-fountains/
- Format: GeoJSON
- Spatial resolution: Individual facility
- Download date: 2026-12-29 (verify)
- Licence: Open Government Licence – Vancouver
- Licence URL: https://opendata.vancouver.ca/pages/licence/
- Original records: TBD
- Processed records: TBD
- Application: Facility discovery and water access

### Limitations

- Seasonal operation may vary.
- Live operational status is not guaranteed.
- Records without usable coordinates are excluded from mapping.

## 2. Historical weather

- Publisher: Environment and Climate Change Canada (ECCC)
- Dataset: Historical Climate Data — Hourly Observations
- Source: https://climate.weather.gc.ca/
- Station: Vancouver Intl A
- Climate ID: 1108395
- Format: CSV
- Temporal resolution: Hourly
- Sample period: July 2024
- Download date: 2026-12-29 (verify)
- Licence: Open Government Licence – Canada
- Licence URL: https://open.canada.ca/en/open-government-licence-canada
- Time convention: Local Standard Time (LST), PST (UTC−08:00)
- Expected records: 744 (31 days × 24 hours)
- Application: Temperature prediction

### Limitations

- Single-station observations.
- Limited neighbourhood-level representation.
- Missing observations require investigation.
- Timestamps do not automatically account for daylight saving time.
- One month of observations is insufficient for modelling
  long-term seasonal temperature patterns.

## 3. Neighbourhood boundaries

- Publisher: City of Vancouver
- Dataset: Local area boundary
- Source: https://opendata.vancouver.ca/explore/assets/local-area-boundary/
- Format: GeoJSON
- Spatial resolution: Local planning area
- Expected features: 22
- Download date: 2026-12-29 (verify)
- Licence: Open Government Licence – Vancouver
- Licence URL: https://opendata.vancouver.ca/pages/licence/
- Application: Interactive map and spatial analysis

### Limitations

- Planning boundaries may differ from commonly recognised
  neighbourhood boundaries.
- Neighbourhood-level aggregation may conceal local variations
  in heat exposure.

## 4. Public trees

- Publisher: City of Vancouver
- Dataset: Public trees
- Source: https://opendata.vancouver.ca/explore/assets/public-trees/
- Format: GeoJSON (if exported as GeoJSON)
- Spatial resolution: Individual tree
- Download date: 2026-12-29 (verify)
- Licence: Open Government Licence – Vancouver
- Licence URL: https://opendata.vancouver.ca/pages/licence/
- Application: Approximate tree coverage along routes

### Limitations

- Excludes many privately owned trees.
- Some records lack coordinates.
- Tree proximity does not directly measure shade.
- Shade varies with tree size, canopy density, season and time of day.

## 5. Regional canopy

- Publisher: Metro Vancouver
- Candidate dataset: 2014 and 2020 Tree Canopy Cover
  and Impervious Surface
- Source: https://open-data-portal-metrovancouver.hub.arcgis.com/
- Application: Environmental analysis and canopy coverage estimation
- Download date: Not yet downloaded
- Licence: Pending dataset-specific verification
- Status: Investigating geographical resolution and download access

### Limitations

- Historical canopy coverage may differ from current conditions.
- Spatial resolution and suitability for route-level analysis
  require verification.

## 6. Data attribution

### City of Vancouver

Contains information licensed under the Open Government Licence – Vancouver.

https://opendata.vancouver.ca/pages/licence/

Applicable datasets:

- Drinking fountains
- Local area boundary
- Public trees

### Government of Canada

Contains information licensed under the Open Government Licence – Canada.

https://open.canada.ca/en/open-government-licence-canada

Applicable datasets:

- Historical Climate Data — Hourly Observations

### Modifications

HeatShield Vancouver may clean, filter, transform, aggregate and
combine the original datasets for analysis, machine learning and
visualisation.

All derived predictions, recommendations and interpretations are
the responsibility of HeatShield Vancouver.

This project is independent and is not endorsed by the original
data providers.

### Redistribution

Original and processed datasets retain their applicable source
licences. Attribution must be preserved when redistributing data.

Datasets with unverified licensing conditions will not be
redistributed until their terms have been confirmed.