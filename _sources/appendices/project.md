# Doctoral research project and assessment

## Suggested teaching schedule

| Weeks | Lectures and practical work |
|---|---|
| 1–2 | Chapter 1 and Lab 1: conceptual model, target, baseline |
| 3–4 | Chapter 2 and Lab 2: data inventory, QC, feature engineering |
| 5–6 | Chapter 3 and Lab 3: conventional ML and clustering |
| 7–8 | Chapter 4 and Lab 4: neural networks and sequence data |
| 9–10 | Chapter 5 and Lab 5: groundwater applications |
| 11 | Chapter 6 and Lab 6: spatial and physics-based integration |
| 12 | Chapter 7 and Lab 7: validation, uncertainty, interpretation |
| 13 | Chapter 8 and Lab 8: transfer, research proposal, monitoring |
| 14 | Independent project and research seminars |

This schedule is a suggested teaching implementation, not an additional approved syllabus requirement.

## Assessment plan

The course outline defines the following weights. The criteria within each component are proposed for instructor approval.

| Component | Course weight | Suggested criteria |
|---|---:|---|
| Written examination | 25% | Concepts and equations (10), methodological reasoning (8), application/interpretation (7) |
| Practical assignments | 25% | Reproducibility and correct implementation (10), appropriate validation (8), interpretation and documentation (7) |
| Individual research project | 30% | Question and conceptual model (5), data and methodology (7), baseline and independent validation (7), uncertainty and physical interpretation (7), reproducibility (4) |
| Research seminar and presentation | 20% | Literature critique (5), scientific narrative (5), results and limitations (6), discussion and source attribution (4) |

## Project brief

Choose one groundwater problem: recharge prediction, groundwater level forecasting, potential mapping, hydraulic parameter estimation, groundwater-quality exceedance, GW–SW interaction, climate response, or a simulator surrogate. Work with real authorized observations or, when unavailable, a transparent simulation-based study with a clear scope. Do not label simulation outputs as measured data.

### Milestones

1. Research question, testable hypothesis, conceptual hydrogeological model and feasibility check.
2. Data dictionary, permissions, QC log and pre-specified independent validation design.
3. Baseline and candidate models, with fixed model selection procedure and metrics.
4. Final results on held-out observations, uncertainty, sensitivity, failure analysis and physical checks.
5. Reproducible notebook/repository, scientific report, and oral presentation.

## Literature review matrix

| Study | Hydrogeological question | Data/target | Model and baseline | Validation unit | Metrics/uncertainty | Limitations/research gap |
|---|---|---|---|---|---|---|
| Author/year/DOI | Define | Observed or proxy? | Compare | Well, region, date, scenario? | Independent? | Evidence-supported limitation |

Include at least one review and multiple original research papers; instructor determines the final count. Critique scientific validity, not only whether the paper used a sophisticated algorithm.

## Suggested examination questions

1. Derive the NSE expression and explain its relation to prediction R² and its limitations for groundwater time series.
2. Compare random forest, SVR and LSTM for monthly groundwater recharge estimation with sparse labels.
3. Draw a GIS-to-ML groundwater potential mapping workflow, identifying two leakage risks and their prevention.
4. Explain identifiability of K and recharge from heads alone, and propose a physics-informed loss with additional observations.
5. Design a spatially independent evaluation for nitrate exceedance and explain how threshold selection affects public-health screening.
6. Explain how climate distribution shift can invalidate apparently excellent historical validation.

## Seminar format (suggested)

10–15 minutes plus questions. Introduce the research gap and hydrogeological context, specify target and data, describe the split and baseline, present results and uncertainty, interpret physically, disclose limitations and propose next steps. Include citations for data, methods and borrowed visual material.
