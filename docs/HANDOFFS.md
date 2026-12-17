<p align="center"><img src="../assets/header.png" width="100%" alt="AMDOR Analytics, Intermediate Data Science Internship"></p>

# Data Science hand-offs
Hospital Readmission Risk Prediction · Ogheneughwe Godwin AKISE, Data Science track

This is the single place to track every hand-off the brief asks of the Data Science track. Update the **Status** column as each one is sent or received, and record it in `WORK_LOG.md` too.

> **Team position (17 Dec 2026).** After the DS peer review, the track agreed one shared setup: Koffi's `split_assignment.csv`, 99,343 encounters, no gender or race inputs, threshold 0.155, test locked until the joint decision. **Koffi's v1.0.0 is the team reference model** that AI Engineering has already checked. My v1.1 model is in the comparison table. Only the model chosen at the joint decision goes to AI Engineering as final.

## 1. Hand-offs I send

| # | Hand-off | To | Due (brief) | Files | Status | How the receiver checks it |
|---|---|---|---|---|---|---|
| S1 | Input/output contract (DS side) | AI Engineering | Mon to Tue | `docs/API_CONTRACT.md`, `outputs/input_schema.json`, `outputs/sample_request.json`, `outputs/sample_response.json` | **Ready (v1.1)**. Align with the contract AI Engineering already uses for Koffi's v1.0.0 | Sample request returns probability 0.1046, class 0, threshold 0.155 |
| S2 | Baseline model | AI Engineering | Tue | `outputs/models/baseline_logreg_pipeline.joblib`, `src/readmit_features.py` | **Ready (v1.1)**, for mock wiring only | Loads with the pinned versions and scores the sample request |
| S3 | Final model, preprocessing and threshold | AI Engineering | Thu midday | `outputs/models/readmission_pipeline.joblib`, `model_config.json`, `src/`, `requirements-inference.txt` | **On hold** for the joint decision. On the shared folds my model leads by 0.010 to 0.011 PR-AUC (5 of 5 folds). If chosen: drop the 4 inputs, set the threshold on validation, then test once | `python src/predict.py outputs/sample_request.json` gives the sample response. Tests T1 to T7 pass |
| S4 | Shared modelling standards | DS track | Mon | Decision log (notebook section 3.2) | **Agreed 17 Dec** (peer review) | All DS interns use the same split, inputs, metrics and threshold |
| S5 | Comparison table row | DS track | Tue to Wed | `outputs/comparison_table.csv`, `outputs/experiment_table.csv`, `outputs/cv_folds.csv` | **Ready (v1.1)**, shared split | Same patients, metrics and threshold as Koffi's reference row |
| S6 | Count checkpoints | Data Analytics, Data Engineering | Tue to Wed | Section 3 below | **Ready** | Counts match their KPI checkpoints and the data-quality report |
| S7 | Daily task update | Track lead | Daily | Template in section 5.6 | Send each day | Posted by end of day |
| S8 | DS section of the shared report and deck | Coordinator | Thu to Fri | `report/`, `presentation/` | **Not started** | Target, features, model approach, evaluation and limitations covered |
| S9 | Final evidence pack and work log | Track lead | Fri | `docs/EVIDENCE_PACK.md`, `docs/WORK_LOG.md` | Fill in during the week | Owned component and all five days completed |
| S10 | Peer review of Koffi's package | Koffi (DS track) | Wed | `Reply_to_Koffi.pdf`, `Reply_to_Koffi_Inputs.pdf`, `Reply_to_Koffi_Folds.pdf` | **Sent 17 Dec** | Koffi agreed all points, redid the input choice on CV, adopted the 3 rules and sent the folds |
| S11 | My scores on the shared folds | Koffi (DS track) | Thu | `outputs/cv_shared_folds.csv`, `outputs/model_decision_shared_folds.json` | **Ready** | Two new columns for his Table 2, same folds, paired by fold |

## 2. Hand-offs I receive

| # | Hand-off | From | Due (brief) | What I need from it | What I do with it | Status |
|---|---|---|---|---|---|---|
| R1 | Data dictionary and target mapping | Data Engineering | Mon | Confirm `<30` = 1, `"?"` = missing, `"None"` = not tested | Check it against `src/readmit_features.py` | Waiting |
| R2 | Interim curated dataset v0.1 | Data Engineering | Tue midday | Same 49 columns plus binary target. Keep `patient_nbr` | Run the baseline on it | Waiting |
| R3 | Final curated dataset v1.0 | Data Engineering | Wed midday | Model-ready data, `patient_nbr` as grouping key only | Replace `data/diabetic_data.csv`, re-run, reconcile counts | Waiting |
| R4 | Data-quality report | Data Engineering | Wed | Missing-field decisions and exclusions | Align the decision log | Waiting |
| R5 | Diagnosis and length-of-stay mappings, KPI checkpoints | Data Analytics | Mon to Wed | Their diagnosis grouping and count checkpoints | Use their grouping (Strack if no preference). Reconcile counts | Waiting |
| R6 | API contract response, integration template, chosen library versions | AI Engineering | Tue to Thu | Field names, route and the library set for the service | Refit and re-verify under their versions | Waiting |
| R7 | Shared split and reference results | Koffi (DS track) | Wed | `split_assignment.csv`, reference results, verification script | Adopted in v1.1 | **Received 17 Dec** |
| R8 | The 4 inputs to drop and how they were chosen | Koffi (DS track) | Thu | Names and method | Checked: chosen by grouped CV on train (`max_glu_serum`, `n_drugs_changed`, `diabetesMed`, `change`; −0.0008 PR-AUC together) | **Received 17 Dec** |
| R9 | Shared training folds and reference CV scores | Koffi (DS track) | Thu | `training_folds.csv`, `cv_reference_scores.csv`, check script | Verified (all checks pass, identical to my folds, his v1.0 reproduces). My model scored on them: `outputs/cv_shared_folds.csv` | **Received 17 Dec** |

## 3. Count checkpoints for reconciliation (raw `diabetic_data.csv`)

| Checkpoint | Value |
|---|---|
| Encounters | 101,766 |
| Columns | 49 (no `encounter_id`) |
| Unique patients | 71,518 |
| Readmitted `<30` / `>30` / `NO` | 11,357 / 35,545 / 54,864 |
| Positive rate | 11.2% |
| Expired or hospice discharges (IDs 11, 13, 14, 19, 20, 21) | 2,423 |
| Gender `Unknown/Invalid` | 3 (kept; gender is not a model input) |
| Modelling encounters after exclusions | 99,343 (69,990 patients, 11.4% positive) |
| Team split: train / validation / test | 69,538 / 14,899 / 14,906 encounters; 0 patients in two sets |

## 4. Integration tests (with AI Engineering, for whichever model is chosen)

| Test | Input | Expected result (my v1.1 model) |
|---|---|---|
| T1 Happy path | `sample_request.json` | `ok: true`, probability 0.1046, class 0, threshold 0.155, version `readmission-ds-v1.1` |
| T2 Missing required field | Remove `diag_1` | `ok: false`, "missing field: diag_1" |
| T3 Out of scope | `discharge_disposition_id = 11` | `ok: false`, expired or hospice message |
| T4 Wrong type | `number_inpatient = "abc"` | `ok: false`, "must be a number" |
| T5 Optional fields | Required fields only (14) | `ok: true` (defaults applied) |
| T6 Threshold read from config | Change `threshold` in `model_config.json` | The app shows the new threshold without a code change |
| T7 Disclaimer shown | Any result | The disclaimer is visible next to the estimate |

Record any defect and its fix in `WORK_LOG.md`.

## 5. Ready-to-send messages
Replace the names in square brackets before sending.

### 5.1 To AI Engineering: contract alignment
> Hi [name], I understand you have already checked Koffi's v1.0.0, which stays the AMDOR Data Science reference. For the joint decision I have a comparison model (v1.1) on the same shared split. Its contract has 14 required fields and 27 optional ones with defaults, and no gender or race. The response returns probability, predicted class, threshold (0.155), a message, the model version and a disclaimer. Details are in `docs/API_CONTRACT.md`. Which library versions will the service use? We will refit and re-verify under them.

### 5.2 To AI Engineering: final model (after the joint decision)
> Hi [name], the Data Science track has chosen [model and version] as the final AMDOR readmission model. It runs inside one pipeline with the same preprocessing as training, and threshold 0.155 is stored in `model_config.json`. Please read the threshold from the config and never hard-code it. Test calls T1 to T7 are in `docs/HANDOFFS.md`. Shall we run them together at [time]?

### 5.3 To Data Engineering
> Hi [name], for the AMDOR curated dataset, could v0.1 and v1.0 please: (1) keep `patient_nbr` as a grouping key, (2) keep `"None"` in `A1Cresult` and `max_glu_serum` as a value meaning "not tested" rather than converting it to missing, and (3) flag expired or hospice discharges (IDs 11, 13, 14, 19, 20, 21, 2,423 rows), which the DS track has agreed to exclude? Our counts for reconciliation are in `docs/HANDOFFS.md` section 3 (99,343 modelling encounters).

### 5.4 To Data Analytics
> Hi [name], the Data Science track tested two diagnosis groupings (ICD-9 chapters and the Strack et al., 2014 groups). They score the same, so we would like you to choose the one that fits your dashboards. If you have no preference, we will use Strack (Circulatory, Respiratory, Digestive, Diabetes, Injury, Musculoskeletal, Genitourinary, Neoplasms, Other, Missing). Our count checkpoints are in section 3. Let me know if any of yours differ.

### 5.5 To the DS track: comparison table
> Hi team, my v1.1 row is in the AMDOR comparison table on the shared split. On the 14,899 validation encounters, XGBoost (depth 5, 41 inputs, no gender) scores ROC-AUC 0.683 and PR-AUC 0.245, against 0.681 and 0.243 for Koffi's v1.0.0. At 0.155 it flags 19.0% with recall 38.9%. Time thirds: 0.683, 0.690 and 0.676. Test is still locked. Files: `outputs/comparison_table.csv`.

### 5.6 Daily update to track lead (template)
> **[Day] update, Ogheneughwe (Data Science)**
> Done: [one line]
> Next: [one line]
> Blockers: [none / what and who can help]
> Hand-offs: [sent / received today]
