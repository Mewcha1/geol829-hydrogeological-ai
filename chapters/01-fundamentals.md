# Chapter 1. Fundamentals of AI and Machine Learning in Hydrogeology

## Learning objectives

Distinguish AI, ML and deep learning; formulate prediction and inference problems; identify hydrogeological data sources; explain physical and statistical model differences; establish meaningful baselines and recognize limits of prediction.

## 1.1. Development and evolution of AI and ML in hydrogeological sciences

Early hydrogeological computation emphasized analytical solutions, deterministic numerical models and statistical regionalization. Geostatistics made spatial dependence explicit through variograms and kriging. Artificial neural networks subsequently offered a flexible alternative for nonlinear rainfall–head and water-quality relations. Tree ensembles and kernel methods gained popularity for heterogeneous tabular and spatial predictors; deep networks expanded applications to sequential and gridded observations. The contemporary direction is not simply replacement of physics, but an integration of observations, process simulation and statistical learning. See [Shen (2018)](https://doi.org/10.1029/2018WR022643) and [Secci et al. (2026)](https://doi.org/10.1016/j.jhydrol.2026.136499).

A useful historical distinction is between **prediction**, **parameter estimation**, **process explanation**, and **decision support**. Improvements in prediction do not automatically advance the other three. A neural network can reproduce an observed head record but still be unreliable under a new pumping regime. Scientific progress requires evaluating the predictions against hydrogeological knowledge and independent evidence.

## 1.2. Fundamental concepts of AI, machine learning, and deep learning

AI is the broad field of computational systems performing tasks associated with intelligent behavior. ML is a subset in which an algorithm estimates a relationship from data; deep learning is a family of ML methods using multi-layer neural networks. AI also includes knowledge-based reasoning, optimization and generative methods. A groundwater model can use ML without being a deep neural network.

Consider $n$ labeled examples $(\mathbf{x}_i,y_i)$. A supervised estimator learns parameters $\theta$ by minimizing a loss:

$$\hat\theta=\arg\min_\theta\left[\frac1n\sum_{i=1}^{n}L(y_i,f_\theta(\mathbf{x}_i))+\lambda\Omega(\theta)\right].$$

Here $\mathbf{x}$ contains predictors, $y$ is the target, $L$ penalizes error, and $\Omega$ discourages complexity. For groundwater-head regression, squared error has units m². A classification model instead predicts a probability of an event, such as nitrate exceeding a stated threshold. Parameters are learned from training samples; hyperparameters such as tree depth or regularization are selected using validation data.

```{admonition} Example: formulate the task first
:class: note
Predict tomorrow's hydraulic head at a monitored well using rainfall observed through today, today's head and scheduled pumping. Define the forecast issue time, lead time, datum, available inputs and evaluation period before selecting an algorithm. A retrospective estimate using tomorrow's measured rainfall is a different task.
```

## 1.3. Types and classification of machine learning algorithms

| Learning type | Information | Example in hydrogeology |
|---|---|---|
| Supervised regression | Continuous labels | Predict well yield or head |
| Supervised classification | Discrete labels | Predict nitrate exceedance |
| Unsupervised learning | Predictors without labels | Discover hydrochemical groups |
| Semi-supervised learning | Few labels, many unlabeled data | Regional mapping with sparse boreholes |
| Self-supervised learning | Targets constructed from data | Learn representations of satellite or time-series inputs |
| Reinforcement learning | State, action, reward | Explore abstraction policies in a validated simulator |

These categories concern how the model learns, not its architecture. An ANN may be trained for supervised regression, classification or self-supervised representation learning. Ensemble learning aggregates estimators; transfer learning adapts information learned in one domain to another. Neither is a mutually exclusive learning category.

## 1.4. Data-driven versus conventional statistical and physical-based modeling approaches

Darcy's law expresses a physical relationship:

$$\mathbf{q}=-\mathbf{K}\nabla h,$$

where $\mathbf{q}$ is specific discharge (m/day), $\mathbf{K}$ is the conductivity tensor (m/day), and $h$ is hydraulic head (m). Saturated confined groundwater flow can be written as

$$S_s\frac{\partial h}{\partial t}=\nabla\cdot(\mathbf{K}\nabla h)+W,$$

where specific storage $S_s$ has units m⁻¹ and volumetric source $W$ has units day⁻¹. Boundary conditions, initial conditions and aquifer properties are needed. Variable-density flow needs additional equations and careful treatment of head definitions.

| Approach | Strength | Limitation |
|---|---|---|
| Physical simulation | Conservation, boundary conditions, scenario analysis | Parameter uncertainty, structural error, computational cost |
| Conventional regression | Transparent relationships and statistical inference under assumptions | Limited form; residual dependence can invalidate inference |
| ML | Nonlinear patterns, high-dimensional predictors, efficient inference | Data dependence, extrapolation risk, limited causal interpretation |
| Hybrid model | Uses complementary physical and learned components | Coupled errors and validation complexity |

Statistics and ML overlap; linear regression is both a statistical method and a supervised algorithm. A physical model is not automatically accurate either: uncertainty in hydraulic conductivity or recharge may dominate. Compare methods against the same target, data and deployment conditions.

## 1.5. Characteristics and sources of hydrogeological datasets

Hydraulic head measurements have a vertical reference and screened interval; well yield depends on pumping duration and construction; hydrochemical concentrations require units, sampling dates and detection limits. Weather, land cover, soil, geology, geophysical logs and satellite imagery have different spatial and temporal support. A point measurement should not be treated as the exact mean of a raster cell. Sparse or preferentially located wells can bias regional maps.

| Source | Typical features | Important checks |
|---|---|---|
| Wells/piezometers | Head, depth to water, yield, screen depth | Datum, units, duplicates, pumping effects |
| Geology/geophysics | Lithology, faults, resistivity | Nonuniqueness, scale, interpretation |
| Hydrochemistry | Major ions, nitrate, EC, pH | Detection limits, ion balance, species and units |
| Climate | Rainfall, PET, temperature | Temporal aggregation, missingness |
| Earth observation | Terrain, vegetation, storage anomalies | Resolution, retrieval uncertainty, cloud masks |
| Simulation | Recharge, head, fluxes, parameters | Calibration, boundary assumptions, dependence on observed data |

See [datasets](../appendices/datasets.md) for source portals and metadata requirements.

## 1.6. Applications of AI in groundwater exploration, assessment, and management

For exploration, labeled well productivity may be related to terrain, fracture patterns, lithology and rainfall. For assessment, time series of heads or recharge estimates can be predicted at specified lead times. For management, ML may approximate expensive numerical simulations or screen monitoring records for anomalies. Each task has different evaluation needs: spatial holdout for a new well, forward-in-time holdout for a future forecast, scenario holdout for a new climate/pumping condition. The [groundwater mapping review](https://doi.org/10.1007/s13201-026-02964-1) provides a starting point for discussing the difference between map accuracy and practical field adoption.

## 1.7. Opportunities, challenges, and limitations of AI in hydrogeological investigations

A model can learn spurious correlations from geography, seasonal signals and measurement practices. If well locations cluster along accessible roads, apparent high accuracy may say more about sampling than the aquifer. If training and test periods overlap, autocorrelation can inflate predictive skill. Climate nonstationarity, new pumping rates and geology absent from training can break generalization. Uncertainty, physically plausible signs and magnitudes, independent testing and field validation are therefore essential.

```{admonition} Scientific claim checklist
:class: important
Specify the intended population, space and time domain; compare simple baselines; separate evaluation data; quantify errors and uncertainty; document limitations; distinguish predictive association from causal or process claims.
```

## Worked calculation

Suppose yesterday's and today's heads are 12.0 and 12.2 m. A persistence forecast for tomorrow is 12.2 m, while a trained ML model predicts 12.4 m. If tomorrow's observation is 12.3 m, both have an absolute error of 0.1 m. A single observation cannot establish superiority. Over many independent forecast dates, compare mean errors, timing of extremes and performance against a seasonal baseline.

## Practical session and exercises

Open [Lab 1: baseline groundwater forecasting](../labs/01-baseline.ipynb). Compare persistence, linear regression and a tree ensemble on a forward-time split. Explain why a random split is inappropriate here.

1. Formulate a groundwater recharge prediction problem with explicit target, predictors, scale and validation strategy.
2. Explain two reasons why predictive accuracy does not establish a physical mechanism.
3. Design an assessment for a model predicting head under a pumping regime outside the historical training range.

## Reading and discussion

Required: [ISLP, Chapters 1–2](https://www.statlearning.com/); [Shen (2018)](https://doi.org/10.1029/2018WR022643). Further: [Martínez-Santos et al. (2026)](https://doi.org/10.1007/s13201-026-02964-1), [Nearing et al. (2021)](https://doi.org/10.1029/2020WR028091), [Groundwater Project](https://gw-project.org/books/). Discuss which groundwater questions require causal or physical reasoning rather than only prediction.
