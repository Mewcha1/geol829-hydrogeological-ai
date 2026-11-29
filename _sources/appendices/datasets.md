# Data sources and real-data practical work

All eight core notebooks generate their own clearly labeled synthetic datasets with fixed seeds. This permits offline execution and a controlled comparison of modeling approaches. The doctoral project should use a documented real dataset, obtained under the appropriate permissions. The table below identifies potential sources; availability and coverage vary by region and product.

| Source | Data | Use and limitation |
|---|---|---|
| [USGS Water Data](https://waterdata.usgs.gov/) and [API download](https://api.waterdata.usgs.gov/download/) | Well locations and groundwater levels; continuous/daily series where available | Well hydrographs, gap analysis and forecasting; inspect measurement parameter, units and datum. US-focused. |
| [USGS shallow-groundwater nitrate model archive](https://doi.org/10.5066/P9RT579Z) | Training/testing tables, predictors and output raster | Reproduce or critique a published XGBoost workflow; CC0 data archive, potentially large. |
| [Water Quality Portal](https://www.waterqualitydata.us/) | Discrete chemical measurements | Nitrate/ions; inspect methods, detection limits and sample identifiers. |
| [IGRAC](https://www.un-igrac.org/) | Groundwater information and monitoring resources | International coverage varies; check access restrictions. |
| [CHIRPS](https://www.chc.ucsb.edu/data/chirps) | Gridded precipitation | Antecedent rainfall features; validate against stations. |
| [NASA GPM](https://gpm.nasa.gov/data) | Satellite precipitation | Event or seasonal forcing; retrieval uncertainty. |
| [NASA GRACE](https://grace.jpl.nasa.gov/data/get-data/) | Total water storage anomalies | Regional storage assessment; subtract other components before estimating groundwater. |
| [NASA Earthdata](https://www.earthdata.nasa.gov/) | SMAP, MODIS and terrain products | Soil moisture, ET, vegetation and topography; inspect product documentation. |
| [USGS EarthExplorer](https://earthexplorer.usgs.gov/) | Landsat and elevation products | LULC, NDVI and terrain attributes. |
| [Copernicus Data Space](https://dataspace.copernicus.eu/) | Sentinel imagery and elevation products | Surface reflectance, land-cover features; cloud masks. |
| [ISRIC SoilGrids](https://soilgrids.org/) | Soil-property predictions | Soil texture and uncertainty; not direct aquifer hydraulic properties. |
| [HydroSHEDS](https://www.hydrosheds.org/) | Hydrography, basin boundaries | Drainage distances and delineation; choose correct scale. |
| [Google Earth Engine catalog](https://developers.google.com/earth-engine/datasets) | Multiple geospatial products | Feature extraction and temporal aggregation; access account and product terms apply. |
| Regional/institutional records | Boreholes, geophysics, pumping tests, climate and chemistry | For Ethiopian applications, request permission from relevant water bureaus, geological agencies and research institutions. No availability of a specific dataset is assumed. |

## Dataset metadata template

| Field | Example or requirement |
|---|---|
| Source, version, license | Data provider and original URL; retrieval date |
| Location | Well ID, coordinates, CRS, screen interval |
| Time | Date/time, timezone, frequency, observation vs forecast issue time |
| Target | Definition, units, reference elevation, measurement method |
| Predictor | Definition, units, resolution, availability and lag |
| Quality | Flags, detection limit, uncertainty, missing-data code |
| Validation | Group, spatial block, event, time period and held-out status |

## Real-data practical: groundwater levels

1. Visit the USGS API download form, select a monitoring location with a long groundwater record, choose the desired groundwater-level parameter and daily statistic, and download CSV data plus metadata. Alternatively use an authorized local dataset. Confirm which parameter represents head elevation or depth to water, and verify its units. Record the ID, datum, period and source.
2. Inspect the CSV and quality flags. Extract one well and one consistent measurement series; convert depth to elevation only when the measuring-point elevation is known. Convert feet to metres with 0.3048 m/ft. Create a standardized local file named `well_daily.csv` with columns `date,head_m` (one daily value per date, same datum); preserve the original file separately. Missing days must remain missing.
3. Open [the real-data notebook](../labs/09-real-data.ipynb), upload the standardized CSV beside it, and run all cells. It compares lag-based linear regression with persistence for a one-day forecast; no external data are downloaded automatically. If the file is absent, a clearly labeled synthetic dry run executes instead.
4. Extend the exercise by joining observed rainfall at issue time, checking availability and independent time blocks. Report gap handling, skill against persistence, extreme events and forecast limitations.

## Real-data spatial extension

Using authorized borehole data, select a projected CRS, harmonize raster inputs, and extract predictor values at wells using QGIS or Python (`geopandas`, `rasterio`). Export a CSV with IDs, coordinates, observed target, geology, terrain and rainfall. Adapt the spatial split from Lab 6, preserve blocked validation and map predictions only where inputs are valid. Document predictor resolution and any unsupported extrapolation. Do not publish exact sensitive well locations without permission.
