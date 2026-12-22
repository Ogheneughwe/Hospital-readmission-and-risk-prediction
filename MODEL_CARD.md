<p align="center"><img src="assets/header.png" width="100%" alt="AMDOR Analytics, Intermediate Data Science Internship"></p>

# Model card: hospital readmission risk (readmission-ds-v1.2-final)

**Status: the Data Science track's final model** (team decision, 17 December 2026). It was chosen over Koffi's v1.1 by the rule fixed in advance: ahead on all 5 shared training folds, by more than the fold-to-fold spread.

## Overview
| Item | Detail |
|---|---|
| Task | Binary classification: is the encounter associated with readmission within 30 days? |
| Target | `readmitted == "<30"` → 1; `">30"` and `"NO"` → 0 |
| Model | XGBoost (400 trees, depth 5, learning rate 0.05, subsample 0.8), inside one sklearn Pipeline |
| Pipeline | `readmit_features.build_features` → median impute and scale numerics → one-hot (rare levels < 50 grouped) → XGBoost |
| Inputs | 38 raw fields: the v1.1 inputs minus `max_glu_serum`, `diabetesMed`, `change`, and the engineered medication-change count; the feature step turns them into 40 model inputs (11 numeric, 29 categorical). Earlier notes and result files call this the "37-input version", which was a counting error: one of the four removed inputs is engineered, not a raw field |
| Threshold | **0.16**, set once on validation as the minimum cost at 5 : 1 (missed : extra call). Flag rate is reported, not targeted |
| Artefact | `outputs/final/model/readmission_pipeline.joblib` and `model_config.json` |
| Environment | Python 3.11.15, scikit-learn 1.9.1, XGBoost 3.2.0, pandas 3.1.2, numpy 2.4.6, joblib 1.6.0 (the set AI Engineering runs) |
| Owner | Final fit: Ogheneughwe Godwin AKISE. Package and integration checks: Koffi (Data Science track) |

## Intended use
* **For:** a learning prototype showing how a readmission-risk estimate could help prioritise post-discharge follow-up, served through the AI Engineering API.
* **Not for:** diagnosis, treatment or any clinical decision about a real patient. Not for patients discharged to hospice or who died (excluded from scope; the API rejects them).

## Data
* `diabetic_data.csv`: 101,766 encounters from 71,518 patients (historical US hospitals; Strack et al., 2014). UCI Machine Learning Repository, CC BY 4.0, de-identified.
* The modelling set is 99,343 encounters from 69,990 patients after excluding 2,423 expired or hospice discharges. The positive rate is 11.4%.
* **Not used:** `patient_nbr` (grouping key), `race` and `gender` (fairness checks only), `weight`, `payer_code`, `examide`, `citoglipton`, and the 4 inputs removed by cross-validation.

## How it was chosen and evaluated (team rules)
1. **Every choice by grouped CV on the training patients:** 5 shared folds (48,988 patients, 69,538 encounters). In this library set the model scores mean PR-AUC 0.229 and ROC-AUC 0.670, against 0.220 and 0.668 for Koffi's v1.1.
2. **Validation once, for the threshold:** fitted once on all 69,538 training encounters, then the threshold was set on 14,899 validation encounters. It was written to `threshold_record.json` before any test patient was loaded.
3. **Test once, at the end:** 14,906 encounters. A lock file prevents a second scoring.
4. **Independent check (Koffi, 17 Dec):** the saved model gives the expected answer on his Windows laptop (probability 0.1044). His own build gives the same probabilities, with a largest difference of 0.00000003 and identical decisions on every test record. The refit reproduces exactly on Linux, and within 0.0006 PR-AUC on Windows.

| Metric (test, n = 14,906) | Value | 95% CI (patient bootstrap, 1,000×) |
|---|---|---|
| ROC-AUC | **0.669** | 0.654 to 0.684 |
| PR-AUC (base rate 0.114) | **0.227** | 0.204 to 0.254 |
| Recall @0.16 | 33.1% | 30.2% to 35.9% |
| Precision @0.16 | 22.1% | 20.2% to 23.9% |
| F1 @0.16 | 0.265 | 0.243 to 0.286 |
| Share flagged | 17.1% (about 1 in 6) | 16.2% to 18.0% |

* **Confusion matrix (test):** 562 readmissions caught, 1,137 missed, 1,985 extra follow-up calls, 11,222 correctly not flagged.
* **Cost at 5 : 1:** 7,670 units for the model, against 8,495 for flagging nobody and 13,207 for calling everyone.
* **Same test patients, Koffi's v1.0.0** (scored once earlier): ROC-AUC 0.660, PR-AUC 0.211.
* **Validation, for reference:** ROC-AUC 0.683, PR-AUC 0.244, recall 37.1%.
* **Calibration (test):** mean predicted 11.2% against observed 11.4%. The largest gap across deciles is 1.5 points.
* **Time check (test thirds by patient number):** ROC-AUC 0.682, 0.671 and 0.653 for early, middle and late patients.

## Fairness (test, at 0.16)
| Group | Recall | Precision | Positives |
|---|---|---|---|
| Female / Male | 36.2% / 29.1% | 22.9% / 20.9% | 954 / 745 |
| AfricanAmerican / Caucasian | 32.7% / 33.7% | 19.3% / 23.1% | 315 / 1,311 |
| Age < 50 / 50 to 69 / 70+ | 39.3% / 33.3% / 31.0% | 26.5% / 20.7% / 21.7% | 267 / 583 / 849 |

Asian (4 positives), Hispanic (23), Other (18) and Missing race (28) are too small to judge. Gender is not an input, yet recall is 7 points lower for men on test (the gap was under 1 point on validation). This should be monitored.

## Limitations and risks
* Discrimination is modest, and roughly 4 in 5 flags are false alarms. The score supports prioritising follow-up, not deciding care.
* 66% of missed readmissions had no prior inpatient stay (22% of those caught), so first-time admissions are the blind spot.
* Performance is lower for the latest patients (ROC-AUC 0.653 against 0.682 for the earliest). Monitor for drift and refresh over time.
* The threshold is really a capacity choice. The 5 : 1 cost ratio is an assumption.
* There are no dates. The file is sorted by patient, and time order is inferred.
* Frequent attenders contribute several rows and carry more weight in training.
* The model inherits whatever recording and access patterns existed in the source hospitals.

## Reproducibility
Run `python scripts/final_fit.py` in the Python 3.11 set (`requirements-inference.txt`). Seed 42 throughout. A second run is refused because the test is locked. `--reproduce` never touches the delivered files. It checks the saved model's checksum, refits into `outputs/final/reproduce_check/` and compares the threshold exactly and the test metrics within a tolerance (0.002 for ROC-AUC and PR-AUC). This is because refits on Windows differ in the fourth decimal (floating point), as Koffi found. The saved model's SHA-256 is recorded in `outputs/final/final_metrics.json`.

## Version history
* **v1.2-final:** 38 raw inputs, fitted in the Python 3.11 set, threshold 0.16 on validation, test scored once.
* **v1.1:** team split, 41 raw fields (gender removed), compared on validation and shared folds.
* **v1.0:** my own 80/20 split, 42 inputs. Superseded.

## Reference
Strack, B., DeShazo, J. P., Gennings, C., Olmo, J. L., Ventura, S., Cios, K. J., & Clore, J. N. (2014). Impact of HbA1c measurement on hospital readmission rates: Analysis of 70,000 clinical database patient records. *BioMed Research International, 2014*, Article 781670. https://doi.org/10.1155/2014/781670
