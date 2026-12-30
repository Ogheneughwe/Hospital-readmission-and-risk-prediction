<p align="center"><img src="../assets/header.png" width="100%" alt="AMDOR Analytics, Intermediate Data Science Internship"></p>

**GUIDE • DATA SCIENCE TRACK**

# Hospital Readmission Risk: Step-by-Step Guide
### How to run the work, present it and answer the mentors

> Everything needed to run the notebook, repeat the joint test, present my component and prepare for the mentors' questions. Learning and research prototype, not a clinical decision tool.

**From** Ogheneughwe Godwin AKISE (AMD-2026-58859), Data Science track · **Model** `readmission-ds-v1.2-final` · **Updated** 30 December 2026

#### Outline
* **Part 1** Colab setup (10 minutes)
* **Part 2** Daily plan and mentor updates
* **Part 3** Rubric map
* **Part 4** Wednesday peer-review checklist (use on a teammate's work)
* **Part 5** Integration test plan
* **Part 6** DS slides for the shared deck (outline)
* **Part 7** Friday individual contribution script (about 75 seconds)
* **Part 8** Likely mentor questions
* **Part 9** Submission checklist

## Part 1 • Colab setup (10 minutes)
1. Upload `notebooks/Hospital_Readmission_DS_Pipeline.ipynb` to Colab (File, then Upload notebook).
2. Choose Runtime, then Run all. When asked, upload `diabetic_data.csv` and `split_assignment.csv`. The notebook creates `data/`, `src/` and `outputs/` itself.
3. The run takes about 3 minutes on the free CPU runtime. Check that you see "Leakage assert passed", "Fresh-process reload: same prediction" and "Reproducible with seed 42".
4. The last cell downloads `readmission_ds_outputs.zip`. Save it to Drive under AMDOR ANALYTICS > Amdor Internship > Hospital Readmission.
5. The model must be loaded with the same scikit-learn and XGBoost versions it was saved with. If AI Engineering runs a different version, re-run the notebook in their environment rather than copying the `.joblib`.
6. When Data Engineering publishes curated v1.0, replace `data/diabetic_data.csv`, re-run, and compare the row counts in section 3 with their data-quality report.

## Part 2 • Daily plan and mentor updates

**Table 1 • Daily plan and mentor updates**

| Day | Your work | Hand-off | Update to post (3 lines: done, next, blockers) |
|---|---|---|---|
| **Mon: Align** | Confirm your component. Share the decision log (section 3.2) and the API contract draft. Agree seed, split, metrics and the cost ratio | Get the data dictionary from Data Engineering | "Profiled data, found 4 traps (None = not tested, expired/hospice, sorted-by-patient time order, payer drift). Proposed shared standards. Need agreement on exclusions." |
| **Tue: Build** | Run the baseline on v0.1. Fill `experiment_table.csv` in the shared format | Baseline model and contract to AI Engineering | "Baseline LR CV PR-AUC 0.213 against 0.114 no-skill. Contract sent to AI Eng." |
| **Wed: Integrate** | Re-run on curated v1.0. Compare candidates. Peer-review another DS intern's notebook | Reconcile counts with Data Analytics KPI checkpoints | "Candidates compared on the same split. Reviewed X's notebook (2 comments). Counts reconcile with DE v1.0." |
| **Thu: Test** | **Done 17 Dec:** final model chosen on the shared folds; final fit in the Python 3.11 set; threshold 0.16 set once on validation; test scored once. Koffi packages it and runs T1 to T7 with AI Engineering | Final model and threshold to Koffi and AI Engineering | "Final model chosen by the agreed rule (5 of 5 folds). Test, scored once: ROC-AUC 0.669, PR-AUC 0.227. Package with Koffi for T1 to T7." |
| **Fri: Demo** | Individual contribution round plus the DS section of the shared demo | Final evidence pack and work log | Submit the checklist below |

Every hand-off, its due date and a ready-to-send message are in [HANDOFFS.md](HANDOFFS.md). The joint test took place on Saturday 19 December, with two reruns on 22 December.

## Part 3 • Rubric map

**Table 2 • Rubric map**

| Assessment area | Where the evidence is |
|---|---|
| Individual technical contribution | Your owned section of the notebook, `EVIDENCE_PACK.md`, the completion check |
| Collaboration | `WORK_LOG.md` hand-off column, Wednesday peer review, the open decisions agreed |
| Integration | `API_CONTRACT.md`, `predict.py` working inside the app, counts reconciled with DE and DA |
| Documentation | README, MODEL_CARD, decision log, interpretations under every chart |
| Presentation | 2 to 3 DS slides, the 60 to 90 second script below, the live demo |

## Part 4 • Wednesday peer-review checklist (use on a teammate's work)
- Is the split grouped by `patient_nbr`, with an assert?
- Was the test set used once, with the threshold chosen on CV only?
- Same seed and metrics as the track standard?
- Any feature computed from a patient's other rows (leakage)?
- Is "None" handled as "not tested", not as missing?
- Interpretations say "associated with", not "causes"?

## Part 5 • Integration test plan
**Status: complete.** T1 to T7 all pass. The steps stay here so that anyone can repeat them.

1. AI Engineering calls `predict()` with `outputs/final/sample_request.json`. Expect probability 0.1044, class 0, threshold 0.16 and version `readmission-ds-v1.2-final`.
2. Send a request missing `diag_1`. Expect `ok: false` with a clear error.
3. Send `discharge_disposition_id = 11`. Expect it to be rejected as out of scope.
4. Send `number_inpatient = "abc"`. Expect a type error message.
5. Change the threshold in `model_config.json` and confirm the app reads it, not a hard-coded value.
6. Send the 13 required fields only. Expect 11.0% and "Below the follow-up threshold (16%)."
7. Check that the disclaimer shows next to the estimate.
8. Log any defects and fixes in `WORK_LOG.md`.

## Part 6 • DS slides for the shared deck (outline)
1. **TARGET AND DATA.** <30 = 1 (11.4%). 99,343 encounters after exclusions. Team split by patient (70/15/15). *Takeaway: every number is on patients the model never saw.*
2. **MODELS AND EVALUATION.** Fold-by-fold comparison on the shared training folds (mine 0.230 against Koffi's 0.220 PR-AUC, 5 of 5 folds), then the single test result: ROC-AUC 0.669 (0.654 to 0.684), PR-AUC 0.227 (0.204 to 0.254), confusion matrix. *Takeaway: chosen by a rule fixed in advance, tested once.*
3. **THRESHOLD, LIMITS AND NEXT STEPS.** Threshold 0.16 by the 5 : 1 cost rule (about 1 in 6 flagged), the first-admission blind spot, lower performance for the latest patients, the gender recall gap on test. *Takeaway: the threshold is a capacity decision for the hospital.*

## Part 7 • Friday individual contribution script (about 75 seconds)
> "I'm Ogheneughwe, on the Data Science track. I owned the **candidate models**. My task was to train and compare models on the same patient split, so the track could choose one fairly.
>
> I built the **experiment table and the fold-by-fold comparison**, which you can see in **figure 04 and `outputs/cv_shared_folds.csv`**. It passed its check: every model used the same split, folds and metrics, and mine led on all five folds.
>
> One thing I'm proud of is spotting that the file is sorted by patient and that each patient's rows run in time order. If we had used features from a patient's other rows, we would have leaked the future. So we kept those out and added a time check: ROC-AUC holds at 0.683, 0.690 and 0.676 for early, middle and late patients.
>
> My challenge was that the model is modest. On the test set, scored once, it catches about a third of 30-day readmissions at the 0.16 threshold, and it misses mostly first-time admissions. So we present it as a prioritisation aid, not a clinical tool.
>
> I handed the **final model and API contract** to AI Engineering, and all seven joint tests pass in the app."

## Part 8 • Likely mentor questions
1. **Why not accuracy?** An "always no" model scores 88.8% and catches nobody. We use recall, precision, PR-AUC and ROC-AUC.
2. **How do you know there's no patient leakage?** Grouped split on `patient_nbr` with asserts, and the CV folds are also grouped.
3. **Why XGBoost rather than Logistic Regression?** It was best on CV PR-AUC (0.230 against 0.213) and LR fell outside one standard error. On validation it improves recall from 33.0% to 38.9% at 0.155. Against Koffi's v1.1 it was ahead on all 5 shared folds, by a small margin.
4. **Why 0.16?** It is the value that minimises cost at 5 : 1 (a missed readmission counts five times an extra call) on validation, fixed as a rule before the fit and written down before the test was loaded. It flags about 1 in 6 discharges. The real choice depends on follow-up capacity.
5. **Why not SMOTE or class weights?** They distort probabilities. We kept probabilities honest (mean predicted 11.5% against observed 11.4%) and handled imbalance with the threshold.
6. **Why drop race and gender?** They are sensitive attributes, and gender added less than 0.001 ROC-AUC. We still report performance by race and gender to check for gaps.
7. **Why exclude expired or hospice patients?** Readmission is impossible or not the goal for them, so they would teach the model the wrong pattern.
8. **Does prior inpatient use cause readmission?** No. It is associated with it, likely because it reflects illness severity and care access.
9. **What would you do next?** Agree the threshold with users, test a first-encounter-only model, add proper dates if available, and monitor drift.
10. **Why a shared split?** With private splits only 59% of patients fell in the same set, so our test numbers were not comparable. On the same patients and folds the comparison is fair.
11. **How was the final model chosen?** By a rule fixed in advance with Koffi: compare on the same five training folds, and if the gap exceeds the fold-to-fold spread (about 0.009 PR-AUC), keep the better model. Mine was ahead by 0.011 on 5 of 5 folds. Validation was used once (threshold), test once (final score).
12. **Why is test lower than validation?** Validation was in view when choosing the threshold, and the test patients are new. Test ROC-AUC 0.669 sits inside the range seen in cross-validation (0.670), so there is no sign of overfitting.
13. **Is the app really using your model?** Yes. The service checks the model file's checksum when it starts, and T1 to T7 return the expected answers. T6 also shows that the threshold comes from the config file.

## Part 9 • Submission checklist
- [x] Owned component filled in `EVIDENCE_PACK.md`
- [ ] `WORK_LOG.md` has entries for Monday to Friday
- [ ] Notebook re-run on curated v1.0 and Run all passes
- [x] Numbers match across README, MODEL_CARD and the documents
- [x] Numbers match in the slides and the report
- [x] Open decisions recorded as agreed (or noted as still open)
- [x] API contract frozen and tested with AI Engineering
- [x] Report, summary and slides written (`report/`, `presentation/`)
- [ ] Report and slides submitted
- [x] Repo zip and notebook shared in Drive (refreshed 30 December)
