<p align="center"><img src="../assets/header.png" width="100%" alt="AMDOR Analytics, Intermediate Data Science Internship"></p>

# API contract: Data Science → AI Engineering (v1.1, team setup)

Hospital Readmission Risk Prediction

**Status:** DS side for my v1.1 comparison model. Koffi's v1.0.0 is the team reference that AI Engineering has already checked; align the two contracts, then freeze the one for the model chosen at the joint decision.
**Files:** `requirements-inference.txt`, `outputs/input_schema.json`, `outputs/sample_request.json`, `outputs/sample_response.json`, `outputs/models/model_config.json`, `src/predict.py`

## How AI Engineering uses it
```python
import sys; sys.path.insert(0, "src")
from predict import predict          # loads the pipeline and config once
result = predict(request_dict)       # returns the response below
```
A FastAPI route can wrap this directly: `POST /predict` passes the JSON body to `predict()`, returns 200 when `ok` is true and 422 with `errors` when it is false.

## Request
* **Required (14):** `time_in_hospital`, `num_lab_procedures`, `num_procedures`, `num_medications`, `number_outpatient`, `number_emergency`, `number_inpatient`, `number_diagnoses`, `age`, `admission_type_id`, `discharge_disposition_id`, `admission_source_id`, `diag_1`, `diabetesMed`
* **Optional, with defaults (27):** the 21 medication fields (default `"No"`), `max_glu_serum` and `A1Cresult` (default `"None"`, meaning not tested), `change` (default `"No"`), `medical_specialty`, `diag_2`, `diag_3` (default `"?"`, meaning unknown)
* **Allowed values and numeric ranges** are in `input_schema.json`. IDs are integers. `age` is a band such as `"[70-80)"`.
* **Never send** `patient_nbr`, names, race, gender or any identifier. The model does not use them.

## Response
```json
{
  "ok": true,
  "probability_readmit_30d": 0.1046,
  "predicted_class": 0,
  "threshold": 0.155,
  "message": "Estimated risk is below the follow-up threshold.",
  "model_version": "readmission-ds-v1.1",
  "disclaimer": "Learning prototype only. This estimate describes statistical associations in historical data and is not a diagnosis, treatment recommendation or clinical instruction."
}
```
Error example: `{"ok": false, "errors": ["number_inpatient must be a number", "discharge_disposition_id is expired/hospice; out of scope for this model"]}`

## Display rules for the app
* Always show the disclaimer next to the result.
* Describe the result as "estimated risk", never as "will be readmitted".
* Factors shown to users must come only from the model's global importance (prior inpatient visits, discharge disposition, diagnosis group). Do not invent medical explanations.
* The threshold may change after the DS track agrees the cost ratio. Read it from the response and never hard-code it.

## Dates
* **Tuesday:** contract agreed, baseline Logistic Regression model (`baseline_logreg_pipeline.joblib`) available for mock wiring.
* **Thursday midday:** final model, preprocessing and threshold frozen.
