# Chapter 7. Model Performance Evaluation, Interpretability, and Uncertainty Analysis

## Learning objectives

Design independent validation; compute and interpret hydrological metrics; evaluate calibration and predictive intervals; distinguish sensitivity from explainability and causal attribution; communicate reliability under transfer.

## 7.1. Model development, training, calibration, and validation

Specify the scientific target and deployment scenario, build a baseline, establish data splits, fit candidate models, tune using validation, and evaluate the selected pipeline on untouched test data. Numerical-model calibration estimates physical parameters from observations; ML training estimates model parameters; probability calibration adjusts predicted probabilities to match empirical frequencies. These uses of calibration should not be confused. Report preprocessing, hyperparameters, splits and seed variation. Evaluate performance by well, aquifer, season and event, not only overall averages.

## 7.2. Performance evaluation of regression and classification models

Regression evaluates error magnitude, bias and structure. Plot observed versus predicted, residuals versus predictors and time series. Compare with persistence or climatology when appropriate. Classification uses a confusion matrix, with precision $TP/(TP+FP)$, recall $TP/(TP+FN)$, specificity $TN/(TN+FP)$, and F1 as harmonic mean of precision and recall. ROC-AUC summarizes discrimination across thresholds; PR-AUC emphasizes positive-event performance under imbalance. Probability calibration examines observed frequencies within probability bins; the Brier score is the mean squared probability error. Report the threshold and the consequences of false positives/negatives.

## 7.3. Statistical performance indicators: R², RMSE, MAE, NSE, and KGE

For observations $o_i$ and predictions $p_i$, define

$$RMSE=\sqrt{\frac1n\sum_i(p_i-o_i)^2},\quad MAE=\frac1n\sum_i|p_i-o_i|.$$

Both have the original units; RMSE emphasizes large errors. Mean bias is $\overline{p-o}$ with stated sign convention. Prediction $R^2$ and NSE have the same formula when both use the observed evaluation mean as reference:

$$NSE=1-\frac{\sum_i(p_i-o_i)^2}{\sum_i(o_i-\bar o)^2}.$$

Do not confuse this with squared Pearson correlation. Negative NSE indicates worse squared-error performance than predicting the evaluation mean (an ex-post reference, not necessarily a deployable forecast). The original KGE is

$$KGE=1-\sqrt{(r-1)^2+(\alpha-1)^2+(\beta-1)^2},\quad \alpha=\sigma_p/\sigma_o,\quad\beta=\mu_p/\mu_o.$$

KGE is undefined when observed variance or observed mean is zero, or correlation is undefined; it is problematic for arbitrary datum shifts in hydraulic head because the mean ratio changes. Consider KGE for physically meaningful positive-ratio variables and report components. There is no universal acceptable score. [Knoben et al. (2019)](https://doi.org/10.5194/hess-23-4323-2019) explains why NSE and KGE benchmarks differ.

## 7.4. Cross-validation and independent model testing

Random K-fold assumes samples are sufficiently exchangeable. Group K-fold holds entire wells out; time-series splits train before validation; spatial blocks assess transfer to separate regions. Nested CV uses inner folds for hyperparameters and outer folds to estimate the selection procedure's performance. A final holdout may be reserved for deployment-relevant testing. Select block sizes and gaps using hydrogeological scale and autocorrelation, not simply the method yielding the highest score. Avoid interpreting fold-to-fold spread as an exact confidence interval.

## 7.5. Hyperparameter optimization and model comparison

Grid search enumerates a defined grid; random search samples configurations; Bayesian optimization adaptively proposes candidates. Fix a search budget, appropriate validation splitter and metric. Include a preprocessing pipeline in the search. Compare paired errors on common evaluation groups, report practical effect sizes and uncertainty. Multiple comparisons and repeated testing can inflate apparent improvements. Model complexity, compute, interpretability and extrapolation behavior are part of selection, not afterthoughts.

## 7.6. Sensitivity analysis and uncertainty assessment

Sensitivity asks how predictions change when inputs or parameters change. One-at-a-time perturbation ignores interactions; global approaches such as Morris screening or Sobol indices sample across joint input distributions and require appropriate assumptions about dependencies. Predictive uncertainty includes measurement noise, parameter uncertainty, structural uncertainty and extrapolation. Ensembles can estimate model spread but are not automatically calibrated intervals. Bootstrap resampling should respect dependence, e.g. by wells or blocks. Split conformal intervals use absolute residual quantiles on a separate calibration set; finite-sample coverage relies on exchangeability and may fail under spatial, temporal or climate shift. Evaluate empirical coverage and interval width by subgroup.

## 7.7. Explainable Artificial Intelligence (XAI)

Interpretability may be intrinsic (linear coefficients, simple trees) or post-hoc (permutation importance, partial dependence, local explanations). A partial dependence curve averages model predictions across other features; it may evaluate unrealistic combinations when predictors are correlated. Accumulated local effects can reduce this issue. Local explanations describe a particular prediction; global summaries describe model behavior over a population. Neither establishes a causal relationship between a predictor and groundwater response. Confirm explanations with domain knowledge and independent process evidence.

## 7.8. Feature importance and SHAP analysis

Permutation importance measures the reduction in held-out predictive performance after shuffling a feature. Correlated features can substitute for each other and make individual importance appear small. SHAP uses Shapley-value ideas to allocate a prediction difference relative to a reference distribution:

$$f(x)=\phi_0+\sum_j\phi_j(x).$$

The baseline, output scale and treatment of feature dependence matter. TreeSHAP can explain supported tree models efficiently. Positive SHAP indicates an increase relative to the model baseline, not a causal effect. Report background data, model and output units; compare global importance and local explanations for hydrogeologically contrasting sites. See [Lundberg & Lee (2017)](https://proceedings.neurips.cc/paper_files/paper/2017/hash/8a20a8621978632d76c43dfd28b67767-Abstract.html).

## 7.9. Model transferability, generalization, and limitations

Covariate shift changes input distributions; concept shift changes conditional relationships. Transfer from a shallow alluvial aquifer to fractured rock may change both. Check overlap in predictor space, report out-of-domain cases and use independent local labels for validation. Domain adaptation can help but must not use target test labels during development. An abstention rule or uncertainty flag can be appropriate where data are insufficient. Evaluate both average performance and worst-group failures.

## 7.10. Scientific reliability and interpretation of AI-based hydrogeological predictions

A credible hydrogeological model should have reproducible data, operationally valid inputs, independent tests, physically plausible behavior, uncertainty assessment, and transparent limitations. Map predictions alongside data coverage. Check residual patterns, extremes and scenario response. If a model is used in decision support, communicate what action it supports, acceptable error, validation scope and monitoring requirements. Do not represent an unvalidated synthetic demonstration as a scientific finding.

## Worked calculation

For observations [10, 12, 14] and predictions [11, 12, 12] m, MAE = 1 m, RMSE = $\sqrt{5/3}\approx1.29$ m, and NSE = $1-5/8=0.375$. Mean bias is −1/3 m. The forecast misses the highest head; an aggregate metric cannot communicate that failure by itself.

## Practical session and exercises

[Lab 7: validation, uncertainty and XAI](../labs/07-validation.ipynb) implements group-aware tuning, performance metrics, split conformal intervals, permutation importance, SHAP and a validation-selected threshold.

1. Calculate RMSE, MAE, NSE and bias by hand for four head observations.
2. Explain how spatial leakage can affect model selection in nested CV.
3. Investigate why permutation importance and SHAP rankings differ for correlated rainfall features.
4. Assess whether a nominal 90% interval retains coverage under a shifted climate.
5. Write a model reliability statement specifying the evaluation domain and failure conditions.

## Reading

[ISLP, Chapters 5–6](https://www.statlearning.com/); [Roberts et al. (2017)](https://doi.org/10.1111/ecog.02881); [Knoben et al. (2019)](https://doi.org/10.5194/hess-23-4323-2019); [Lundberg & Lee (2017)](https://proceedings.neurips.cc/paper_files/paper/2017/hash/8a20a8621978632d76c43dfd28b67767-Abstract.html); [scikit-learn model evaluation](https://scikit-learn.org/stable/modules/model_evaluation.html).
