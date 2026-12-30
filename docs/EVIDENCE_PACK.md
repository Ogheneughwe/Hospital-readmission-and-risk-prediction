<p align="center"><img src="../assets/header.png" width="100%" alt="AMDOR Analytics, Intermediate Data Science Internship"></p>

**EVIDENCE PACK • INDIVIDUAL CONTRIBUTION**

# Ogheneughwe Godwin AKISE: Individual Evidence Pack
### The component I own, the proof behind it and who did what

> I own the candidate models component (brief 9.2). The other rows show supporting work in the same pipeline, and the attribution table says who did what. Learning and research prototype, not a clinical decision tool.

**From** Ogheneughwe Godwin AKISE (AMD-2026-58859), Data Science track · **Model** `readmission-ds-v1.2-final` · **Updated** 30 December 2026

#### Outline
* **Part 1** Owned component
* **Part 2** Component to evidence map
* **Part 3** Acceptance checks (brief 9.2), all asserted in the notebook
* **Part 4** Joint work attribution
* **Part 5** Where to look next

## Part 1 • Owned component
**Component:** Candidate models (brief 9.2): the XGBoost pipeline that became the Data Science track's final model, `readmission-ds-v1.2-final`.

**Task statement:** Train and compare candidate classifiers (Decision Tree, Random Forest and XGBoost, against a Logistic Regression baseline) on the agreed patient-aware split with the same metrics, and report a comparable experiment table that the track can use to choose the final model.

**Required evidence (brief 9.2: "comparable experiment table using the same split and metrics")**

**Table 1 • Required evidence for the owned component**

| Evidence | Where |
|---|---|
| Experiment table: 7 models, 5-fold grouped CV on the shared training folds (seed 42) | `outputs/experiment_table.csv`, `outputs/cv_folds.csv`, notebook section 7.1 |
| Comparison table on the shared validation patients, same threshold (0.155), with Koffi's reference row | `outputs/comparison_table.csv`, figure 04, notebook section 7.2 |
| Fold-by-fold comparison against Koffi's v1.1 on the same five folds (the team's decision rule) | `outputs/cv_shared_folds.csv`, `outputs/model_decision_shared_folds.json`, `scripts/compare_on_shared_folds.py` |
| Reproducible pipeline (feature step inside the saved model) | `src/readmit_features.py`, `scripts/final_fit.py` |

**Completion check:** every candidate uses the same team split, folds, seed and metrics. My XGBoost led Koffi's v1.1 on all 5 shared folds (mean PR-AUC 0.229 against 0.220 in the Python 3.11 set), so the track chose it as the final model. Koffi rebuilt it from my code and reproduced all ten fold scores exactly. On the test set, scored once: ROC-AUC 0.669 (95% CI 0.654 to 0.684), PR-AUC 0.227 (0.204 to 0.254).

## Part 2 • Component to evidence map
The owned component is in bold. The other rows are supporting work in the same pipeline; where a teammate owns that part of the team deliverable, the attribution table below says so.

**Table 2 • Each component and its evidence**

| DS component (brief 9.2) | Notebook sections | Evidence files | Completion check |
|---|---|---|---|
| Target and feature specification | 2, 3, 4 | `src/readmit_features.py`, `missingness.csv`, decision log | Leakage assert passes. Target mapping matches the brief |
| Baseline model | 6, 7 | `cv_folds.csv`, `baseline_logreg_pipeline.joblib` | LR CV PR-AUC 0.213, ROC-AUC 0.659; validation 0.226 / 0.672 (team split) |
| **Candidate models (owned)** | 7, `scripts/compare_on_shared_folds.py` | `experiment_table.csv`, `comparison_table.csv`, `cv_shared_folds.csv`, figure 04 | Same team split, folds, metrics and threshold for DT, RF, XGBoost and Koffi's reference; chosen as the team's final model |
| Evaluation and threshold | 8 to 11, `scripts/final_fit.py` | `outputs/final/` (threshold_record.json, test_confidence_intervals.csv, test_fairness.csv, test_time_thirds.csv), figure 09 | Threshold 0.16 set once on validation and recorded before the test; test scored once (ROC-AUC 0.669, PR-AUC 0.227) |
| Interpretation and packaging | 12, 13 | `permutation_importance.csv`, `readmission_pipeline.joblib`, `predict.py`, `input_schema.json`, `MODEL_CARD.md` | Fresh-process reload gives the same prediction |

## Part 3 • Acceptance checks (brief 9.2), all asserted in the notebook
- [x] No patient appears in both training and test partitions
- [x] The test set is not used for tuning (selection on training CV, threshold on validation, test scored once)
- [x] The same preprocessing is used in training and API inference (one saved pipeline, verified in a fresh process)
- [x] Results reproduce with a fixed random seed (42)

## Part 4 • Joint work attribution

**Table 3 • Joint work: my role and others’ roles**

| Item | My role | Others' role |
|---|---|---|
| Shared split (`split_assignment.csv`) | Reproduced and adopted it; compared both models on it | Koffi (author) |
| Peer review | Reviewed Koffi's package: reproduced all checks, like-for-like comparison, 3 suggestions for v1.1 | Koffi agreed all points |
| Model choice on shared folds | Scored my model on Koffi's folds; fold-by-fold comparison under the agreed rule | Koffi proposed the rule and the folds, and reproduced my scores independently |
| Final fit and threshold | Fitted the chosen model once in Python 3.11, set the threshold once on validation (0.16, 5 : 1 cost rule), scored the test once | Koffi confirmed the numbers on Windows and Linux |
| Package and API | Wrote `predict.py`, the API contract, the display fields and the T1 to T7 checks | Koffi built the official team package; both packages give identical answers on all 7 test inputs |
| Joint test T1 to T7 | Checked every screenshot against the expected result, asked for the T3 and T4 reruns, and signed off T1 to T7 | AI Engineering (Okezie Amuzienwa Njoku, Fanta Conta, Oluchi Loveth Agbo) built the app and API and ran the tests |
| Diagnosis grouping | Implemented the ICD-9 mapping | Data Analytics to confirm it matches A7 |
| Curated data | Consumer | Data Engineering (owner) |
| API contract | Drafted the DS side | AI Engineering (owner of routes and UI) |

## Part 5 • Where to look next
All hand-offs sent and received are tracked in [HANDOFFS.md](HANDOFFS.md).
