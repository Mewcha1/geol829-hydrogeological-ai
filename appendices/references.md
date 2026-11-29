# Reference library

## Open textbooks and technical resources

| Resource | Recommended use |
|---|---|
| James, G., Witten, D., Hastie, T., Tibshirani, R., & Taylor, J. (2023). [An Introduction to Statistical Learning with Applications in Python](https://www.statlearning.com/). Springer. | Core textbook; chapters 1–4 and 7 of this course. Free author PDF and [Python resources](https://www.statlearning.com/resources-python). |
| [Machine Learning for Earth and Environmental Sciences](https://gse-unil.github.io/2026_MLEES_book/) (2026 edition, under active development). | Earth-science Python, ML, deep learning and trustworthy AI. |
| Zhang, A., Lipton, Z. C., Li, M., & Smola, A. J. [Dive into Deep Learning](https://d2l.ai/). | Neural networks, CNNs, recurrent models, optimization. |
| [Geocomputation with Python](https://py.geocompx.org/). | GIS, raster/vector workflows and spatial modeling. |
| Cardille, J. A., Crowley, M. A., Saah, D., & Clinton, N. E. (eds.). (2024). [Cloud-Based Remote Sensing with Google Earth Engine](https://doi.org/10.1007/978-3-031-26588-4). Springer. | Satellite products and remote sensing. |
| Winston, R. B. (2023). [Getting Started with MODFLOW](https://gw-project.org/books/getting-started-with-modflow/). The Groundwater Project. | Physical groundwater modeling, free book and exercise files. |
| [The Groundwater Project book catalog](https://gw-project.org/books/). | Hydrogeological principles, recharge, groundwater chemistry and modeling. |

## Published literature

The DOI links lead to publisher records. Some papers are open access; others may require institutional access or an author manuscript. No third-party full text or figures are reproduced here. Titles and publication details are provided for reading and attribution.

| Reference | Course use |
|---|---|
| Shen, C. (2018). [A transdisciplinary review of deep learning research and its relevance for water resources scientists](https://doi.org/10.1029/2018WR022643). *Water Resources Research*, 54, 8558–8593. | 1, 4, 8 |
| Nearing, G. S., et al. (2021). [What role does hydrological science play in the age of machine learning?](https://doi.org/10.1029/2020WR028091). *Water Resources Research*. | 1, 6, 8 |
| Martínez-Santos, P., et al. (2026). [AI-driven groundwater mapping: systematic review and implications for practical uptake](https://doi.org/10.1007/s13201-026-02964-1). *Applied Water Science*, 16, 264. | 1, 5, 8 |
| Roberts, D. R., et al. (2017). [Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure](https://doi.org/10.1111/ecog.02881). *Ecography*, 40, 913–929. | 2, 6, 7 |
| Breiman, L. (2001). [Random forests](https://doi.org/10.1023/A:1010933404324). *Machine Learning*, 45, 5–32. | 3 |
| Chen, T., & Guestrin, C. (2016). [XGBoost: A scalable tree boosting system](https://doi.org/10.1145/2939672.2939785). *Proceedings of KDD*. | 3 |
| [Application of advanced machine learning algorithms and geospatial techniques for groundwater potential zone mapping in Gambela Plain, Ethiopia](https://doi.org/10.2166/nh.2023.083) (2023). *Hydrology Research*, 54, 1246–1266. | 3, 5, 6; regional case study |
| Zhang, X., Dong, F., Chen, G., & Dai, Z. (2023). [Advance prediction of coastal groundwater levels with temporal convolutional and long short-term memory networks](https://doi.org/10.5194/hess-27-83-2023). *Hydrology and Earth System Sciences*, 27, 83–96. | 4, 5; coastal groundwater forecasting |
| Majumdar, S., Smith, R., Butler, J. J. Jr., & Lakshmi, V. (2020). [Groundwater withdrawal prediction using integrated multitemporal remote sensing data sets and machine learning](https://doi.org/10.1029/2020WR028059). *Water Resources Research*, 56, e2020WR028059. | 5, 6 |
| Tartakovsky, A. M., Ortiz Marrero, C. M., Perdikaris, P., Tartakovsky, G. D., & Barajas-Solano, D. A. (2020). [Physics-informed deep neural networks for learning parameters and constitutive relationships in subsurface flow problems](https://doi.org/10.1029/2019WR026731). *Water Resources Research*, 56, e2019WR026731. | 6, 8 |
| Secci, D., Todaro, V., & Gómez-Hernández, J. J. (2026). [Hybrid physics–AI modeling in hydrogeology: a review of concepts, applications, and challenges](https://doi.org/10.1016/j.jhydrol.2026.136499). *Journal of Hydrology*, 680, 136499. | 6, 8 |
| Knoben, W. J. M., Freer, J. E., & Woods, R. A. (2019). [Technical note: Inherent benchmark or not? Comparing Nash–Sutcliffe and Kling–Gupta efficiency scores](https://doi.org/10.5194/hess-23-4323-2019). *Hydrology and Earth System Sciences*, 23, 4323–4331. | 7 |
| Lundberg, S. M., & Lee, S.-I. (2017). [A unified approach to interpreting model predictions](https://proceedings.neurips.cc/paper_files/paper/2017/hash/8a20a8621978632d76c43dfd28b67767-Abstract.html). *Advances in Neural Information Processing Systems*, 30. | 7 |
| Dhapre, M., et al. (2025). [A systematic review of machine learning in groundwater monitoring](https://doi.org/10.1016/j.envsoft.2025.106549). *Environmental Modelling & Software*, 192, 106549. | 2, 5, 8 |
| Xie, Z., et al. (2025). [Machine learning approaches to identify hydrochemical processes and predict drinking water quality for groundwater environment in a metropolis](https://doi.org/10.1016/j.ejrh.2025.102227). *Journal of Hydrology: Regional Studies*, 58, 102227. | 3, 5 |
| Soylu, M. E., Entekhabi, D., & Bras, R. L. (2026). [Integrating satellite retrievals, numerical models, and machine learning for global groundwater recharge estimation](https://doi.org/10.1029/2025WR040312). *Water Resources Research*, 62, e2025WR040312. | 5, 6, 8 |

## Case-study reading prompts

For each paper, record the research question, aquifer context, observation and label sources, validation unit, baseline, performance metrics, uncertainty, interpretation and limits. For the Gambela case, examine the sampling and potential-class definitions. For Zhang et al., identify which inputs would actually be available at forecast issue time and compare lead times. For Tartakovsky et al., identify measured variables versus unknown constitutive relations and discuss identifiability. For Secci et al., compare the roles assigned to physical knowledge across model categories.

## Software references

[scikit-learn user guide](https://scikit-learn.org/stable/user_guide.html), [XGBoost](https://xgboost.readthedocs.io/), [PyTorch](https://pytorch.org/tutorials/), [SHAP](https://shap.readthedocs.io/), [FloPy](https://flopy.readthedocs.io/), [USGS MODFLOW 6](https://www.usgs.gov/software/modflow-6-usgs-modular-hydrologic-model), [QGIS](https://docs.qgis.org/), [Google Earth Engine](https://developers.google.com/earth-engine/).


## Additional topic-specific publications and resources

- [Wunsch, Liesch and Broda (2021), Groundwater level forecasting with artificial neural networks: comparison of LSTM, CNN and NARX](https://doi.org/10.5194/hess-25-1671-2021).
- [Karniadakis et al. (2021), Physics-informed machine learning](https://doi.org/10.1038/s42254-021-00314-5).
- [Podgorski and Berg (2020), Global threat of arsenic in groundwater](https://doi.org/10.1126/science.aba1510).
- [Ransom et al. (2021 online), Machine learning predictions of nitrate in groundwater used for drinking supply in the conterminous United States](https://pubs.usgs.gov/publication/70225673).
- [Ester et al. (1996), A density-based algorithm for discovering clusters in large spatial databases with noise](https://cdn.aaai.org/KDD/1996/KDD96-037.pdf).
- [scikit-learn user guide (technical documentation and examples)](https://scikit-learn.org/stable/user_guide.html).
- [USGS public nitrate modeling data release](https://doi.org/10.5066/P9RT579Z) — optional real-data assignment.
- [ISLP author teaching slides and notebooks](https://www.statlearning.com/resources-python) — review author reuse terms before redistribution.
