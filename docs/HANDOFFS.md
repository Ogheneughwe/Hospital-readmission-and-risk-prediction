<p align="center"><img src="../assets/header.png" width="100%" alt="AMDOR Analytics, Intermediate Data Science Internship"></p>

**HAND-OFFS • DATA SCIENCE TRACK**

# Hospital Readmission Risk: Data Science Hand-offs
### What was sent, what was received and what is still open

> One place to track every hand-off the brief asks of the Data Science track, with the counts to reconcile, the joint test results and the messages sent. Learning and research prototype, not a clinical decision tool.

**From** Ogheneughwe Godwin AKISE (AMD-2026-58859), Data Science track · **Model** `readmission-ds-v1.2-final` · **Updated** 30 December 2026

#### Outline
* **Part 1** Team position
* **Part 2** Hand-offs I send
* **Part 3** Hand-offs I receive
* **Part 4** Count checkpoints for reconciliation (raw `diabetic_data.csv`)
* **Part 5** Integration tests (final model, with AI Engineering)
* **Part 6** Ready-to-send messages
* **Part 7** Still open

## Part 1 • Team position
* **17 December:** the track chose my XGBoost model (38 raw fields, 40 model inputs) by the rule fixed in advance. I did the final fit, set the threshold once on validation (0.16) and scored the test once (ROC-AUC 0.669, PR-AUC 0.227). Koffi rebuilt the model independently and it matches.
* **19 December:** Koffi's official package and my reference copy give identical answers on all seven test inputs. The joint session with AI Engineering took place.
* **22 December:** T3 and T4 were rerun in Swagger, so all seven tests now have real evidence.
* **30 December:** the remaining items are listed in Part 7.

## Part 2 • Hand-offs I send

**Table 1 • Hand-offs sent**

| # | Hand-off | To | Due (brief) | Files | Status | How the receiver checks it |
|---|---|---|---|---|---|---|
| S1 | Input/output contract (DS side) | AI Engineering, Koffi | Mon to Tue | `docs/API_CONTRACT.md`, `outputs/final/input_schema.json`, `outputs/final/sample_request.json`, `outputs/final/sample_response.json` | **Ready (final)**: 13 required and 25 optional fields | Sample request returns probability 0.1044, class 0, threshold 0.16 |
| S2 | Baseline model | AI Engineering | Tue | `outputs/models/baseline_logreg_pipeline.joblib`, `src/readmit_features.py` | **Ready (v1.1)**, for mock wiring only | Loads with the pinned versions and scores the sample request |
| S3 | Final model, preprocessing and threshold | Koffi (packages it), then AI Engineering | Thu midday | `outputs/final/model/readmission_pipeline.joblib`, `outputs/final/model/model_config.json`, `src/`, `requirements-inference.txt` | **Checked by Koffi (17 Dec)**: saved model gives 0.1044 on his laptop; his independent build matches (max difference 0.00000003); threshold 0.16 agreed | **Passed**: T1 to T7 in the AI Engineering app (Part 5) |
| S4 | Shared modelling standards | DS track | Mon | Decision log (notebook section 3.2) | **Agreed 17 Dec** (peer review) | All DS interns use the same split, inputs, metrics and threshold |
| S5 | Comparison table row | DS track | Tue to Wed | `outputs/comparison_table.csv`, `outputs/experiment_table.csv`, `outputs/cv_folds.csv` | **Ready (v1.1)**, shared split | Same patients, metrics and threshold as Koffi's reference row |
| S6 | Count checkpoints | Data Analytics, Data Engineering | Tue to Wed | Part 4 below | **Ready** | Counts match their KPI checkpoints and the data-quality report |
| S7 | Daily task update | Track lead | Daily | Template 5.6 in Part 6 | Send each day | Posted by end of day |
| S8 | DS section of the shared report and deck | Coordinator | Thu to Fri | `report/` (technical report and summary, Word and PDF), `presentation/` (14 slides with notes) | **Ready 30 Dec** | Target, features, model approach, evaluation and limitations covered |
| S9 | Final evidence pack and work log | Track lead | Fri | `docs/EVIDENCE_PACK.md`, `docs/WORK_LOG.md` | **Evidence pack ready.** Work log: Monday to Wednesday and the demo day still to confirm | Owned component and all five days completed |
| S10 | Peer review of Koffi's package | Koffi (DS track) | Wed | `Reply_to_Koffi.pdf`, `Reply_to_Koffi_Inputs.pdf`, `Reply_to_Koffi_Folds.pdf` | **Sent 17 Dec** | Koffi agreed all points, redid the input choice on CV, adopted the 3 rules and sent the folds |
| S11 | My scores on the shared folds | Koffi (DS track) | Thu | `outputs/cv_shared_folds.csv`, `outputs/model_decision_shared_folds.json` | **Ready** | Two new columns for his Table 2, same folds, paired by fold |
| S12 | Final fit results for independent check | Koffi (DS track) | Thu | `outputs/final/`, `scripts/final_fit.py` | **Done**: reproduces exactly on Linux; within 0.0006 PR-AUC on Windows. Check mode now uses a tolerance and never overwrites the delivered model (his suggestion) | Koffi runs `final_fit.py --reproduce` on any computer |
| S13 | Watch points for the report and decks | Koffi (DS track) | Fri | `MODEL_CARD.md` (fairness, time thirds, limitations) | **Agreed**: Koffi adds the time thirds, the gender recall gap and first-time admissions | In the shared report and decks |
| S14 | Review of the team final work, and the one-grid-step fix to the check script | Koffi (DS track) | Fri | `Reply_to_Koffi_Final_Review.pdf`, `scripts/final_fit.py` | **Sent 18 Dec** | Koffi updates the old hand-off note, the model 1.1 test wording, the CIs (1,000 samples) and the Python version |
| S15 | Final DS packages to the other tracks (sent by Koffi for the DS track) | AI Engineering, Data Analytics, Data Engineering | Fri | `AMDOR_DS_for_AI_Engineering_Final.zip`, `AMDOR_DS_for_Data_Analytics_Final.zip`, `AMDOR_DS_for_Data_Engineering_Final.zip` (Drive, 18 Dec, 11:26 to 11:50) | **Sent 18 Dec**. Built before my review (12:12): check they carry the 4 review points and the one-grid-step script fix | AI Engineering: T1 to T7 session. Data Analytics: confirm the diagnosis groups. Data Engineering: confirm the data formats |
| S16 | Data Science reference copy for all tracks | AI Engineering, Data Analytics, Data Engineering | Fri | Drive folder "Hospital Readmission Risk Prediction" (anyone with the link can view): README_FIRST.txt, repo snapshot, executed notebook, final package | **Ready 18 Dec** (link set; message drafted) | README_FIRST says Koffi's package stays the official hand-off; same model file (SHA-256 e0d92478…) |
| S17 | Display fields in the API response (AI Engineering request, 19 Dec) | AI Engineering, Koffi | Sat | `src/predict.py`, `docs/API_CONTRACT.md`, `outputs/final/sample_response.json` | **Ready 19 Dec**: `risk_percent` (one decimal), `threshold_percent`, `display` and `display_text`; existing fields unchanged | App shows "Estimated 30-day readmission risk: 10.4%" with the decision line and disclaimer; Koffi adds the same fields to the team package |
| S18 | Tidy-ups from Koffi's repository review, and the rounding decision | Koffi, AI Engineering | Sat | `src/predict.py`, `scripts/final_fit.py`, `outputs/final/model/model_config.json`, README, data and models notes | **Done 19 Dec**: option B (round down below the threshold); one out-of-scope message; API ranges from training patients only; figure optional without matplotlib; Python 3.11 stated; data source and CC BY 4.0 licence; v1.1 files marked superseded | **Confirmed by Koffi 19 Dec:** the official package mirrors option B; 8/8 tests pass on Windows; borderline patient D2 shows 15.9% "Below the follow-up threshold (16%)". App to display `risk_percent`, never the raw probability |
| S19 | Review of the joint integration report | Koffi, AI Engineering | Sat | `Reply_on_Joint_Integration_Report.pdf` | **Prepared 19 Dec** | Report names every member with an Intern ID and has a real screenshot for each test |
| S20 | Source of the 11.4% reference, and a clearer label | AI Engineering, Koffi | Tue 22 Dec | `outputs/final/model/model_config.json` (`reference_rate`) | **Source confirmed**: training patients, 7,920 of 69,538. New label in my package since 30 Dec; the official package and the app still show the old wording | Same label in both packages, the app and the documents |
| S21 | Repository review: input count, credits and licence | Koffi (DS track) | Tue 22 Dec | Email, 22 Dec | **Sent**; Koffi is reviewing it | 38 raw fields and 40 model inputs everywhere |

## Part 3 • Hand-offs I receive

**Table 2 • Hand-offs received**

| # | Hand-off | From | Due (brief) | What I need from it | What I do with it | Status |
|---|---|---|---|---|---|---|
| R1 | Data dictionary and target mapping | Data Engineering | Mon | Confirm `<30` = 1, `"?"` = missing, `"None"` = not tested | Check it against `src/readmit_features.py` | Waiting |
| R2 | Interim curated dataset v0.1 | Data Engineering | Tue midday | Same 49 columns plus binary target. Keep `patient_nbr` | Run the baseline on it | Waiting |
| R3 | Final curated dataset v1.0 | Data Engineering | Wed midday | Model-ready data, `patient_nbr` as grouping key only | Replace `data/diabetic_data.csv`, re-run, reconcile counts | Waiting |
| R4 | Data-quality report | Data Engineering | Wed | Missing-field decisions and exclusions | Align the decision log | Waiting |
| R5 | Diagnosis and length-of-stay mappings, KPI checkpoints (confirmation of the DS diagnosis groups requested 18 Dec) | Data Analytics | Mon to Wed | Their diagnosis grouping and count checkpoints | Use their grouping (Strack if no preference). Reconcile counts | Waiting |
| R6 | API contract response, integration template, chosen library versions; T1 to T7 session (requested 18 Dec) | AI Engineering | Tue to Thu | Field names, route and the library set for the service | Final model fitted in their Python 3.11 set | **Done**: contract implemented, T1 to T7 run on 19 Dec, T3 and T4 rerun on 22 Dec |
| R7 | Shared split and reference results | Koffi (DS track) | Wed | `split_assignment.csv`, reference results, verification script | Adopted in v1.1 | **Received 17 Dec** |
| R8 | The 4 inputs to drop and how they were chosen | Koffi (DS track) | Thu | Names and method | Checked: chosen by grouped CV on train (`max_glu_serum`, `n_drugs_changed`, `diabetesMed`, `change`; −0.0008 PR-AUC together) | **Received 17 Dec** |
| R9 | Shared training folds and reference CV scores | Koffi (DS track) | Thu | `training_folds.csv`, `cv_reference_scores.csv`, check script | Verified (all checks pass, identical to my folds, his v1.0 reproduces). My model scored on them: `outputs/cv_shared_folds.csv` | **Received 17 Dec** |
| R10 | Complete team final work (notebook, package, report, decks, team notes) | Koffi (DS track) | Fri | `AMDOR_Readmission_Team_Final.zip`, `DS_handoff_v1.2_final.zip` | Reviewed: model identical to my delivered file; T1 to T7 and hand-off checks pass in Python 3.11; final numbers consistent | **Received and reviewed 18 Dec** |
| R11 | Final official package, validated on Windows, and the seven test inputs | Koffi (DS track) | Sat | `DS_handoff_v1.2_final_Last.zip`, `T1_T7_test_inputs_Last.zip` | Checked in Python 3.11: same model file, 8/8 tests, identical answers to my package on all 7 inputs. Added D2 to my checks | **Received and verified 19 Dec** |
| R12 | T1 to T7 evidence and the AI Engineering team documentation | AI Engineering | Sat to Wed | Screenshots for all seven tests; team documentation (v2, 23 Dec) | Checked every screenshot and signed off T1 to T7. Prepared a copy in the AMDOR format for the team to review | **Received; T1 to T7 signed off by me** |
| R13 | Independent five-model comparison | Nkechika Julian Nnodiogu (DS track) | n/a | Contribution entry (29 Dec) and the notebook behind it | Add to the joint report as separate work once the notebook is checked | **Entry received; notebook awaited** |

## Part 4 • Count checkpoints for reconciliation (raw `diabetic_data.csv`)

**Table 3 • Counts from the raw file**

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

## Part 5 • Integration tests (final model, with AI Engineering)

**Table 4 • T1 to T7: expected and actual results**

| Test | Input | Expected result (final model) | Result |
|---|---|---|---|
| T1 Happy path | `outputs/final/sample_request.json` | Probability 0.1044, class 0, threshold 0.16; screen shows 10.4% and "Below the follow-up threshold (16%)." | **Pass**, 19 Dec |
| T2 Missing required field | Remove `diag_1` | 422, "missing field: diag_1" | **Pass**, 19 Dec |
| T3 Out of scope | `discharge_disposition_id = 11` | 422, "expired/hospice; out of scope for this model" | **Pass**: hidden in the app on 19 Dec, refused by the API on 22 Dec |
| T4 Wrong type | `number_inpatient = "abc"` | 422, "number_inpatient must be a number" | **Pass** on rerun, 22 Dec. The first attempt was invalid JSON (no quotes), not a model fault |
| T5 Optional fields | Required fields only (13) | 11.0%, "Below the follow-up threshold (16%)." | **Pass**: result captured after the first screenshot |
| T6 Threshold read from config | Threshold 0.05 in `model_config.json` | Same patient shows "At or above the follow-up threshold (5%)" with no code change | **Pass**, 19 Dec |
| T7 Disclaimer shown | Any result | Disclaimer visible next to the estimate | **Pass**, 19 Dec |

**Sign-off:** Data Science, Ogheneughwe Godwin AKISE: T1 to T7 signed off. KOUAME Koffi Fidèle: awaited.

Record any defect and its fix in `WORK_LOG.md`.

## Part 6 • Ready-to-send messages
Each message is addressed to the receiving track. In the daily update template (5.6), fill in the square brackets before sending.

### 5.1 To AI Engineering: contract alignment (v1.1, superseded by 5.2)
> Hi AI Engineering team, I understand you have already checked Koffi's v1.0.0, which stays the AMDOR Data Science reference. For the joint decision I have a comparison model (v1.1) on the same shared split. Its contract has 14 required fields and 27 optional ones with defaults, and no gender or race. The response returns probability, predicted class, threshold (0.155), a message, the model version and a disclaimer. Details are in `docs/API_CONTRACT.md`. Which library versions will the service use? We will refit and re-verify under them.

### 5.2 To Koffi and AI Engineering: final model (superseded by 5.7)
> Hi Koffi and AI Engineering team, the Data Science track's final readmission model is `readmission-ds-v1.2-final`: XGBoost with 38 raw inputs inside one pipeline, fitted once in the Python 3.11 set you run (scikit-learn 1.9.1, XGBoost 3.2.0). The threshold, 0.16, was set once on validation and is stored in `model_config.json`, so please read it from there and never hard-code it. The test set was scored once: ROC-AUC 0.669 (95% CI 0.654 to 0.684) and PR-AUC 0.227 (0.204 to 0.254). The sample request should return probability 0.1044. Test calls T1 to T7 are in `docs/HANDOFFS.md`.

### 5.3 To Data Engineering (superseded by 5.8)
> Hi Data Engineering team, for the AMDOR curated dataset, could v0.1 and v1.0 please: (1) keep `patient_nbr` as a grouping key, (2) keep `"None"` in `A1Cresult` and `max_glu_serum` as a value meaning "not tested" rather than converting it to missing, and (3) flag expired or hospice discharges (IDs 11, 13, 14, 19, 20, 21, 2,423 rows), which the DS track has agreed to exclude? Our counts for reconciliation are in `docs/HANDOFFS.md` Part 4 (99,343 modelling encounters).

### 5.4 To Data Analytics (superseded by 5.9)
> Hi Data Analytics team, the Data Science track tested two diagnosis groupings (ICD-9 chapters and the Strack et al., 2014 groups). They score the same, so we would like you to choose the one that fits your dashboards. If you have no preference, we will use Strack (Circulatory, Respiratory, Digestive, Diabetes, Injury, Musculoskeletal, Genitourinary, Neoplasms, Other, Missing). Our count checkpoints are in Part 4. Let me know if any of yours differ.

### 5.5 To the DS track: comparison table (v1.1, superseded by the final result)
> Hi team, my v1.1 row is in the AMDOR comparison table on the shared split. On the 14,899 validation encounters, XGBoost (depth 5, 41 inputs, no gender) scores ROC-AUC 0.683 and PR-AUC 0.245, against 0.681 and 0.243 for Koffi's v1.0.0. At 0.155 it flags 19.0% with recall 38.9%. Time thirds: 0.683, 0.690 and 0.676. Test is still locked. Files: `outputs/comparison_table.csv`.

### 5.6 Daily update to track lead (template)
> **[Day] update, Ogheneughwe (Data Science)**
> Done: [one line]
> Next: [one line]
> Blockers: [none / what and who can help]
> Hand-offs: [sent / received today]

### 5.7 To AI Engineering (copy Koffi): final package and T1 to T7 session (19 Dec, completed)
> Final model `readmission-ds-v1.2-final` (SHA-256 e0d92478…). Serve Koffi's official package; it and my reference copy give identical answers on all seven test inputs (T1 to T5, D1, D2). Show `risk_percent` or the headline to one decimal place; never the raw probability or "Class 0/1"; keep the decision line and disclaimer; read the threshold and reference rate from `model_config.json`. Request: a joint T1 to T7 session.

### 5.8 To Data Engineering: final exclusions and counts to confirm (19 Dec)
> The final model uses the raw `diabetic_data.csv` with the exclusions and counts in Part 4. Request: confirm your curated v1.0 gives the same counts, keeps `patient_nbr` as a grouping key and keeps `"None"` as "not tested".

### 5.9 To Data Analytics: final numbers for dashboards and counts to confirm (19 Dec)
> Final test results, the Strack et al. (2014) diagnosis groups, and the display rules for any risk figure. Request: confirm your KPI counts match Part 4.

### 5.10 To the track lead and coordinator: Data Science status (19 Dec)
> DS model final and validated; packages identical; outstanding: T1 to T7 session and the Data Engineering and Data Analytics count confirmations.

### 5.11 To the track lead and coordinator: Data Science status (30 Dec)
> The final model is delivered and T1 to T7 all pass in the app, with a screenshot for each test. Still open: Koffi's sign-off, the new 11.4% label in the official package and the app, the count confirmations from Data Engineering and Data Analytics, and two AI Engineering Intern IDs. My technical report, summary and slides are ready.

## Part 7 • Still open

**Table 5 • What is still open**

| Item | Owner | What is needed |
|---|---|---|
| Sign-off on T1 to T7, and the 11.4% label in the official package | Koffi | The sign-off, and the same wording as my package: "30-day readmission rate in the training data: 11.4%" |
| 11.4% label in the app | AI Engineering | Update with the official package |
| Count confirmation (R1 to R4) | Data Engineering | Confirm the counts in Part 4 and the handling rules in message 5.3 |
| Count confirmation and diagnosis groups (R5) | Data Analytics | Confirm the KPI counts and the Strack groups |
| Intern IDs and Fanta's evidence | AI Engineering | Complete the contribution table in the team documentation |
| Notebook for the five-model comparison (R13) | Nkechika Julian Nnodiogu | Share the notebook with its outputs |
