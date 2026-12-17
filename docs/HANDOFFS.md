<img src="../assets/amdor_logo.png" width="160" alt="AMDOR Analytics">

# AMDOR Analytics: Data Science hand-offs
**AMDOR Analytics** · Hospital Readmission Risk Prediction · Ogheneughwe Godwin AKISE, Data Science track

This is the single place to track every hand-off the brief asks of the Data Science track. Update the **Status** column as each one is sent or received, and record it in `WORK_LOG.md` too.

## 1. Hand-offs I send

| # | Hand-off | To | Due (brief) | Files | Status | How the receiver checks it |
|---|---|---|---|---|---|---|
| S1 | Input/output contract | AI Engineering | Mon to Tue | `docs/API_CONTRACT.md`, `outputs/input_schema.json`, `outputs/sample_request.json`, `outputs/sample_response.json` | **Ready**, draft to agree | Sample request returns probability 0.0554, class 0, threshold 0.16 |
| S2 | Baseline model | AI Engineering | Tue | `outputs/models/baseline_logreg_pipeline.joblib`, `src/readmit_features.py` | **Ready** | Loads with the pinned versions and scores the sample request |
| S3 | Final model, preprocessing and threshold | AI Engineering | Thu midday | `outputs/models/readmission_pipeline.joblib`, `outputs/models/model_config.json`, `src/readmit_features.py`, `src/predict.py`, `requirements-inference.txt` | **Ready**. Re-run on curated v1.0 before freezing | `python src/predict.py outputs/sample_request.json` gives the sample response. Integration tests in section 4 pass |
| S4 | Shared modelling standards | DS track | Mon | Decision log (notebook section 3.2), `docs/WORK_LOG.md` open decisions | **Ready** to propose | Each DS intern confirms target, split, seed, metrics and exclusions |
| S5 | Experiment results | DS track | Tue to Wed | `outputs/experiment_table.csv`, `outputs/cv_folds.csv` | **Ready** | Same split, seed and metrics as the agreed standard |
| S6 | Count checkpoints | Data Analytics, Data Engineering | Tue to Wed | Section 3 below | **Ready** | Counts match their KPI checkpoints and the data-quality report |
| S7 | Daily task update | Track lead | Daily | Template in section 5.6 | Send each day | Posted by end of day |
| S8 | DS section of the shared report and deck | Coordinator | Thu to Fri | `report/`, `presentation/` | **Not started** | Target, features, model approach, evaluation and limitations covered |
| S9 | Final evidence pack and work log | Track lead | Fri | `docs/EVIDENCE_PACK.md`, `docs/WORK_LOG.md` | Fill in during the week | Owned component and all five days completed |

## 2. Hand-offs I receive

| # | Hand-off | From | Due (brief) | What I need from it | What I do with it | Status |
|---|---|---|---|---|---|---|
| R1 | Data dictionary and target mapping | Data Engineering | Mon | Confirm `<30` = 1, `"?"` = missing, `"None"` = not tested | Check it against `src/readmit_features.py` | Waiting |
| R2 | Interim curated dataset v0.1 | Data Engineering | Tue midday | Same 49 columns plus binary target. Keep `patient_nbr` | Run the baseline on it | Waiting |
| R3 | Final curated dataset v1.0 | Data Engineering | Wed midday | Model-ready data, `patient_nbr` as grouping key only | Replace `data/diabetic_data.csv`, re-run, reconcile counts | Waiting |
| R4 | Data-quality report | Data Engineering | Wed | Missing-field decisions and exclusions | Align the decision log | Waiting |
| R5 | Diagnosis and length-of-stay mappings, KPI checkpoints | Data Analytics | Mon to Wed | Their ICD-9 grouping and count checkpoints | Make the diagnosis grouping identical. Reconcile counts | Waiting |
| R6 | API contract response, mock response, integration template | AI Engineering | Tue to Thu | Confirmation of field names and route | Adjust `predict.py` if needed | Waiting |

## 3. Count checkpoints for reconciliation (raw `diabetic_data.csv`)

| Checkpoint | Value |
|---|---|
| Encounters | 101,766 |
| Columns | 49 (no `encounter_id`) |
| Unique patients | 71,518 |
| Readmitted `<30` / `>30` / `NO` | 11,357 / 35,545 / 54,864 |
| Positive rate | 11.2% |
| Expired or hospice discharges (IDs 11, 13, 14, 19, 20, 21) | 2,423 |
| Gender `Unknown/Invalid` | 3 |
| Modelling encounters after exclusions | 99,340 (69,987 patients, 11.4% positive) |
| Train / test (patient-aware, seed 42) | 79,473 / 19,867 encounters; 0 patients in both |

## 4. Thursday integration tests (with AI Engineering)

| Test | Input | Expected result |
|---|---|---|
| T1 Happy path | `sample_request.json` | `ok: true`, probability 0.0554, class 0, threshold 0.16, version `readmission-ds-v1.0` |
| T2 Missing required field | Remove `diag_1` | `ok: false`, "missing field: diag_1" |
| T3 Out of scope | `discharge_disposition_id = 11` | `ok: false`, expired or hospice message |
| T4 Wrong type | `number_inpatient = "abc"` | `ok: false`, "must be a number" |
| T5 Optional fields | Required fields only | `ok: true` (defaults applied) |
| T6 Threshold read from config | Change `threshold` in `model_config.json` | The app shows the new threshold without a code change |
| T7 Disclaimer shown | Any result | The disclaimer is visible next to the estimate |

Record any defect and its fix in `WORK_LOG.md`.

## 5. Ready-to-send messages
Replace the names in square brackets before sending.

### 5.1 To AI Engineering: contract and baseline (Tuesday)
> Hi [name], here is the Data Science side of the AMDOR readmission API contract: `docs/API_CONTRACT.md`, `input_schema.json`, and a sample request and response. There are 15 required fields and 27 optional ones with defaults. The response returns probability, predicted class, threshold, a plain-language message, the model version and a disclaimer that must stay visible. The baseline model (`baseline_logreg_pipeline.joblib`) is attached for mock wiring, and `src/predict.py` shows how to load and call it. Please use the library versions in `requirements-inference.txt`, because the saved model needs them. Can you confirm the field names and route by end of Tuesday?

### 5.2 To AI Engineering: final model (Thursday midday)
> Hi [name], the final AMDOR readmission model is frozen as `readmission-ds-v1.0`: XGBoost inside one pipeline with the same preprocessing as training, and threshold [0.16 / agreed value] stored in `model_config.json`. Please read the threshold from the config and never hard-code it. The package contains the model, config, `src/` and pinned requirements. Test calls T1 to T7 are in `docs/HANDOFFS.md`. Shall we run them together at [time]?

### 5.3 To Data Engineering
> Hi [name], for the AMDOR curated dataset, could v0.1 and v1.0 please: (1) keep `patient_nbr` as a grouping key, (2) keep `"None"` in `A1Cresult` and `max_glu_serum` as a value meaning "not tested" rather than converting it to missing, and (3) add a flag for expired or hospice discharges (IDs 11, 13, 14, 19, 20, 21, 2,423 rows) so we can agree whether to exclude them? My raw counts for reconciliation are in `docs/HANDOFFS.md` section 3.

### 5.4 To Data Analytics
> Hi [name], to keep Data Science and Analytics aligned, could you share your ICD-9 diagnosis grouping and length-of-stay bands? I currently use the Strack et al. (2014) groups (Circulatory, Respiratory, Digestive, Diabetes, Injury, Musculoskeletal, Genitourinary, Neoplasms, Other, Missing). My count checkpoints are in section 3. Let me know if any of yours differ.

### 5.5 To the DS track
> Hi team, to make our AMDOR results comparable I propose: target `<30` = 1; StratifiedGroupKFold on `patient_nbr`, seed 42, 20% of patients for test; 5-fold grouped CV for model choice; PR-AUC, ROC-AUC, recall, precision, F1 and confusion matrix with patient-bootstrap 95% CIs; threshold chosen on CV only. Open points: excluding expired or hospice discharges, dropping `payer_code`, keeping `race` for fairness checks only, and the cost ratio (5 : 1 proposed). Can we agree these at today's check-in?

### 5.6 Daily update to track lead (template)
> **[Day] update, Ogheneughwe (Data Science)**
> Done: [one line]
> Next: [one line]
> Blockers: [none / what and who can help]
> Hand-offs: [sent / received today]
