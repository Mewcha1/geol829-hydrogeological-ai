# Chapter 1. Fundamentals of AI and Machine Learning in Hydrogeology

## Learning objectives

Distinguish AI, ML and deep learning; formulate prediction and inference problems; identify hydrogeological data sources; explain physical and statistical model differences; establish meaningful baselines and recognize limits of prediction.

## Course contents

The following lessons follow the approved syllabus in its original sequence. Each has scientific notes, a groundwater example, an exercise and linked readings.

1. [1.1. Development and Evolution of AI and ML in hydrogeological sciences](01-01.md)
2. [1.2. Fundamental concepts of AI, machine learning, and deep learning](01-02.md)
3. [1.3. Types and classification of machine learning algorithms](01-03.md)
4. [1.4. Data-driven versus conventional statistical and physical-based modeling approaches](01-04.md)
5. [1.5. Characteristics and sources of hydrogeological datasets](01-05.md)
6. [1.6. Applications of AI in groundwater exploration, assessment, and management](01-06.md)
7. [1.7. Opportunities, challenges, and limitations of AI in hydrogeological investigations](01-07.md)

## Worked calculation

Suppose yesterday's and today's heads are 12.0 and 12.2 m. A persistence forecast for tomorrow is 12.2 m, while a trained ML model predicts 12.4 m. If tomorrow's observation is 12.3 m, both have an absolute error of 0.1 m. A single observation cannot establish superiority. Over many independent forecast dates, compare mean errors, timing of extremes and performance against a seasonal baseline.

## Practical session and exercises

Open [Lab 1: baseline groundwater forecasting](../labs/01-baseline.ipynb). Compare persistence, linear regression and a tree ensemble on a forward-time split. Explain why a random split is inappropriate here.

1. Formulate a groundwater recharge prediction problem with explicit target, predictors, scale and validation strategy.
2. Explain two reasons why predictive accuracy does not establish a physical mechanism.
3. Design an assessment for a model predicting head under a pumping regime outside the historical training range.

## Reading and discussion

Required: [ISLP, Chapters 1–2](https://www.statlearning.com/); [Shen (2018)](https://doi.org/10.1029/2018WR022643). Further: [Martínez-Santos et al. (2026)](https://doi.org/10.1007/s13201-026-02964-1), [Nearing et al. (2021)](https://doi.org/10.1029/2020WR028091), [Groundwater Project](https://gw-project.org/books/). Discuss which groundwater questions require causal or physical reasoning rather than only prediction.
