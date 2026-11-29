# Chapter 3. Supervised and Unsupervised Machine Learning Techniques

## Learning objectives

Explain the core learning principles of regression, tree ensembles, kernel methods, nearest neighbors, boosting and clustering; select algorithms and metrics according to hydrogeological targets; compare models on common independent samples.

## 3.1. Principles and applications of supervised learning

Supervised models use observed input–target pairs to approximate a conditional relationship. Regression predicts continuous variables (e.g., transmissivity); classification predicts categories (e.g., exceedance status). The relevant target must be defined carefully: borehole success is not equivalent to natural groundwater occurrence, because drilling and well construction also influence recorded outcomes. A probability classifier estimates $P(Y=1\mid X)$ under its data and assumptions; a cutoff converts it into a decision.

The expected test error reflects irreducible noise, model bias and estimation variance. Low training error is not sufficient. Compare every algorithm to a simple baseline under the same data splits, features and metrics. A more flexible model needs stronger evidence of transferability.

## 3.2. Linear and nonlinear regression techniques

Linear regression models $y=\beta_0+\sum_j\beta_jx_j+\epsilon$. Ordinary least squares minimizes $\sum_i(y_i-\hat y_i)^2$. Coefficients express conditional associations under the model; interpretation as causal effects requires additional assumptions. Standard inference assumes an appropriate error structure; serial/spatial residual dependence invalidates naive standard errors.

Ridge adds $\lambda\sum_j\beta_j^2$ to the loss and stabilizes correlated predictors; Lasso uses $\lambda\sum_j|\beta_j|$ and may set coefficients to zero. Polynomial and spline basis functions provide nonlinear relationships while retaining a linear parameter model. For a binary target, logistic regression uses $p=1/(1+e^{-z})$ where $z=\beta_0+X\beta$ and minimizes cross-entropy. Use a log transform or a positive-link model for nonnegative properties such as hydraulic conductivity, with care over back-transformation.

## 3.3. Decision tree and random forest algorithms

A regression tree recursively partitions feature space to reduce within-node squared errors. A classification tree commonly reduces impurity, for example Gini $G=1-\sum_k p_k^2$. A deep tree can memorize noise; minimum leaf sizes, depth limits and pruning control complexity.

A random forest fits many trees on resampled training data with randomized feature subsets. Predictions average regression outputs or aggregate class probabilities. Averaging reduces variance, but predictions outside training ranges are generally poor, and impurity-based importance may favor high-cardinality variables. Use held-out permutation importance and spatially independent testing.

Example: fit trees to well yield using rainfall, slope, fracture density and geology. Geological categories must be encoded suitably. A model cannot infer the pumping test protocol from yield alone.

## 3.4. Support vector machines and support vector regression

SVM seeks a separating surface with a large margin; a soft margin penalizes violations via parameter $C$. In the linear binary case it minimizes

$$\tfrac12\|w\|^2+C\sum_i\xi_i,$$

subject to $y_i(w^Tx_i+b)\ge 1-\xi_i$ and $\xi_i\ge0$. The radial basis function kernel $k(x,x')=\exp(-\gamma\|x-x'\|^2)$ permits nonlinear boundaries. Larger $\gamma$ makes the influence of each observation more localized.

SVR uses an epsilon-insensitive loss: errors inside a tube of width $\epsilon$ are not penalized. Tune $C$, $\gamma$ and $\epsilon$ in validation; scaling features is important. SVM can be effective on modest hydrogeological datasets but may be computationally expensive for very large training sets. Probability estimates require calibration if they are used in risk decisions.

## 3.5. K-nearest neighbor algorithms

KNN predicts using labels of the $k$ closest training samples. A distance-weighted regression estimate is

$$\hat y(x)=\frac{\sum_{i\in N_k(x)}w_i y_i}{\sum_{i\in N_k(x)}w_i},\quad w_i=1/(d_i+\varepsilon).$$

Small $k$ may follow noise, while large $k$ smooths important local variability. Standardize features and choose a distance meaningful for the task. Coordinates alone may interpolate head but can ignore faults or aquifer boundaries; distances in mixed physical and chemical features should be justified. High-dimensional distances can lose discrimination.

## 3.6. Gradient boosting and extreme gradient boosting (XGBoost)

Boosting builds a sequence of weak models. For squared loss, a simple iteration fits a new tree to residuals $r_i=y_i-F_{m-1}(x_i)$ and updates $F_m=F_{m-1}+\eta f_m$. For other losses, the learner follows negative loss gradients. XGBoost uses regularized tree objectives and efficient gradient/Hessian calculations. Learning rate, number of trees, depth, subsampling and regularization jointly control flexibility. Tune on validation, not the test set. Boosted trees can perform well for structured groundwater tables, but missing geology or unseen climates remain a risk.

## 3.7. Unsupervised learning and clustering techniques

Unsupervised learning finds structure without target labels. Clustering is useful for identifying hydrochemical signatures, well behavior groups or geophysical patterns, but the resulting categories are algorithm-dependent. Choose features, scaling, metric and number of groups based on a scientific question. Evaluate stability under resampling and compare with known hydrostratigraphy, Piper diagrams, ion ratios and sampling context. A silhouette score measures compactness/separation under the chosen distance, not process validity.

## 3.8. K-means and hierarchical clustering

K-means minimizes within-cluster squared distance:

$$J=\sum_{k=1}^K\sum_{i\in C_k}\|x_i-\mu_k\|^2.$$

It alternates assignment to the nearest centroid and centroid updates. It favors roughly compact clusters and can be sensitive to initialization, scale and outliers. Use multiple initializations and assess candidate $K$. Hierarchical agglomerative clustering starts with singleton samples and merges them using a linkage criterion. Ward linkage minimizes increases in within-cluster variance with Euclidean geometry. A dendrogram visualizes nested similarity; its cut is a modeling decision, not a natural law.

## 3.9. Density-based clustering (DBSCAN)

DBSCAN defines a core point as one with at least `min_samples` observations in its epsilon neighborhood (including itself). Density-connected core points and neighboring border points form clusters; unassigned points are noise. It can identify irregular shapes and anomalies without a specified number of clusters, but a single epsilon can fail when density varies. Standardize the features and investigate sensitivity to epsilon and `min_samples`. Noise labels do not prove contamination or measurement error.

## 3.10. Classification of groundwater hydrochemical facies and identification of spatial patterns

Hydrochemical facies are usually interpreted from relative cation and anion composition in equivalent units, not arbitrary cluster IDs. Convert ions to meq/L, calculate cation/anion percentages and charge balance, and inspect Piper or other relevant diagrams. EC and absolute concentrations reveal mineralization; percentages emphasize composition. Use clustering to supplement, not replace, geochemical reasoning about dissolution, mixing, ion exchange and anthropogenic inputs. Map clusters with documented locations and compare against lithology, land use and screened intervals. Consider uncertainty in cluster membership and sampling bias.

## Worked example: classification costs

A potential-zone classifier labels 20 out of 25 productive wells correctly and wrongly flags 10 of 75 nonproductive wells. Recall is 20/25 = 0.80; precision is 20/30 = 0.67. A high recall may favor exploration but lower precision can increase unsuccessful drilling. Select thresholds using an explicit decision cost and independent field evidence.

## Practical session and exercises

[Lab 3: algorithms and hydrochemical clustering](../labs/03-algorithms.ipynb) compares regression and classification models and visualizes K-means, hierarchical and DBSCAN results.

1. Compare ridge, random forest and SVR for hydraulic conductivity prediction. State which assumptions require validation.
2. Change the depth of a tree and plot training and test errors.
3. Compare clustering on raw concentrations and standardized variables. Explain changed cluster memberships.
4. Read the Gambela paper and assess how independent spatial validation would affect interpretation.

## Reading

[ISLP, Chapters 3–8 and 12](https://www.statlearning.com/); [Gambela Plain case study (2023)](https://doi.org/10.2166/nh.2023.083); [Breiman (2001), Random Forests](https://doi.org/10.1023/A:1010933404324); [Chen & Guestrin (2016), XGBoost](https://doi.org/10.1145/2939672.2939785); [scikit-learn clustering](https://scikit-learn.org/stable/modules/clustering.html).


Additional reading: [Xie et al. (2025)](https://doi.org/10.1016/j.ejrh.2025.102227) for hydrochemical clustering and quality prediction.
