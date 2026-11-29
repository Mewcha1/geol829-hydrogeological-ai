# Welcome to AI and Machine Learning in Water Resources Studies

**Geol 829 · PhD in Hydrogeology · 3 credits · Elective**  
Faculty of Mining and Geosciences, College of Natural and Computational Sciences, Mekelle University.

Groundwater investigations increasingly combine field measurements, satellite products, geophysical observations and numerical simulations. The purpose of this course is to translate those heterogeneous sources into defensible scientific models. A model that predicts a well's head accurately is not necessarily a model that explains the aquifer, predicts pumping impacts, or transfers to an unmonitored basin. We will learn to distinguish these claims.

```{admonition} Learning philosophy
:class: tip
Start with a hydrogeological question, define the prediction target and operational information, compare a credible baseline, evaluate on independent data, and interpret every result in light of physical processes and uncertainty.
```

## Course objectives

By the end of the course students will be able to:

1. Explain AI and ML principles and assess their applicability to hydrogeological investigations.
2. Apply ML and deep learning to groundwater occurrence, recharge, hydraulic properties, levels and quality.
3. Integrate ML with GIS, remote sensing, geostatistics and numerical groundwater models.
4. Evaluate accuracy, uncertainty, interpretability and limitations, and formulate original doctoral research.

## Learning roadmap

| Chapter | Central question | Practical work |
|---|---|---|
| 1 | What can AI learn about groundwater? | Baselines and temporal forecasting |
| 2 | Can our data support the intended prediction? | Cleaning, exploratory analysis, PCA and leakage control |
| 3 | Which learning method is appropriate? | Regression, classification and hydrochemical clustering |
| 4 | When are neural networks useful? | MLP, CNN and LSTM |
| 5 | What groundwater decisions can models support? | Recharge, potential, quality, productivity and storage |
| 6 | How can spatial data and physical laws strengthen ML? | Spatial validation, interpolation and physics-guided models |
| 7 | How trustworthy is a prediction? | Metrics, nested tuning, intervals and explainability |
| 8 | How do we turn ML into original research? | Transfer, scenario stress tests and early warning |

## How to use this book

Expand any chapter in the left navigation to access its numbered syllabus lessons. Each of the 74 lessons contains a groundwater example, an exercise, and direct links to textbooks and published research papers. Read the lecture notes first, then run the associated notebook. Each notebook contains a reproducible worked example and exercises; change parameters, rerun cells and interpret the plots. The provided examples are synthetic teaching datasets unless explicitly stated otherwise. They are not observations from Ethiopia, Florida or any real aquifer. Replace them with documented real observations for the research project. See [data sources](appendices/datasets.md) and [getting started](getting-started.md).

The core book can be read without a Python installation. Use the notebook download button or, after publication, the launch links for Binder/Colab. Running code in the hosted book requires a separate compute service; GitHub Pages itself is static.

## Assessment

| Component | Weight |
|---|---:|
| Written examination | 25% |
| Practical computer assignments | 25% |
| Individual research project and computational modeling | 30% |
| Research seminar and presentation | 20% |

See the [research project and rubric](appendices/project.md). Suggested delivery: 14 teaching weeks, adjustable to the department's schedule.

## Academic integrity and responsible AI

Use generative AI to draft code or explore explanations, not to invent measurements, references or results. Disclose AI assistance and independently check outputs. Maintain original field data, units, metadata, versioned code and analysis provenance; protect sensitive well coordinates. Acknowledge all sources, verify citations and respect their licenses. Publication of this teaching draft should follow instructor review.

## Start reading

- [Computational environment](getting-started.md)
- [Chapter 1: Fundamentals](chapters/01-fundamentals.md)
- [References and free books](appendices/references.md)
