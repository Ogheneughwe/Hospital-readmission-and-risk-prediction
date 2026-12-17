<p align="center"><img src="../assets/header.png" width="100%" alt="AMDOR Analytics, Intermediate Data Science Internship"></p>

# Individual evidence pack: Ogheneughwe Godwin AKISE (Data Science track)

Hospital Readmission Risk Prediction

> Fill in the **Owned component** once the track lead assigns it on Monday. This repo contains the full DS pipeline. Mark below which section is mine and which parts I reviewed or integrated from teammates.

## Owned component
**Component:** `[ASSIGNED ON MONDAY]`
**Task statement:** `[one sentence, e.g. "Train and compare at least two candidate classifiers on the agreed patient-aware split and report comparable CV metrics."]`

## Component → evidence map
| DS component (brief 9.2) | Notebook sections | Evidence files | Completion check |
|---|---|---|---|
| Target and feature specification | 2, 3, 4 | `src/readmit_features.py`, `missingness.csv`, decision log | Leakage assert passes. Target mapping matches the brief |
| Baseline model | 6, 7 | `cv_folds.csv`, `baseline_logreg_pipeline.joblib` | LR CV PR-AUC 0.213, ROC-AUC 0.659; validation 0.226 / 0.672 (team split) |
| Candidate models | 7 | `experiment_table.csv`, `comparison_table.csv`, figure 04 | Same team split, metrics and threshold for DT, RF, XGBoost and Koffi's reference |
| Evaluation and threshold | 8 to 11, `scripts/final_fit.py` | `outputs/final/` (threshold_record.json, test_confidence_intervals.csv, test_fairness.csv, test_time_thirds.csv), figure 09 | Threshold 0.16 set once on validation and recorded before the test; test scored once (ROC-AUC 0.669, PR-AUC 0.227) |
| Interpretation and packaging | 12, 13 | `permutation_importance.csv`, `readmission_pipeline.joblib`, `predict.py`, `input_schema.json`, `MODEL_CARD.md` | Fresh-process reload gives the same prediction |

## Acceptance checks (brief 9.2), all asserted in the notebook
- [x] No patient appears in both training and test partitions
- [x] The test set is not used for tuning (selection on training CV, comparison on validation, test locked)
- [x] The same preprocessing is used in training and API inference (one saved pipeline, verified in a fresh process)
- [x] Results reproduce with a fixed random seed (42)

## Joint work attribution
| Item | My role | Others' role |
|---|---|---|
| Shared split (`split_assignment.csv`) | Reproduced and adopted it; compared both models on it | Koffi (author) |
| Peer review | Reviewed Koffi's package: reproduced all checks, like-for-like comparison, 3 suggestions for v1.1 | Koffi agreed all points |
| Model choice on shared folds | Scored my model on Koffi's folds; fold-by-fold comparison; final fit and single test score | Koffi reproduced my scores independently and packages the final model |
| Diagnosis grouping | Implemented the ICD-9 mapping | Data Analytics to confirm it matches A7 |
| Curated data | Consumer | Data Engineering (owner) |
| API contract | Drafted the DS side | AI Engineering (owner of routes and UI) |

All hand-offs sent and received are tracked in [HANDOFFS.md](HANDOFFS.md).
