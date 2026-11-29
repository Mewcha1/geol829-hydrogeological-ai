# Instructor guidance and exercise hints

These are reasoning guides rather than complete graded answers. Students should execute experiments, show their own results, and justify their choices. Numerical outputs depend on changed inputs and package versions.

| Lab | Expected reasoning and checks |
|---|---|
| 1 | Persistence is a strong short-lead baseline. A longer forecast horizon requires shifting the target and preventing target overlap across splits. Removing observed head changes the information available to the model. A pumping stress scenario is conditional, not observed validation. |
| 2 | Fit imputation/scaling inside the training fold. Well-group splits should have zero overlapping IDs. PCA loading signs are arbitrary. A rare-event classifier can show high accuracy while missing positive cases; assess precision, recall and natural prevalence. |
| 3 | Compare identical test blocks, not different test samples for each algorithm. Smaller KNN k and deeper trees increase flexibility. Cluster labels are arbitrary; DBSCAN noise is not necessarily bad data. Relative ion fractions and absolute concentrations answer different questions. |
| 4 | Validation loss chooses the checkpoint. Test loss must not select sequence length or regularization. CNNs need geographically separated patches. A simple patch mean may outperform a CNN for the deliberately simple generator. |
| 5 | Recharge label provenance determines what a model estimates. Under the stated closed annual budget, P = ET + runoff + R; additional inputs or soil drainage invalidate a simple instantaneous rainfall bound. Log-K errors and linear-unit errors answer different questions. Storage loss needs a complete budget. |
| 6 | Spatial block size changes the deployment task. Fit residual covariance using training information. The exact steady-flow solution has boundary heads and curvature −W/K. Hard boundary parameterization does not alone enforce the PDE. Compare residual and head errors separately. |
| 7 | NSE = 1 − SSE/SST; negative scores are possible. KGE mean ratio is datum-sensitive. Interval coverage is empirical, not guaranteed under shift. SHAP attribution depends on background and dependence assumptions, not causality. Choose thresholds before testing. |
| 8 | Keep the target label budget fixed and test wells untouched. Compare transfer with target-only and pooled baselines. Negative transfer means reuse hurts target performance. A stress-test prediction has no observed future target. Forecast lead time and false-alert days need operational interpretation. |
| 9 | Reindex to daily frequency before forming the lag or future target. Never bridge missing days by pretending that adjacent rows are consecutive days. Compare identical observed targets. If depth rather than head was downloaded, convert using a documented datum or redefine the target and signs. |

## Worked metric exercise

For observed recharge [4, 6, 8, 10] and predicted [5, 5, 9, 8] mm, errors are [1, −1, 1, −2]. MAE = 5/4 = 1.25 mm; RMSE = sqrt(7/4) = 1.323 mm; observed mean = 7 mm; SST = 20 mm²; NSE = 1 − 7/20 = 0.65; mean bias = −0.25 mm. The largest absolute error occurs at the highest observed recharge. Verify KGE and its three components with Lab 7's function.

## Discussion answer framework

A sound answer identifies the question, target units, information available at deployment, data provenance, split unit, baseline, uncertainty and limitations. Award credit for scientifically justified choices, not the largest reported score. For the final project, check reproducibility and independent validation before accepting claims about model improvement.
