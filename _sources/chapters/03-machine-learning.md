# Chapter 3. Supervised and Unsupervised Machine Learning Techniques

## Learning objectives

Explain the core learning principles of regression, tree ensembles, kernel methods, nearest neighbors, boosting and clustering; select algorithms and metrics according to hydrogeological targets; compare models on common independent samples.

## Course contents

The following lessons follow the approved syllabus in its original sequence. Each has scientific notes, a groundwater example, an exercise and linked readings.

1. [3.1. Principles and applications of supervised learning](03-01.md)
2. [3.2. Linear and nonlinear regression techniques](03-02.md)
3. [3.3. Decision tree and random forest algorithms](03-03.md)
4. [3.4. Support vector machines and support vector regression](03-04.md)
5. [3.5. K-nearest neighbor algorithms](03-05.md)
6. [3.6. Gradient boosting and extreme gradient boosting (XGBoost)](03-06.md)
7. [3.7. Unsupervised learning and clustering techniques](03-07.md)
8. [3.8. K-means and hierarchical clustering](03-08.md)
9. [3.9. Density-based clustering (DBSCAN)](03-09.md)
10. [3.10. Classification of groundwater hydrochemical facies and identification of spatial patterns](03-10.md)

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
