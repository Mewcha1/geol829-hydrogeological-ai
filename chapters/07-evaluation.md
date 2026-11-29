# Chapter 7. Model Performance Evaluation, Interpretability, and Uncertainty Analysis

## Learning objectives

Design independent validation; compute and interpret hydrological metrics; evaluate calibration and predictive intervals; distinguish sensitivity from explainability and causal attribution; communicate reliability under transfer.

## Course contents

The following lessons follow the approved syllabus in its original sequence. Each has scientific notes, a groundwater example, an exercise and linked readings.

1. [7.1. Model development, training, calibration, and validation](07-01.md)
2. [7.2. Performance evaluation of regression and classification models](07-02.md)
3. [7.3. Statistical performance indicators: R², RMSE, MAE, NSE, and KGE](07-03.md)
4. [7.4. Cross-validation and independent model testing](07-04.md)
5. [7.5. Hyperparameter optimization and model comparison](07-05.md)
6. [7.6. Sensitivity analysis and uncertainty assessment](07-06.md)
7. [7.7. Explainable Artificial Intelligence (XAI)](07-07.md)
8. [7.8. Feature importance and SHAP analysis](07-08.md)
9. [7.9. Model transferability, generalization, and limitations](07-09.md)
10. [7.10. Scientific reliability and interpretation of AI-based hydrogeological predictions](07-10.md)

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
