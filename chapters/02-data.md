# Chapter 2. Hydrogeological Data Preparation and Statistical Learning

## Learning objectives

Build a reproducible data inventory; harmonize measurements and geospatial support; diagnose missingness, outliers and bias; transform and reduce features without leakage; design independent train, validation and test samples.

## 2.1. Acquisition and integration of groundwater, geological, geophysical, geochemical, and climatic datasets

Begin with a data dictionary: variable name, meaning, unit, source, observation time, spatial support, uncertainty, missing-value code and license. Preserve raw records and use explicit keys such as `well_id`, `sample_date`, `screen_interval` and CRS. Join well attributes to measurements by identifier, match dynamic forcing by observation time (or an explicitly defined antecedent window), and sample raster predictors at points using a projected coordinate system suitable for the area.

Head elevation equals surveyed measuring-point elevation minus measured depth below that reference; if depth is below ground rather than casing, the correction changes. Do not merge depth-to-water and head as if they were the same quantity. A seasonal monthly rainfall sum is not a daily intensity. For a spatial grid, specify target grid, resampling method, nodata mask and aggregation. Nearest-neighbor resampling is normally appropriate for categories; continuous interpolation may be appropriate for elevations but not every physical quantity.

## 2.2. Data quality assessment and preprocessing

Apply quality checks before model fitting. Verify valid units, temporal ordering, duplicates, impossible values, cross-source mismatches and suspicious sensor drift. Distinguish field QC flags from derived statistical anomalies. Plot each well record before aggregating. Record every exclusion and retain a copy of the original data. Quality checks based on a priori physical rules can be defined before splitting, but learned preprocessing statistics must be fitted within training folds.

For major ions, convert concentrations from mg/L to milliequivalents per liter using molecular mass and valence. A charge-balance error can reveal analytical or unit problems:

$$CBE=100\frac{\sum cations-\sum anions}{\sum cations+\sum anions}.$$

The sums must use equivalents, not mass concentration. Investigate deviations from laboratory QA criteria rather than automatically removing samples.

## 2.3. Handling missing values, outliers, and inconsistent datasets

Missing completely at random, missing at random conditional on observed data, and missing not at random imply different risks. A failed sensor during a flood is not equivalent to an arbitrary gap. A nondetect is censored, not zero. Report the detection limit and use a method appropriate for the proportion of censored measurements. Avoid using future head values to interpolate predictors for an operational forecast.

For tabular examples, a median imputer offers a robust simple baseline, while KNN or multivariate imputation may leverage covariation. Add a missingness indicator when the pattern has operational meaning, but examine whether it encodes site access or monitoring policy. Potential outliers can be flagged with median absolute deviation or interquartile ranges; confirm against the well log, pumping schedule or lab record. Extreme hydrological events may be the most important observations, not bad data.

## 2.4. Data normalization, standardization, and transformation

Common transformations are min–max scaling and standardization:

$$x'=\frac{x-x_{min}}{x_{max}-x_{min}},\qquad z=\frac{x-\mu_{train}}{\sigma_{train}}.$$

Estimate these quantities from training data only. A zero-variance feature needs special treatment. Distances used by KNN, SVM and clustering depend on feature scale; tree models usually do not need standardization. For positive, strongly skewed concentration or conductivity, a log transform may help, but back-transform predictions carefully because exponentiating a conditional log mean does not generally recover the arithmetic mean. Use `log1p` only with a justified scale and a nonnegative variable.

## 2.5. Exploratory data analysis and visualization

EDA is hypothesis formation, not just plotting. A well hydrograph reveals trend, seasonal response, pumping drawdown and discontinuities. Histograms and boxplots reveal skew and censoring; scatterplots reveal nonlinearities and heteroscedasticity; maps reveal spatial gaps and clustering. A correlation heatmap can screen redundancy, but seasonal correlations may be driven by a common annual cycle rather than direct hydrological response. Plot lagged rainfall versus head changes to examine response timing.

Describe central tendency, variability, missingness and spatial/temporal coverage by relevant groups (e.g., aquifer, lithology, season). For model development, use training data for decisions; reserve test targets for final evaluation.

## 2.6. Feature extraction, selection, and dimensionality reduction

Feature engineering represents domain knowledge: antecedent rainfall sums, days since rain, pumping intensity, topographic wetness index, distance to river, screened depth and seasonal sine/cosine. Define the timestamp precisely. For a 7-day antecedent sum at issue time $t$, use only rainfall available through $t$. Encode unordered lithology with one-hot encoding; avoid treating lithology codes as a numeric order.

Feature selection can use filters (correlation, mutual information), wrappers (recursive elimination) or embedded methods (L1 regularization, tree importance). Selection must occur inside training folds; otherwise test information can influence model design. Dimensionality reduction such as PCA constructs new variables instead of selecting original ones. Physical meaning may be lost, so retain interpretable alternatives when appropriate.

## 2.7. Principal component analysis and correlation analysis

For standardized matrix $Z$ of size $n\times p$, PCA diagonalizes covariance $C=Z^TZ/(n-1)$. The eigenvectors $v_j$ define scores $Z v_j$, with variance $\lambda_j$. Explained variance ratio is $\lambda_j/\sum_k\lambda_k$. Components are orthogonal in the fitted feature space; their signs are arbitrary. Fit on training data and transform validation/test samples with the same loadings.

Pearson correlation measures linear association:

$$r_{xy}=\frac{\sum_i(x_i-\bar x)(y_i-\bar y)}{\sqrt{\sum_i(x_i-\bar x)^2\sum_i(y_i-\bar y)^2}}.$$

Spearman correlation uses ranks and measures monotonic association. Neither establishes causation. Hydrochemical ion concentrations can share compositional constraints; PCA on raw concentrations may mostly reveal total mineralization. Consider log-ratio analysis for genuine compositional data with suitable zero treatment.

## 2.8. Training, validation, and testing datasets

Training estimates parameters; validation supports model selection; testing estimates performance after decisions are fixed. Use forward chronological splits for future forecasts, group splits by well for unseen wells, spatial blocks for geographic transfer and event or scenario splits for rare extremes. If targets are autocorrelated across a boundary, add a temporal gap appropriate to the forecast horizon and dependence. For a multiwell dataset, a random row split often puts nearly identical samples of the same well in both sets.

```{admonition} Prevent leakage
:class: warning
Fit imputation, scaling, PCA, feature selection and oversampling only on training data inside each fold. Use a scikit-learn Pipeline. Do not create predictors using future observations or target information unavailable at prediction time.
```

## 2.9. Sampling strategies and management of imbalanced datasets

Rare events such as high nitrate, dry wells or extreme drawdown may represent a small fraction of samples. Accuracy alone can be misleading. Use stratification only where compatible with grouping and chronology, report prevalence, precision, recall and precision–recall AUC, and choose a decision threshold on validation data. Class weights adjust penalties; oversampling or SMOTE can be used inside training folds but may create unrealistic geochemical combinations or spatial duplicates. Do not balance the final test set unless estimating a deliberately different target population.

## Worked calculation

If training rainfall has mean 20 mm and standard deviation 10 mm, a 35 mm observation has $z=(35-20)/10=1.5$. Use the same training statistics for a test sample, even if the test-period climate has shifted. Re-centering the test data would hide distribution shift and change the model input meaning.

## Practical session and exercises

[Lab 2: preprocessing, EDA and PCA](../labs/02-preprocessing.ipynb) uses synthetic multiwell chemistry and geology with deliberate missingness and flagged errors.

1. Define a metadata table for a field dataset containing well logs, nitrate samples and monthly rainfall.
2. Explain when missing-data interpolation constitutes leakage.
3. Compare standardization and robust scaling in a chemistry dataset with extreme concentrations.
4. Design splits for estimating performance at unmonitored wells and a future season.

## Reading

[ISLP, Chapters 2, 5 and 12](https://www.statlearning.com/); [Roberts et al. (2017)](https://doi.org/10.1111/ecog.02881); [scikit-learn preprocessing](https://scikit-learn.org/stable/modules/preprocessing.html); [MLEES](https://gse-unil.github.io/2026_MLEES_book/).


Additional reading: [Dhapre et al. (2025)](https://doi.org/10.1016/j.envsoft.2025.106549), including preprocessing for groundwater monitoring.
