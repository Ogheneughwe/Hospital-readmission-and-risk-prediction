<p align="center"><img src="../assets/header.png" width="100%" alt="AMDOR Analytics, Intermediate Data Science Internship"></p>

# Step-by-step guide (Data Science track)

Hospital Readmission Risk Prediction

## 1. Colab setup (10 minutes)
1. Upload `notebooks/Hospital_Readmission_DS_Pipeline.ipynb` to Colab (File, then Upload notebook).
2. Choose Runtime, then Run all. When asked, upload `diabetic_data.csv`. The notebook creates `data/`, `src/` and `outputs/` itself.
3. The run takes about 3 minutes on the free CPU runtime. Check that you see "Leakage assert passed", "Fresh-process reload: same prediction" and "Reproducible with seed 42".
4. The last cell downloads `readmission_ds_outputs.zip`. Save it to Drive under AMDOR ANALYTICS > Amdor Internship > Hospital Readmission.
5. The model must be loaded with the same scikit-learn and XGBoost versions it was saved with. If AI Engineering runs a different version, re-run the notebook in their environment rather than copying the `.joblib`.
6. When Data Engineering publishes curated v1.0, replace `data/diabetic_data.csv`, re-run, and compare the row counts in section 3 with their data-quality report.

## 2. Daily plan and mentor updates
| Day | Your work | Hand-off | Update to post (3 lines: done, next, blockers) |
|---|---|---|---|
| **Mon: Align** | Confirm your component. Share the decision log (section 3.2) and the API contract draft. Agree seed, split, metrics and the cost ratio | Get the data dictionary from Data Engineering | "Profiled data, found 4 traps (None = not tested, expired/hospice, sorted-by-patient time order, payer drift). Proposed shared standards. Need agreement on exclusions." |
| **Tue: Build** | Run the baseline on v0.1. Fill `experiment_table.csv` in the shared format | Baseline model and contract to AI Engineering | "Baseline LR CV PR-AUC 0.213 against 0.114 no-skill. Contract sent to AI Eng." |
| **Wed: Integrate** | Re-run on curated v1.0. Compare candidates. Peer-review another DS intern's notebook | Reconcile counts with Data Analytics KPI checkpoints | "Candidates compared on the same split. Reviewed X's notebook (2 comments). Counts reconcile with DE v1.0." |
| **Thu: Test** | Joint decision on the final model, then run the locked test once. Freeze model and threshold (0.155) by midday. Test `predict.py` inside AI Engineering's API. Rehearse | Final model package by midday | "Joint decision made ([model]). Test scored once. End-to-end call works. Fixed Y." |
| **Fri: Demo** | Individual contribution round plus the DS section of the shared demo | Final evidence pack and work log | Submit the checklist below |

Every hand-off, its due date and a ready-to-send message are in [HANDOFFS.md](HANDOFFS.md).

## 3. Rubric map
| Assessment area | Where the evidence is |
|---|---|
| Individual technical contribution | Your owned section of the notebook, `EVIDENCE_PACK.md`, the completion check |
| Collaboration | `WORK_LOG.md` hand-off column, Wednesday peer review, the open decisions agreed |
| Integration | `API_CONTRACT.md`, `predict.py` working inside the app, counts reconciled with DE and DA |
| Documentation | README, MODEL_CARD, decision log, interpretations under every chart |
| Presentation | 2 to 3 DS slides, the 60 to 90 second script below, the live demo |

## 4. Wednesday peer-review checklist (use on a teammate's work)
- Is the split grouped by `patient_nbr`, with an assert?
- Was the test set used once, with the threshold chosen on CV only?
- Same seed and metrics as the track standard?
- Any feature computed from a patient's other rows (leakage)?
- Is "None" handled as "not tested", not as missing?
- Interpretations say "associated with", not "causes"?

## 5. Thursday integration test plan
1. AI Engineering calls `predict()` with `sample_request.json`. For my v1.1 model, expect probability 0.1046, class 0 and threshold 0.155. For Koffi's v1.0.0, use his reference results.
2. Send a request missing `diag_1`. Expect `ok: false` with a clear error.
3. Send `discharge_disposition_id = 11`. Expect it to be rejected as out of scope.
4. Send `number_inpatient = "abc"`. Expect a type error message.
5. Change the threshold in `model_config.json` and confirm the app reads it, not a hard-coded value.
6. Log any defects and fixes in `WORK_LOG.md`.

## 6. DS slides for the shared deck (outline)
1. **TARGET AND DATA.** <30 = 1 (11.4%). 99,343 encounters after exclusions. Team split by patient (70/15/15). *Takeaway: every number is on patients the model never saw.*
2. **MODELS AND EVALUATION.** Comparison table on shared validation (mine 0.683 / 0.245 against Koffi's 0.681 / 0.243), CIs, confusion matrix, then the test result once it is unlocked. *Takeaway: it ranks risk usefully but most flags are false alarms.*
3. **THRESHOLD, LIMITS AND NEXT STEPS.** The 5 : 1 cost curve, the first-admission blind spot, the age recall gap, the time check. *Takeaway: the threshold is a capacity decision for the hospital.*

## 7. Friday individual contribution script (about 75 seconds)
> "I'm Ogheneughwe, on the Data Science track. I owned **[component]**. My task was **[task statement]**.
> I built **[evidence: e.g. the candidate model comparison]**, which you can see in **[file / figure]**. It passed its check: **[completion check]**.
> One thing I'm proud of is spotting that the file is sorted by patient and that each patient's rows run in time order. If we had used features from a patient's other rows, we would have leaked the future. So we kept those out and added a time check: ROC-AUC holds at 0.683, 0.690 and 0.676 for early, middle and late patients.
> My challenge was that the model is modest. It catches about 39% of 30-day readmissions on validation at our 0.155 threshold, and it misses mostly first-time admissions. So we present it as a prioritisation aid, not a clinical tool.
> I handed **[model / contract]** to AI Engineering on **[day]**, and it's working in the app today."

## 8. Likely mentor questions
1. **Why not accuracy?** An "always no" model scores 88.8% and catches nobody. We use recall, precision, PR-AUC and ROC-AUC.
2. **How do you know there's no patient leakage?** Grouped split on `patient_nbr` with asserts, and the CV folds are also grouped.
3. **Why XGBoost rather than Logistic Regression?** It was best on CV PR-AUC (0.230 against 0.213) and LR fell outside one standard error. On validation it improves recall from 33.0% to 38.9% at 0.155. It is statistically tied with Koffi's model on the same patients.
4. **Why 0.155?** It is the team's agreed threshold and flags about 1 in 5 discharges. My cost rule at 5 : 1 gives 0.17, close to it, and 0.27 at 3 : 1 or 0.09 at 10 : 1, so the real choice depends on follow-up capacity.
5. **Why not SMOTE or class weights?** They distort probabilities. We kept probabilities honest (mean predicted 11.5% against observed 11.4%) and handled imbalance with the threshold.
6. **Why drop race and gender?** They are sensitive attributes, and gender added less than 0.001 ROC-AUC. We still report performance by race and gender to check for gaps.
7. **Why exclude expired or hospice patients?** Readmission is impossible or not the goal for them, so they would teach the model the wrong pattern.
8. **Does prior inpatient use cause readmission?** No. It is associated with it, likely because it reflects illness severity and care access.
9. **What would you do next?** Agree the threshold with users, test a first-encounter-only model, add proper dates if available, and monitor drift.
10. **Why a shared split?** With private splits only 59% of patients fell in the same set, so our test numbers were not comparable. On the same patients the DS models are tied.

## 9. Submission checklist
- [ ] Owned component filled in `EVIDENCE_PACK.md`
- [ ] `WORK_LOG.md` has entries for Monday to Friday
- [ ] Notebook re-run on curated v1.0 and Run all passes
- [ ] Numbers match across notebook, README, MODEL_CARD and slides
- [ ] Open decisions recorded as agreed (or noted as still open)
- [ ] API contract frozen and tested with AI Engineering
- [ ] Shared report section and DS slides submitted
- [ ] Repo zip and notebook uploaded
