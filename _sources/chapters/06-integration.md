# Chapter 6. Integration of AI with GIS, Remote Sensing, Geostatistics, and Numerical Modeling

## Learning objectives

Design spatially explicit workflows; integrate remote sensing and GIS data at appropriate scales; distinguish geostatistical interpolation from ML prediction; develop and test hybrid and physics-informed groundwater models.

## Course contents

The following lessons follow the approved syllabus in its original sequence. Each has scientific notes, a groundwater example, an exercise and linked readings.

1. [6.1. Principles of geospatial artificial intelligence (GeoAI)](06-01.md)
2. [6.2. Integration of GIS, remote sensing, and machine learning](06-02.md)
3. [6.3. Satellite-derived datasets for groundwater and watershed investigations](06-03.md)
4. [6.4. AI-based analysis of geological, geomorphological, and structural controls on groundwater occurrence](06-04.md)
5. [6.5. Machine learning applications in groundwater potential mapping](06-05.md)
6. [6.6. Integration of geostatistics and machine learning for spatial prediction](06-06.md)
7. [6.7. Coupling AI techniques with numerical groundwater flow and transport models](06-07.md)
8. [6.8. Hybrid modeling approaches for groundwater recharge and resource assessment](06-08.md)
9. [6.9. Physics-informed machine learning and physical constraint-based modeling](06-09.md)
10. [6.10. Applications of AI in integrated groundwater resource management](06-10.md)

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
