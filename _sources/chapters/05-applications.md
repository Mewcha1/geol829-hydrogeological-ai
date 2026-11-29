# Chapter 5. Applications of AI and ML in Groundwater Assessment and Management

## Learning objectives

Formulate defensible models for groundwater potential, recharge, storage, hydraulic properties, productivity and quality; distinguish observable labels from indirect estimates; evaluate predictions for management decisions.

## Course contents

The following lessons follow the approved syllabus in its original sequence. Each has scientific notes, a groundwater example, an exercise and linked readings.

1. [5.1. Groundwater potential zone assessment and mapping](05-01.md)
2. [5.2. Groundwater recharge estimation and prediction](05-02.md)
3. [5.3. Groundwater-level fluctuation and storage prediction](05-03.md)
4. [5.4. Aquifer hydraulic parameter estimation](05-04.md)
5. [5.5. Groundwater occurrence and productivity prediction](05-05.md)
6. [5.6. Groundwater quality assessment and prediction](05-06.md)
7. [5.7. Groundwater contamination vulnerability and risk assessment](05-07.md)
8. [5.8. Groundwater-surface water interaction analysis](05-08.md)
9. [5.9. Climate variability and groundwater response prediction](05-09.md)
10. [5.10. Groundwater abstraction and sustainable resource management](05-10.md)

## Worked calculation

In an illustrative 5 km² unconfined aquifer with $S_y=0.15$ and uniform head decline of 0.4 m, $\Delta V=0.15(5\times10^6)(-0.4)=-300{,}000$ m³. The negative sign denotes storage loss. This cannot be assigned entirely to pumping without evaluating recharge and groundwater exchange.

## Interactive groundwater balance explorer

Use the browser-based <a href="../_static/groundwater-explorer.html">groundwater balance explorer</a> to vary recharge, abstraction and specific yield without a Python kernel.

## Practical session and exercises

[Lab 5: groundwater applications](../labs/05-groundwater-applications.ipynb) builds synthetic recharge, productivity, hydraulic conductivity and quality models, evaluates thresholds and computes storage/exchange.

1. Design a potential-zone study using successful and failed boreholes; justify spatial blocks and an independent drilling validation campaign.
2. Compare estimated recharge from a water budget and the water-table fluctuation method, noting assumptions and uncertainty.
3. Explain why GRACE cannot be interpreted as local well-scale groundwater level.
4. Propose a monitoring design that separates natural mineralization from agricultural nitrate.
5. Formulate a groundwater abstraction decision with an ecological constraint and a surrogate verification step.

## Reading

[Gambela groundwater mapping (2023)](https://doi.org/10.2166/nh.2023.083); [Martínez-Santos et al. (2026)](https://doi.org/10.1007/s13201-026-02964-1); [Majumdar et al. (2020)](https://doi.org/10.1029/2020WR028059); [Groundwater Project free books](https://gw-project.org/books/); [NASA GRACE](https://grace.jpl.nasa.gov/).


Additional reading: [Soylu et al. (2026)](https://doi.org/10.1029/2025WR040312) for a satellite-driven recharge emulator; discuss the distinction between simulated subsurface flux at a fixed depth and actual water-table recharge. [Xie et al. (2025)](https://doi.org/10.1016/j.ejrh.2025.102227) for groundwater chemistry.
