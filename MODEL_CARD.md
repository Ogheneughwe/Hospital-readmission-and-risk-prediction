<p align="center"><img src="assets/header.png" width="100%" alt="AMDOR Analytics, Intermediate Data Science Internship"></p>

# Model card: hospital readmission risk (readmission-ds-v1.1)

## Overview
| Item | Detail |
|---|---|
| Task | Binary classification: is the encounter associated with readmission within 30 days? |
| Target | `readmitted == "<30"` → 1; `">30"` and `"NO"` → 0 |
| Model | XGBoost (400 trees, depth 5, learning rate 0.05, subsample 0.8), inside one sklearn Pipeline |
| Pipeline | `readmit_features.build_features` → median impute and scale numerics → one-hot (rare levels < 50 grouped) → XGBoost |
| Artefact | `outputs/models/readmission_pipeline.joblib` and `model_config.json` (threshold, allowed values, ranges) |
| Threshold | **0.155**, the team operating threshold agreed on 17 Dec 2026. My 5 : 1 cost rule gives 0.17, close to it |
| Status | Comparison model in the team table. **Koffi's v1.0.0 stays the team reference** until v1.1 is checked and the joint decision is made |
| Owner | Ogheneughwe Godwin AKISE, Data Science track |

## Intended use
* **For:** a learning prototype showing how a readmission-risk estimate could help prioritise post-discharge follow-up, served through the AI Engineering API.
* **Not for:** diagnosis, treatment or any clinical decision about a real patient. Not for patients discharged to hospice or who died (excluded from scope; the API rejects them).

## Data
* `diabetic_data.csv`: 101,766 encounters from 71,518 patients (historical US hospitals; see Strack et al., 2014).
* The modelling set is 99,343 encounters from 69,990 patients after excluding 2,423 expired or hospice discharges. The positive rate is 11.4%.
* **Inputs (41 raw fields):** length of stay, lab, procedure and medication counts, prior-year outpatient, emergency and inpatient visits, number of diagnoses, age band, admission type and source, discharge disposition, medical specialty, diag_1 to diag_3 (Strack et al. groups: 9 categories plus Missing), glucose and A1C result, change, diabetesMed and 21 diabetes medication fields.
* **Not used:** `patient_nbr` (grouping key), `race` and `gender` (fairness checks only), `weight`, `payer_code`, `examide`, `citoglipton`.

## Evaluation
* **Split:** the team's shared `split_assignment.csv`: 70% train (69,538 encounters), 15% validation (14,899), 15% test (14,906), by patient, seed 42. No patient is in two sets (checked).
* **Model choice:** 5-fold patient-grouped CV on train, "simplest within one standard error of the best PR-AUC". CV PR-AUC 0.230, ROC-AUC 0.670.
* **Comparison and threshold check:** validation. **Test:** locked until the team's joint decision, then scored once.

| Metric (validation, n = 14,899) | Value | 95% CI (patient bootstrap, 1,000×) |
|---|---|---|
| ROC-AUC | 0.683 | 0.667 to 0.699 |
| PR-AUC | 0.245 | 0.217 to 0.272 |
| Recall @0.155 | 38.9% | 35.6% to 42.5% |
| Precision @0.155 | 23.4% | 21.2% to 25.5% |
| F1 @0.155 | 0.292 | 0.267 to 0.317 |
| Share flagged | 19.0% | 17.9% to 20.1% |

* **Shared training folds (team rule for model choice):** mean PR-AUC 0.230 (0.231 with Koffi's 4 inputs removed), against 0.220 for Koffi v1.1, ahead on 5 of 5 folds (paired p = 0.019; 0.003 for 37 inputs).
* **Same patients, other models:** Koffi v1.0.0 has ROC-AUC 0.681 and PR-AUC 0.243. The Logistic Regression baseline has 0.672 and 0.226.
* **Time check** (validation thirds by patient number): ROC-AUC 0.683, 0.690 and 0.676 for early, middle and late patients.
* **Calibration:** mean predicted 11.5% against observed 11.4%. The largest gap across 10 deciles is 1.2 points.

## Fairness (validation, recall at 0.155)
| Group | Recall | Positives |
|---|---|---|
| Female / Male | 38.7% / 39.2% | 932 / 763 |
| AfricanAmerican / Caucasian | 42.1% / 37.6% | 328 / 1,278 |
| Age < 50 / 50 to 69 / 70+ | 57.3% / 35.5% / 34.3% | 307 / 619 / 769 |

Asian (8 positives), Hispanic (39), Other (15) and Missing race (27) are too small to judge.

## Interpretation
Permutation importance (fall in validation PR-AUC): prior inpatient visits 0.079, discharge disposition 0.050, diagnosis codes 0.012, prior emergency visits 0.005, medical specialty 0.004. These show what the model **uses**. They are associations, not causes.

## Limitations and risks
* Discrimination is modest, and roughly 3 in 4 flags are false alarms.
* 69% of missed cases had no prior inpatient stay, so the model under-serves first-time admissions.
* Recall is much higher for under-50s than for older patients.
* Validation was in view when the team threshold was set, so validation scores are slightly optimistic.
* The threshold is really a capacity choice: my cost rule gives 0.27 at 3 : 1 and 0.09 at 10 : 1.
* There are no dates. The file is sorted by patient, and time order is inferred.
* Frequent attenders contribute several rows and carry more weight in training.
* The model inherits whatever recording and access patterns existed in the source hospitals.

## Reproducibility
Seed 42 throughout. Refitting with the same seed gives identical validation predictions (asserted). The saved model reloads in a fresh Python process and reproduces the notebook's prediction (asserted). Versions are in `model_config.json` and `requirements-inference.txt`. The team will refit under the library versions AI Engineering chooses.

## Version history
* **v1.1:** team split, 41 inputs (gender removed), threshold 0.155, test locked.
* **v1.0:** my own 80/20 split, 42 inputs, threshold 0.16. Private test ROC-AUC 0.671. Superseded.

## Reference
Strack, B., DeShazo, J. P., Gennings, C., Olmo, J. L., Ventura, S., Cios, K. J., & Clore, J. N. (2014). Impact of HbA1c measurement on hospital readmission rates: Analysis of 70,000 clinical database patient records. *BioMed Research International, 2014*, Article 781670. https://doi.org/10.1155/2014/781670
