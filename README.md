<!-- Add the AMDOR logo as assets/amdor_logo.png, then uncomment the next line -->
<!-- <p align="center"><img src="assets/amdor_logo.png" width="180" alt="AMDOR Analytics"></p> -->

# Hospital Readmission Risk Prediction
### AMDOR Analytics · Data Science track

![Python](https://img.shields.io/badge/Python-3.10%2B-455F51)
![scikit-learn](https://img.shields.io/badge/scikit--learn-pipeline-63A537)
![XGBoost](https://img.shields.io/badge/XGBoost-chosen%20model-D9730F)
![Colab](https://img.shields.io/badge/Google%20Colab-ready-63A537)
![Status](https://img.shields.io/badge/status-learning%20prototype-A6A6A6)

> **Prototype disclaimer.** This is an AMDOR Analytics learning and research prototype. Its outputs describe statistical associations in historical data. It is **not** a clinical decision-making tool and must not be used for diagnosis, treatment or clinical instruction.

This repo holds the Data Science track's pipeline for estimating, at discharge, whether a diabetes inpatient encounter is associated with a readmission **within 30 days**. It uses `diabetic_data.csv` (101,766 encounters, 49 columns, 71,518 patients) and plugs into the Data Engineering curated dataset and the AI Engineering API.

## Key results (held-out test set, used once)

| Metric | Chosen model: XGBoost (depth 5) | 95% CI | Logistic Regression baseline |
|---|---|---|---|
| ROC-AUC | **0.671** | 0.658 to 0.684 | 0.662 |
| PR-AUC (base rate 0.114) | **0.235** | 0.216 to 0.257 | 0.220 |
| Recall at threshold 0.16 | **35.4%** | 32.9% to 37.9% | 30.4% |
| Precision at threshold 0.16 | **22.8%** | 21.1% to 24.4% | 23.6% |
| F1 | 0.277 | 0.258 to 0.296 | 0.266 |
| Share of encounters flagged | 17.7% | 17.0% to 18.5% | 14.7% |

* **Test:** 19,867 encounters from 13,951 patients, with no patient overlap with training.
* **Confusion matrix:** 800 caught, 1,463 missed, 2,714 extra follow-up calls, 14,890 correctly not flagged.
* **Cost at an assumed 5 : 1 (missed : extra call):** 10,029 units for the model, against 11,315 for flagging nobody and 17,604 for calling everyone.
* **Time-ordered check:** trained on earlier-registered patients and tested on later ones, ROC-AUC is 0.670 and PR-AUC 0.211, so performance holds over time.
* **Strongest associations:** prior inpatient visits, discharge disposition and diagnosis codes. These are associations, not causes.

## Method

```mermaid
flowchart LR
  A[diabetic_data.csv<br/>101,766 rows] --> B[Load with keep_default_na=False<br/>'?' = missing, 'None' = not tested]
  B --> C[Exclude expired/hospice 2,423<br/>and invalid gender 3<br/>99,340 rows]
  C --> D[Patient-aware split<br/>StratifiedGroupKFold, seed 42<br/>80% / 20% patients]
  D --> E[5-fold grouped CV on train<br/>LR · DT · RF · XGBoost]
  E --> F[Select: simplest within 1 SE<br/>of best PR-AUC]
  F --> G[Threshold on OOF<br/>min cost at 5:1]
  G --> H[Test once<br/>patient bootstrap 95% CI]
  H --> I[Time-ordered check<br/>fairness · importance]
  I --> J[Saved pipeline + predict.py<br/>for AI Engineering API]
```

## Chart gallery

| | |
|---|---|
| ![](outputs/figures/01_target_distribution.png) | ![](outputs/figures/02_time_order_evidence.png) |
| ![](outputs/figures/03_rate_by_prior_inpatient.png) | ![](outputs/figures/04_cv_model_comparison.png) |
| ![](outputs/figures/05_threshold_tradeoff.png) | ![](outputs/figures/07_calibration.png) |
| ![](outputs/figures/06_test_evaluation.png) | ![](outputs/figures/08_permutation_importance.png) |

## Repo structure

```
data/            diabetic_data.csv (raw; switch to the Data Engineering curated v1.0 when published)
notebooks/       Hospital_Readmission_DS_Pipeline.ipynb  (executed, Run all ready)
src/             readmit_features.py (feature builder used inside the saved model), predict.py (API helper)
outputs/         figures/, models/, metrics.json, confidence_intervals.csv, experiment_table.csv,
                 cv_folds.csv, threshold_table.csv, fairness.csv, permutation_importance.csv,
                 time_order_check.csv, input_schema.json, sample_request.json, sample_response.json
docs/            HANDOFFS.md, API_CONTRACT.md, WORK_LOG.md, EVIDENCE_PACK.md, STEP_BY_STEP_GUIDE.md
report/          shared technical report section (to come)
presentation/    DS slides for the shared deck (to come)
assets/          logo and images
MODEL_CARD.md    requirements.txt    requirements-inference.txt (exact versions for the API)
```

## How to run

**Google Colab:** open `notebooks/Hospital_Readmission_DS_Pipeline.ipynb`, choose Runtime, then Run all, and upload `diabetic_data.csv` when asked. The run takes about 3 minutes. The last cell downloads `readmission_ds_outputs.zip`.

**Locally:**
```bash
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute --inplace notebooks/Hospital_Readmission_DS_Pipeline.ipynb
python src/predict.py outputs/sample_request.json     # score one encounter with the saved model
```

## Decisions and traps

| Trap | Decision |
|---|---|
| `"?"` is the missing marker | Treated as missing. Specialty and diagnosis get an explicit "Missing" group |
| `"None"` in `A1Cresult` and `max_glu_serum` means not tested | Kept as a real level. pandas would otherwise turn it into NaN |
| `examide`, `citoglipton` constant, `weight` 96.9% missing | Dropped |
| `payer_code` 39.6% missing, drifts with file order | Dropped (*to agree with DS track*) |
| `race` is a sensitive attribute | Not a model input, used only for the fairness check (*to agree*) |
| Expired or hospice discharges (11, 13, 14, 19, 20, 21) | Excluded, 2,423 rows (*to agree with Data Engineering*) |
| Repeat patients | Patient-aware split, `patient_nbr` is never a feature, asserted |
| File sorted by patient, rows within a patient in time order | No feature uses a patient's other rows. Time-ordered check added |
| 11.4% positive class | No re-weighting, so probabilities stay usable (max calibration gap 2.0 points). The threshold handles imbalance |

## Limitations

* Discrimination is modest (ROC-AUC 0.67). Most flags are false alarms, so the score supports prioritising follow-up, not deciding care.
* 68% of missed readmissions had no prior inpatient stay. First-time admissions are the model's blind spot.
* Recall is higher for under-50s (45.8%) than for 70+ (33.4%). Asian, Hispanic, Other and Missing race groups are too small to judge.
* The 5 : 1 cost ratio is an assumption. The threshold moves from 0.24 (3 : 1) to 0.09 (10 : 1).
* There are no dates. Time order is inferred from file position and patient numbers.
* The data come from historical US hospitals (Strack et al., 2014), so results may not transfer.

## Reference
Strack, B., DeShazo, J. P., Gennings, C., Olmo, J. L., Ventura, S., Cios, K. J., & Clore, J. N. (2014). Impact of HbA1c measurement on hospital readmission rates: Analysis of 70,000 clinical database patient records. *BioMed Research International, 2014*, Article 781670. https://doi.org/10.1155/2014/781670

## Author
**Ogheneughwe Godwin AKISE**, Data Science intern, AMDOR Analytics
[GitHub](https://github.com/Ogheneughwe) · [X](https://x.com/ogheneughwe)

*My contribution:* see [docs/EVIDENCE_PACK.md](docs/EVIDENCE_PACK.md). *Hand-offs to other tracks:* see [docs/HANDOFFS.md](docs/HANDOFFS.md). The Data Science component I own is marked there, and joint work names each contributor's role.
