# Chapter 6. Integration of AI with GIS, Remote Sensing, Geostatistics, and Numerical Modeling

## Learning objectives

Design spatially explicit workflows; integrate remote sensing and GIS data at appropriate scales; distinguish geostatistical interpolation from ML prediction; develop and test hybrid and physics-informed groundwater models.

## 6.1. Principles of geospatial artificial intelligence (GeoAI)

GeoAI applies learning methods to geographically referenced observations, imagery, networks and fields. Spatial dependence violates the assumption that all samples are independent. Nearby training and test samples may share geology or measurements, making a random split optimistic for prediction at new locations. Define CRS, spatial support, prediction extent, block geometry and distance from training data. Geographic coordinates may help interpolation but can encode study-specific location rather than transferable physical mechanisms.

## 6.2. Integration of GIS, remote sensing, and machine learning

Start with a common coordinate system, valid study boundary and appropriate resolution. Reproject rasters with suitable resampling, derive terrain attributes, encode categorical maps, align acquisition periods and extract features at wells. Use spatial joins with documented geometry and avoid sampling predictors from a groundwater map built using the test wells. Train a pipeline on labeled points, predict at valid grid cells, export georeferenced rasters with CRS and nodata, and map uncertainty and extrapolation. Test the entire workflow on withheld spatial blocks.

## 6.3. Satellite-derived datasets for groundwater and watershed investigations

| Dataset type | Example | Limitation |
|---|---|---|
| Precipitation | CHIRPS, GPM IMERG | Product and station biases, time aggregation |
| Terrain | SRTM, Copernicus DEM | Surface vs bare-earth elevation, vertical datum |
| Optical imagery | Landsat, Sentinel-2 | Cloud, seasonal compositing, spatial support |
| Soil moisture | SMAP | Near-surface measurement and coarse footprint |
| Water storage | GRACE/GRACE-FO | Total storage anomaly, coarse effective resolution |
| Evapotranspiration | MODIS ET | Model-derived, not direct groundwater ET |

A fine-resolution output map created by resampling a coarse product does not create new independent information. Evaluate scale mismatch and temporal lag. Consult the [data appendix](../appendices/datasets.md) for official product portals and metadata.

## 6.4. AI-based analysis of geological, geomorphological, and structural controls on groundwater occurrence

Extract meaningful geological variables: lithology class, regolith thickness, distance to interpreted faults, fracture density, geomorphological unit and topographic convergence. The topographic wetness index is often $\ln(a/\tan\beta)$ where $a$ is specific catchment area and $\beta$ slope angle; use consistent units and handle flat cells. Mapped lineaments can represent roads or image artifacts, not hydraulically open fractures. Geological boundaries and field validation matter; ML importance for lineament density does not prove fracture transmissivity.

## 6.5. Machine learning applications in groundwater potential mapping

Build an observation table with well IDs, labels and predictor values, reserve independent spatial blocks, compare models, and predict a continuous probability or yield raster. Class breaks such as low/medium/high are communication decisions; retain the continuous raster and explain the thresholds. Check calibration, extrapolation and sensitivity to class imbalance and pseudo-absence generation. Field verification should include diverse predicted classes and geological settings, not only highly suitable pixels.

## 6.6. Integration of geostatistics and machine learning for spatial prediction

A sample semivariogram estimates spatial dependence:

$$\hat\gamma(d)=\frac{1}{2N(d)}\sum_{(i,j)\in N(d)}[z(x_i)-z(x_j)]^2.$$

A fitted variogram may include nugget, sill and range, and anisotropy. Ordinary kriging estimates a weighted linear combination with weights summing to one, using modeled covariance and unbiasedness constraints. Regression kriging combines a regression trend with kriged residuals: $\hat z(x)=f(X(x))+\hat e(x)$. Fit the trend and residual variogram using training data only; evaluate against IDW, kriging and ML without residual correction. Kriging variance is conditional on covariance assumptions and is not a complete uncertainty estimate for a learned trend.

## 6.7. Coupling AI techniques with numerical groundwater flow and transport models

A numerical model discretizes governing equations, boundary conditions, sources/sinks and material properties. MODFLOW 6 can represent saturated groundwater flow and transport via coupled models. ML can approximate simulator outputs, estimate parameters, emulate a flux component, or correct residual bias. Train surrogates on a designed ensemble spanning plausible conductivity, recharge, pumping and boundary conditions. Group splits by simulation scenario, rather than treating every time step or grid cell as independent. Compare water budgets and gradients against the original simulator and validate proposed management alternatives in the full model. [Getting Started with MODFLOW](https://gw-project.org/books/getting-started-with-modflow/) provides a numerical modeling foundation.

## 6.8. Hybrid modeling approaches for groundwater recharge and resource assessment

Hybrid models may use physical features, replace a process component with a learned closure, correct errors in physical predictions or jointly optimize a model and a learned component. For example, $\hat h=h_{phys}+f(X)$ is a residual-correction hybrid. This may improve hindcast accuracy but does not automatically conserve water. A constrained alternative learns recharge or conductance and passes that quantity through a groundwater balance model. Compare pure physics, pure ML and hybrid models on independent periods, especially drought and wet extremes.

## 6.9. Physics-informed machine learning and physical constraint-based modeling

For a steady one-dimensional confined flow problem with constant conductivity, $K h''+W=0$. A physics-informed neural network approximates $h_\theta(x)$ and minimizes

$$\mathcal L=\mathcal L_{obs}+\lambda_p\frac1N\sum_j|K h_\theta''(x_j)+W|^2+\lambda_b\mathcal L_{boundary}.$$

Automatic differentiation computes derivatives at collocation points. Residual units and loss scales matter; nondimensionalize or choose physically meaningful scales. Boundary and initial conditions must be consistent. A soft penalty does not ensure exact conservation. Hard parameterizations, differentiable numerical solvers and conservative architectures can enforce some constraints more directly. PINNs can be difficult to optimize for heterogeneous coefficients, discontinuities and multiscale flow. Compare against numerical solutions and report residual error separately from observation error. See [Tartakovsky et al. (2020)](https://doi.org/10.1029/2019WR026731) and [Secci et al. (2026)](https://doi.org/10.1016/j.jhydrol.2026.136499).

## 6.10. Applications of AI in integrated groundwater resource management

Link groundwater models with climate, surface-water and land-use models to evaluate system-wide tradeoffs. A prediction tool should identify where and when a result is reliable and disclose uncertainty before supporting allocation or infrastructure choices. Avoid double-counting recharge and river leakage when combining independently trained components. Define operational update cadence, observation assimilation, validation against system fluxes and governance responsibilities. Integrated management ultimately needs stakeholder-defined objectives and physical feasibility checks.

## Worked calculation

For a one-dimensional aquifer between heads 20 m at $x=0$ and 10 m at $x=1000$ m with constant $K=10$ m/day and no recharge, $dh/dx=-0.01$ and specific discharge is 0.1 m/day toward increasing $x$. A surrogate predicting the opposite gradient violates the given physical conditions even if its pointwise errors are small.

## Practical session and exercises

[Lab 6: spatial and physics-guided learning](../labs/06-spatial-physics.ipynb) compares random and blocked spatial validation, IDW, ML plus residual interpolation and a physical groundwater solver with a surrogate and physics-residual model.

1. Explain how to harmonize a 30 m DEM, 1 km rainfall and well point observations without inventing spatial detail.
2. Design an independent spatial validation scheme for a basin with clustered wells.
3. Compare IDW and regression kriging and identify situations where the latter can fail.
4. Derive a boundary-consistent solution to the one-dimensional flow equation in the worked example.
5. Propose a simulator ensemble for a surrogate supporting drought management.

## Reading

[Geocomputation with Python](https://py.geocompx.org/); [Cloud-Based Remote Sensing with Google Earth Engine](https://doi.org/10.1007/978-3-031-26588-4); [Roberts et al. (2017)](https://doi.org/10.1111/ecog.02881); [Tartakovsky et al. (2020)](https://doi.org/10.1029/2019WR026731); [Secci et al. (2026)](https://doi.org/10.1016/j.jhydrol.2026.136499).


Additional reading: [Soylu et al. (2026)](https://doi.org/10.1029/2025WR040312) for a HYDRUS-1D emulator linked to satellite observations.
