<p align="center"><img src="../assets/header.png" width="100%" alt="AMDOR Analytics, Intermediate Data Science Internship"></p>

**API CONTRACT • DATA SCIENCE TO AI ENGINEERING**

# Hospital Readmission Risk: API Contract
### What the app sends, what the model returns and how to show it

> This is the agreed interface between the Data Science model and the AI Engineering service: 38 request fields, one response, and the rules for showing a risk on screen. Learning and research prototype, not a clinical decision tool.

**From** Ogheneughwe Godwin AKISE (AMD-2026-58859), Data Science track · **Model** `readmission-ds-v1.2-final` · **Updated** 30 December 2026

#### Outline
* **Part 1** Files in the contract
* **Part 2** How AI Engineering uses it
* **Part 3** Request (38 fields)
* **Part 4** Response
* **Part 5** Joint test status
* **Part 6** Display rules for the app
* **Part 7** Environment

## Part 1 • Files in the contract
`requirements-inference.txt` (Python 3.11 set), `outputs/final/model/readmission_pipeline.joblib`, `outputs/final/model/model_config.json`, `outputs/final/input_schema.json`, `outputs/final/sample_request.json`, `outputs/final/sample_response.json`, `src/predict.py`, `src/readmit_features.py`

## Part 2 • How AI Engineering uses it
```python
import sys; sys.path.insert(0, "src")
from predict import predict          # loads outputs/final/model once (READMISSION_MODEL_DIR can override)
result = predict(request_dict)       # returns the response below
```
A FastAPI route can wrap this directly: `POST /predict` passes the JSON body to `predict()`, returns 200 when `ok` is true and 422 with `errors` when it is false.

## Part 3 • Request (38 fields)
* **Required (13):** `time_in_hospital`, `num_lab_procedures`, `num_procedures`, `num_medications`, `number_outpatient`, `number_emergency`, `number_inpatient`, `number_diagnoses`, `age`, `admission_type_id`, `discharge_disposition_id`, `admission_source_id`, `diag_1`
* **Optional, with defaults (25):** the 21 medication fields (default `"No"`), `A1Cresult` (default `"None"`, meaning not tested), `medical_specialty`, `diag_2`, `diag_3` (default `"?"`, meaning unknown)
* **No longer used:** `max_glu_serum`, `diabetesMed` and `change` were removed by the team. If they are sent, they are ignored and do not change the score (tested).
* **Allowed values and numeric ranges** are in `input_schema.json`. IDs are integers. `age` is a band such as `"[70-80)"`.
* **Team rule for inputs (19 Dec 2026):** allowed categorical values are the values seen in the training patients; numeric ranges run from 0 to twice the training maximum (length of stay 1 to 14). Expired or hospice discharges (IDs 11, 13, 14, 19, 20, 21) get one clear error: "out of scope for this model".
* **Never send** `patient_nbr`, names, race, gender or any identifier. The model does not use them.

## Part 4 • Response
```json
{
  "ok": true,
  "probability_readmit_30d": 0.1044,
  "predicted_class": 0,
  "threshold": 0.16,
  "message": "Estimated risk is below the follow-up threshold.",
  "model_version": "readmission-ds-v1.2-final",
  "risk_percent": 10.4,
  "threshold_percent": 16.0,
  "display": {
    "headline": "Estimated 30-day readmission risk: 10.4%",
    "decision": "Below the follow-up threshold (16%).",
    "reference": "30-day readmission rate in the training data: 11.4%."
  },
  "display_text": "Estimated 30-day readmission risk: 10.4%. Below the follow-up threshold (16%). 30-day readmission rate in the training data: 11.4%.",
  "disclaimer": "Learning prototype only. This estimate describes statistical associations in historical data and is not a diagnosis, treatment recommendation or clinical instruction."
}
```
**Display fields (added 19 Dec 2026, additive):** `risk_percent`, `threshold_percent`, `display` and `display_text` are ready for the app to show. The fields that existed before are unchanged, so T1 to T7 still pass on them. Below the threshold, a risk that would round up to the threshold (for example 15.97%) is rounded down (15.9%), so the number and the decision never disagree. Above the threshold the decision line reads "At or above the follow-up threshold (16%): consider for follow-up." The reference rate (11.4%) is the training patients' 30-day readmission rate, stored as `reference_rate` in `model_config.json` (0.1139: 7,920 of 69,538 encounters). **Label change, 30 December 2026:** this package now shows "30-day readmission rate in the training data: 11.4%", because the figure comes from the training patients. The official team package and the app still show the earlier wording, "Average for all discharges: 11.4%", until they are updated. The number, the risk and the decision are the same in both.

A request can break more than one rule, and each problem gets its own message. Example: `{"ok": false, "errors": ["number_inpatient must be a number", "discharge_disposition_id is expired/hospice; out of scope for this model"]}`

## Part 5 • Joint test status
AI Engineering serves this contract through FastAPI and Streamlit. Tests T1 to T7 all pass (session on 19 December 2026; T3 and T4 rerun in Swagger on 22 December). See [HANDOFFS.md](HANDOFFS.md), Part 5.

## Part 6 • Display rules for the app
* Always show the disclaimer next to the result.
* Describe the result as "estimated risk", never as "will be readmitted".
* Show the risk as a percentage with one decimal (`risk_percent` or `display.headline`), never as "Class 0" or "Class 1", and always show the decision line next to it.
* **Never display `probability_readmit_30d`.** It is for machines and logs only. It is rounded to four decimals, so just below the threshold it can read 0.16 while the class is 0. `risk_percent` is rounded so that it never contradicts the decision. The model is calibrated to within about 1.5 percentage points, so more decimals suggest false precision.
* Factors shown to users must come only from the model's global importance (prior inpatient visits, discharge disposition, diagnosis group). Do not invent medical explanations.
* Read the threshold (0.16) from the response and never hard-code it.

## Part 7 • Environment
Python 3.11 with scikit-learn 1.9.1, XGBoost 3.2.0, pandas 3.1.2, numpy 2.4.6 and joblib 1.6.0 (`requirements-inference.txt`). The model was saved in exactly this set, so it loads without a refit.
