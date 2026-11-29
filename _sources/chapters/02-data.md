# Chapter 2. Hydrogeological Data Preparation and Statistical Learning

## Learning objectives

Build a reproducible data inventory; harmonize measurements and geospatial support; diagnose missingness, outliers and bias; transform and reduce features without leakage; design independent train, validation and test samples.

## Course contents

The following lessons follow the approved syllabus in its original sequence. Each has scientific notes, a groundwater example, an exercise and linked readings.

1. [2.1. Acquisition and integration of groundwater, geological, geophysical, geochemical, and climatic datasets](02-01.md)
2. [2.2. Data quality assessment and preprocessing](02-02.md)
3. [2.3. Handling missing values, outliers, and inconsistent datasets](02-03.md)
4. [2.4. Data normalization, standardization, and transformation](02-04.md)
5. [2.5. Exploratory data analysis and visualization](02-05.md)
6. [2.6. Feature extraction, selection, and dimensionality reduction](02-06.md)
7. [2.7. Principal component analysis and correlation analysis](02-07.md)
8. [2.8. Training, validation, and testing datasets](02-08.md)
9. [2.9. Sampling strategies and management of imbalanced datasets](02-09.md)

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
