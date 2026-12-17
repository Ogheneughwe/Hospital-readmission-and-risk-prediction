<img src="assets/amdor_logo.png" width="160" alt="AMDOR Analytics">

# Model card: AMDOR Analytics hospital readmission risk (readmission-ds-v1.0)

## Overview
| Item | Detail |
|---|---|
| Task | Binary classification: is the encounter associated with readmission within 30 days? |
| Target | `readmitted == "<30"` → 1; `">30"` and `"NO"` → 0 |
| Model | XGBoost (400 trees, depth 5, learning rate 0.05, subsample 0.8), inside one sklearn Pipeline |
| Pipeline | `readmit_features.build_features` → median impute and scale numerics → one-hot (rare levels < 50 grouped) → XGBoost |
| Artefact | `outputs/models/readmission_pipeline.joblib` and `model_config.json` (threshold, allowed values, ranges) |
| Threshold | 0.16 (minimum cost on training out-of-fold predictions at an assumed 5 : 1 missed : extra-call cost) |
| Owner | Data Science track, AMDOR Analytics |

## Intended use
* **For:** an AMDOR Analytics learning prototype showing how a readmission-risk estimate could help prioritise post-discharge follow-up, served through the AI Engineering API.
* **Not for:** diagnosis, treatment or any clinical decision about a real patient. Not for patients discharged to hospice or who died (excluded from scope; the API rejects them).

## Data
* `diabetic_data.csv`: 101,766 encounters from 71,518 patients (historical US hospitals; see Strack et al., 2014).
* The modelling set is 99,340 encounters from 69,987 patients after excluding 2,423 expired or hospice discharges and 3 invalid-gender rows. The positive rate is 11.4%.
* **Inputs (42 raw fields):** length of stay, lab, procedure and medication counts, prior-year outpatient, emergency and inpatient visits, number of diagnoses, gender, age band, admission type and source, discharge disposition, medical specialty, diag_1 to diag_3 (grouped into 9 ICD-9 categories), glucose and A1C result, change, diabetesMed and 21 diabetes medication fields.
* **Not used:** `patient_nbr` (grouping key), `race` (fairness check only), `weight`, `payer_code`, `examide`, `citoglipton`.

## Evaluation
* **Split:** 20% of patients held out with `StratifiedGroupKFold` (seed 42), so no patient is in both sets. Model and threshold selection used 5-fold patient-grouped CV on training only. The test set was used once.

| Metric (test, n = 19,867) | Value | 95% CI (patient bootstrap, 1,000×) |
|---|---|---|
| ROC-AUC | 0.671 | 0.658 to 0.684 |
| PR-AUC | 0.235 | 0.216 to 0.257 |
| Recall @0.16 | 35.4% | 32.9% to 37.9% |
| Precision @0.16 | 22.8% | 21.1% to 24.4% |
| F1 @0.16 | 0.277 | 0.258 to 0.296 |

* **Baseline Logistic Regression (test):** ROC-AUC 0.662, PR-AUC 0.220.
* **Time-ordered check** (earlier-registered patients train, later test): ROC-AUC 0.670, PR-AUC 0.211.
* **Calibration:** across 10 risk deciles, the largest predicted-versus-observed gap is 2.0 points.

## Fairness (test, recall at 0.16)
| Group | Recall | Positives |
|---|---|---|
| Female / Male | 34.6% / 36.2% | 1,207 / 1,056 |
| AfricanAmerican / Caucasian | 37.8% / 35.4% | 407 / 1,731 |
| Age < 50 / 50 to 69 / 70+ | 45.8% / 34.4% / 33.4% | 284 / 884 / 1,095 |

Asian (11 positives), Hispanic (43), Other (34) and Missing race (37) are too small to judge.

## Interpretation
Permutation importance (fall in test PR-AUC): prior inpatient visits 0.065, discharge disposition 0.052, diagnosis codes 0.016, admission type and source 0.007, medical specialty 0.006. These show what the model **uses**. They are associations, not causes.

## Limitations and risks
* Discrimination is modest, and roughly 3 in 4 flags are false alarms.
* 68% of missed cases had no prior inpatient stay, so the model under-serves first-time admissions.
* The threshold depends on an assumed cost ratio (0.24 at 3 : 1, 0.09 at 10 : 1) and should be set against follow-up capacity.
* There are no dates. The file is sorted by patient, and time order is inferred.
* Frequent attenders contribute several rows and carry more weight in training.
* The model inherits whatever recording and access patterns existed in the source hospitals.

## Reproducibility
Seed 42 throughout. Refitting with the same seed gives identical test predictions (asserted). The saved model reloads in a fresh Python process and reproduces the notebook's prediction (asserted). Versions are in `model_config.json` and `requirements.txt`.

## Reference
Strack, B., DeShazo, J. P., Gennings, C., Olmo, J. L., Ventura, S., Cios, K. J., & Clore, J. N. (2014). Impact of HbA1c measurement on hospital readmission rates: Analysis of 70,000 clinical database patient records. *BioMed Research International, 2014*, Article 781670. https://doi.org/10.1155/2014/781670
