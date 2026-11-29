# Chapter 5. Applications of AI and ML in Groundwater Assessment and Management

## Learning objectives

Formulate defensible models for groundwater potential, recharge, storage, hydraulic properties, productivity and quality; distinguish observable labels from indirect estimates; evaluate predictions for management decisions.

## 5.1. Groundwater potential zone assessment and mapping

Define potential operationally: probability of a successful well, probability of yield above a specified threshold, or expected sustainable yield are different targets. Predictors may include lithology, slope, drainage density, fracture density, rainfall, soil, land cover and topographic indices. Use borehole outcomes with drilling depth and test protocol metadata. Absence of a recorded well is not proof of groundwater absence; pseudo-absence selection changes the classification problem. Compare a statistical or expert-weighted baseline with ML, use spatial holdouts, and map prediction uncertainty and areas outside the training domain. The [Gambela Plain study](https://doi.org/10.2166/nh.2023.083) offers an Ethiopian case for critical review, not a universal transferable model.

## 5.2. Groundwater recharge estimation and prediction

Recharge is water crossing the water table, not simply rainfall infiltration at the land surface. For a simplified long-term root-zone budget with negligible other terms,

$$R=P-ET-Q_s-\Delta S_{soil},$$

where all terms are depths over the same interval and area. Real systems may require irrigation, lateral flow and capillary rise terms. ML can predict recharge estimates using rainfall, PET, soil moisture, land cover, unsaturated thickness and soil properties. Specify the label source: water-table fluctuation, tracer, calibrated model or other estimate. For the water-table fluctuation method, $R\approx S_y\Delta h$ during a rise after accounting for recession; pumping and lateral groundwater flow may violate its assumptions. Validate against independent evidence and check long-term mass balance. Instantaneous recharge can exceed contemporaneous rainfall because of delayed drainage, irrigation or other inputs.

## 5.3. Groundwater-level fluctuation and storage prediction

Predict head at specified times or locations using meteorology, historical head, pumping and boundary conditions. For unconfined aquifers a first approximation is $\Delta V=S_yA\Delta h$ when specific yield and head change are uniform. For confined conditions use storativity and head changes, not specific yield. A spatially variable estimate integrates over area. Head changes cannot uniquely identify recharge because abstraction and exchange also affect storage. GRACE measures changes in total terrestrial water storage; groundwater anomalies require subtracting other storage components with propagated uncertainty. The coarse effective spatial resolution limits local-well interpretation.

## 5.4. Aquifer hydraulic parameter estimation

Hydraulic conductivity $K$, transmissivity $T=Kb$ for a homogeneous saturated thickness $b$, specific yield and storativity control flow and storage. ML can estimate parameters from pumping-test curves, lithology, geophysics and calibrated simulations. Use a log target for positive conductivity spanning orders of magnitude. Inversion is often nonunique: several combinations of recharge and conductivity may reproduce heads. Do not train and evaluate using the same simulator realizations or spatially adjacent realizations without accounting for dependence. Verify against independent pumping tests, gradients and fluxes; propagate uncertainty into model predictions.

## 5.5. Groundwater occurrence and productivity prediction

Well yield depends on aquifer transmissivity, drawdown, well design and pumping test conditions. Specific capacity $Q/s$ may provide a more comparable indicator when test conditions are documented, but it is not exactly transmissivity. Fit regression for quantitative yields, or classifiers for a documented success criterion. Include unsuccessful wells and avoid sampling bias toward drilled locations. A model intended for drilling decisions should be evaluated on wells not used to define predictor weights or map classes. Report expected false-positive drilling costs and uncertainty, not only AUC.

## 5.6. Groundwater quality assessment and prediction

Predict concentrations or threshold exceedances using hydrogeology, land use, depth, age/redox indicators, agricultural intensity and other measurable factors. Nitrate, salinity, arsenic and fluoride have distinct controlling processes; a single generic model is rarely adequate. Convert nitrate as N and nitrate as ion correctly: $NO_3\approx 4.43\,NO_3\text{-}N$ by mass. Document analytical limits and censored observations. For a concentration prediction, use MAE/RMSE and examine error at high concentrations; for exceedance use calibration, recall and precision. A health-related threshold must come from the relevant jurisdiction and species definition. Synthetic teaching thresholds are not regulatory recommendations.

## 5.7. Groundwater contamination vulnerability and risk assessment

Intrinsic vulnerability concerns susceptibility of the aquifer; specific vulnerability concerns a contaminant; risk additionally involves hazard/loading and consequences to receptors. A DRASTIC-style index is not a measured contamination probability. ML may incorporate depth, recharge, aquifer media, soil, topography, vadose zone and conductivity, along with contaminant sources. Distinguish a model trained on measured exceedances from an index trained on expert-weighted classes. Assess errors near drinking-water sources and avoid using predicted low risk as a substitute for monitoring.

## 5.8. Groundwater–surface water interaction analysis

At a simplified stream boundary, $Q_{sw\to gw}=C(h_{sw}-h_{gw})$, with conductance $C$ in area/time and flux in volume/time. Positive means stream water enters groundwater under this convention. A head difference alone does not establish exchange magnitude, and streambed disconnection can invalidate the linear expression. ML can estimate exchange flux or classify gaining/losing states using paired stage and head, temperature, discharge, streambed properties and model outputs. Train across seasons and river stages; validate flux estimates using independent seepage or tracer data where available. For coastal systems, account for density effects before interpreting head gradients.

## 5.9. Climate variability and groundwater response prediction

Rainfall intensity, duration, PET and sea-level boundary conditions can shift recharge and heads. Train/test performance under historical conditions does not guarantee validity under future SSP scenarios. Evaluate historical extremes, compare feature distributions and use process-based scenarios or hybrid models to explore out-of-domain inputs. Propagate climate-model, downscaling, forcing and groundwater-model uncertainty. A statistical climate response estimated from historical associations is conditional on assumptions about pumping, land use and boundary changes.

## 5.10. Groundwater abstraction and sustainable resource management

Predict abstraction from measured pumping, crop demand, energy use or remotely sensed irrigated area, with careful distinction between consumptive use and withdrawal. A management model needs a water budget, ecological constraints, water-quality risks and uncertainty, not merely a target annual yield. A surrogate can approximate a calibrated simulator during optimization, but proposed policies should be checked with the original simulator and field evidence. Discuss allocation objectives, equity, minimum streamflow, drawdown limits and uncertainty under drought.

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
