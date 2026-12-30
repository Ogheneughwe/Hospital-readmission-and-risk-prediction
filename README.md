<p align="center"><img src="assets/header.png" width="100%" alt="AMDOR Analytics, Intermediate Data Science Internship"></p>

**DATA SCIENCE TRACK • OGHENEUGHWE GODWIN AKISE**

# Hospital Readmission Risk Prediction
### Which patients should be followed up first after they leave hospital?

![Python](https://img.shields.io/badge/final%20model-Python%203.11-455F51)
![scikit-learn](https://img.shields.io/badge/scikit--learn-pipeline-63A537)
![XGBoost](https://img.shields.io/badge/XGBoost-chosen%20model-D9730F)
![Version](https://img.shields.io/badge/version-1.2%20final-63A537)
![Status](https://img.shields.io/badge/status-learning%20prototype-A6A6A6)
![License](https://img.shields.io/badge/licence-MIT-455F51)
![Joint test](https://img.shields.io/badge/joint%20test-T1%20to%20T7%20passed-63A537)

> **Prototype disclaimer.** This is a learning and research prototype. Its outputs describe statistical associations in historical data. It is **not** a clinical decision-making tool and must not be used for diagnosis, treatment or clinical instruction.

**From** Ogheneughwe Godwin AKISE (AMD-2026-58859), Data Science track · **Model** `readmission-ds-v1.2-final` · **Updated** 30 December 2026

#### Outline
[The Question](#part-1--the-question) &nbsp;•&nbsp; [Results at a Glance](#part-2--results-at-a-glance) &nbsp;•&nbsp; [What the Follow-Up Team Can Do With It](#part-3--what-the-follow-up-team-can-do-with-it) &nbsp;•&nbsp; [The Final Model](#part-4--the-final-model) &nbsp;•&nbsp; [Evidence in Charts](#part-5--evidence-in-charts) &nbsp;•&nbsp; [Method and Decisions](#part-6--method-and-decisions) &nbsp;•&nbsp; [Joint Test With AI Engineering](#part-7--joint-test-with-ai-engineering) &nbsp;•&nbsp; [Run It](#part-8--run-it) &nbsp;•&nbsp; [Limits](#part-9--limits) &nbsp;•&nbsp; [Documents and Repository](#part-10--documents-and-repository) &nbsp;•&nbsp; [Team, Licence and References](#part-11--team-licence-and-references)

## Part 1 • The Question
A hospital can't phone every patient after discharge. This project asks whether the information already on record at discharge can put patients in a sensible order for follow-up, by estimating the risk of a readmission **within 30 days**.

It uses `diabetic_data.csv`: 101,766 inpatient encounters from 71,518 patients with diabetes. The result is one saved model behind an API, which the AI Engineering track serves in a tested app.

Accuracy would mislead here. A model that always says "no readmission" is right 88.8% of the time and finds nobody, so the work is judged on ranking (ROC-AUC, PR-AUC), recall, precision and the cost of mistakes.

## Part 2 • Results at a Glance
**Table 1 • Key questions and answers**

| Question | Answer | Where to look |
|---|---|---|
| How common is the event? | 11.2% of all encounters, and 11.4% of the 99,343 used for modelling | Figure 01 |
| What is most strongly associated with it? | Earlier inpatient stays. The 30-day rate rises from 8.6% with none to 26.4% with three or more | Figures 03 and 08 |
| Which model was chosen? | My XGBoost pipeline. It led Koffi's v1.1 on all 5 shared training folds, under a rule fixed in advance | [Part 6](#part-6--method-and-decisions) |
| How good is it on new patients? | Test, scored once: ROC-AUC **0.669** (0.654 to 0.684) and PR-AUC **0.227** (0.204 to 0.254), against 0.114 for no skill | [Part 4](#part-4--the-final-model) |
| What does the 0.16 threshold mean in practice? | About 1 discharge in 6 is flagged. It catches 1 readmission in 3, and about 1 flag in 5 is right | Figures 09 and 10 |
| Are the probabilities usable? | Yes. Mean predicted risk is 11.2% against 11.4% observed | Figure 07 (validation) |
| Does the app use the model correctly? | Yes. T1 to T7 all pass, each with a screenshot | [Part 7](#part-7--joint-test-with-ai-engineering) |

## Part 3 • What the Follow-Up Team Can Do With It
1. **Rank, don't decide.** Use the score to choose who to call first. It isn't a reason to change anyone's care.
2. **Set the threshold by capacity.** 0.16 flags about 1 in 6. If the team can make more or fewer calls, change it in `model_config.json`, not in the code.
3. **Cover first-time admissions separately.** 66% of the missed readmissions had no earlier inpatient stay, so the score alone will overlook them.
4. **Watch the gaps.** Recall is 36.2% for women and 29.1% for men, and ROC-AUC is lower for the latest patients (0.653) than the earliest (0.682).
5. **Show the result plainly.** One decimal place, the decision line and the disclaimer. Never the raw probability or "Class 0/1".

## Part 4 • The Final Model
**Table 2 • Final test results**

| Test set (14,906 encounters, scored once) | Final model | 95% CI | Koffi v1.0.0, same patients |
|---|---|---|---|
| ROC-AUC | **0.669** | 0.654 to 0.684 | 0.660 |
| PR-AUC (base rate 0.114) | **0.227** | 0.204 to 0.254 | 0.211 |
| Recall | 33.1% at 0.16 | 30.2% to 35.9% | 36.5% at 0.155 |
| Precision | 22.1% at 0.16 | 20.2% to 23.9% | 20.5% at 0.155 |
| Share flagged | 17.1% (about 1 in 6) | 16.2% to 18.0% | 20.3% |

* **Inputs:** 38 raw fields, which the feature step turns into 40 model inputs (11 numeric, 29 categorical). No race or gender.
* **Threshold:** 0.16, the minimum cost at 5 : 1 on validation. It was saved before any test patient was loaded.
* **Test outcomes:** 562 of 1,699 readmissions caught, 1,137 missed, 1,985 extra follow-up calls. The cost is 7,670 units, against 8,495 for flagging nobody.
* **Environment:** fitted in the Python 3.11 library set that AI Engineering runs (`scripts/final_fit.py`).
* **Files:** `outputs/final/` holds the model, config, metrics, confidence intervals, fairness, time thirds, threshold record, schema and samples.

![Final test evaluation](outputs/figures/09_final_test_evaluation.png)

## Part 5 • Evidence in Charts
| | |
|---|---|
| ![](outputs/figures/01_target_distribution.png) | ![](outputs/figures/02_time_order_evidence.png) |
| ![](outputs/figures/03_rate_by_prior_inpatient.png) | ![](outputs/figures/04_comparison_validation.png) |
| ![](outputs/figures/05_threshold_tradeoff.png) | ![](outputs/figures/07_calibration.png) |
| ![](outputs/figures/06_validation_evaluation.png) | ![](outputs/figures/08_permutation_importance.png) |
| ![](outputs/figures/10_final_threshold.png) | ![](outputs/figures/11_shared_folds.png) |
| ![](outputs/figures/12_recall_by_group.png) | |

Figures 04 to 08 show version 1.1 on validation. Figures 09 to 12 show the final model and how it was chosen.

## Part 6 • Method and Decisions
```mermaid
flowchart LR
  A[diabetic_data.csv<br/>101,766 rows] --> B[Load with keep_default_na=False<br/>'?' = missing, 'None' = not tested]
  B --> C[Exclude expired/hospice 2,423<br/>99,343 rows]
  C --> D[Team shared split<br/>70 / 15 / 15 by patient, seed 42]
  D --> E[5-fold grouped CV on train<br/>LR · DT · RF · XGBoost]
  E --> F[Select: simplest within 1 SE<br/>of best CV PR-AUC]
  F --> G[Comparison table on validation<br/>team threshold 0.155]
  G --> H[Patient-bootstrap 95% CI<br/>time thirds · fairness · importance]
  H --> I[Saved pipeline + predict.py<br/>for AI Engineering]
  I --> J[Final fit in Python 3.11<br/>threshold 0.16 on validation, test once]
  J --> K[Joint test T1 to T7<br/>with AI Engineering]
```

### How the model was chosen
Under the team's version 1.1 rules, the choice between models is made by cross-validation on the training patients, and validation is kept for the threshold. Koffi shared the five training folds (`data/training_folds.csv`, 48,988 patients). They are identical to the folds in my notebook. His v1.0 scores reproduce exactly when his saved pipeline is refitted on them.

**Table 3 • Fold-by-fold comparison**

| Model (same 5 folds) | Mean ROC-AUC | Mean PR-AUC | Folds won vs Koffi v1.1 | Paired difference in PR-AUC |
|---|---|---|---|---|
| **Mine, minus Koffi's 4 inputs (38 raw fields, 40 model inputs)** | 0.670 | **0.231** | 5 of 5 | +0.011 (paired p = 0.003) |
| Mine v1.1 (41 raw fields, 44 model inputs) | 0.670 | 0.230 | 5 of 5 | +0.010 (paired p = 0.019) |
| Koffi v1.0 (24 inputs) | 0.668 | 0.220 | | |
| Koffi v1.1 (20 inputs) | 0.668 | 0.220 | | reference |
| My logistic baseline (41 raw fields, 44 model inputs) | 0.659 | 0.213 | | |

* **Under the agreed rule** (a difference larger than the 0.009 fold-to-fold spread is "clearly better"), my XGBoost is ahead by about 0.01 PR-AUC, roughly 5% in relative terms. The margin is small and only just above the line, so the choice was a joint decision by the DS track.
* **Caution:** both models' settings were tuned on these same folds, so both CV scores carry a little optimism. On validation the gap was smaller (+0.002).
* **Reproduce:** `python scripts/compare_on_shared_folds.py` (writes `outputs/cv_shared_folds.csv` and `outputs/model_decision_shared_folds.json`).

### Decisions and traps
**Table 4 • Traps in the data and what I decided**

| Trap | Decision |
|---|---|
| `"?"` is the missing marker | Treated as missing. Specialty and diagnosis get an explicit "Missing" group |
| `"None"` in `A1Cresult` and `max_glu_serum` means not tested | Kept as a real level. pandas would otherwise turn it into NaN |
| `examide`, `citoglipton` constant, `weight` 96.9% missing | Dropped |
| `payer_code` 39.6% missing, drifts with file order | Dropped (agreed) |
| `race` and `gender` are sensitive attributes | Not model inputs; used only for the fairness check (agreed) |
| Expired or hospice discharges (11, 13, 14, 19, 20, 21) | Excluded, 2,423 rows (agreed) |
| Repeat patients | Team split keeps every patient in one set, checked in the notebook |
| File sorted by patient, rows within a patient in time order | No feature uses a patient's other rows. Time check by patient-number thirds |
| 11.4% positive class | No re-weighting, so probabilities stay usable. The threshold handles imbalance |
| Diagnosis grouping | Strack et al. (2014) groups; final choice with Data Analytics (open) |

<details>
<summary><b>Earlier version 1.1: team setup and validation results</b></summary>

Agreed with the Data Science track in the peer review of 17 December 2026:
* the team's shared patient split (`data/split_assignment.csv`: 70% train, 15% validation, 15% test, seed 42), so every DS model is scored on the same patients
* 99,343 modelling encounters (only expired or hospice discharges excluded)
* gender and race are not model inputs, and are used only for fairness checks (41 raw fields)
* the team operating threshold of **0.155**
* models compared on **validation**. The test set stayed locked until the joint decision, then it was scored once.

**Comparison table (shared validation patients, 14,899 encounters)**

| Model | Owner | CV PR-AUC (train) | Validation ROC-AUC | Validation PR-AUC | Recall at 0.155 | Precision at 0.155 | Flagged |
|---|---|---|---|---|---|---|---|
| **XGBoost depth 5 (chosen)** | Ogheneughwe | 0.230 | **0.683** | **0.245** | 38.9% | 23.4% | 19.0% |
| Koffi v1.0.0 (team reference) | Koffi | n/a | 0.681 | 0.243 | 41.2% | 23.6% | 19.8% |
| XGBoost depth 3 | Ogheneughwe | 0.227 | 0.680 | 0.242 | 37.8% | 23.6% | 18.2% |
| Random Forest | Ogheneughwe | 0.218 | 0.678 | 0.237 | 34.5% | 24.5% | 16.0% |
| Logistic Regression (baseline) | Ogheneughwe | 0.213 | 0.672 | 0.226 | 33.0% | 24.7% | 15.2% |
| Decision Tree depth 8 | Ogheneughwe | 0.202 | 0.652 | 0.214 | 36.0% | 21.8% | 18.8% |
| No-skill (base rate) | | 0.114 | 0.500 | 0.114 | | | |

**Validation results**

| Metric | Value | 95% CI (patient bootstrap) |
|---|---|---|
| ROC-AUC | **0.683** | 0.667 to 0.699 |
| PR-AUC (base rate 0.114) | **0.245** | 0.217 to 0.272 |
| Recall at 0.155 | **38.9%** | 35.6% to 42.5% |
| Precision at 0.155 | **23.4%** | 21.2% to 25.5% |
| Share flagged | 19.0% (about 1 in 5) | 17.9% to 20.1% |

* **On validation it caught** 660 of 1,695 readmissions within 30 days. It missed 1,035 and made 2,164 extra follow-up calls.
* **Cost at an assumed 5 : 1 (missed : extra call):** 7,339 units for the model, against 8,475 for flagging nobody and 13,204 for calling everyone. My cost rule would pick 0.17, close to the team's 0.155.
* **Time check:** ROC-AUC 0.683, 0.690 and 0.676 for early, middle and late patients, so performance holds over time.
* **Calibration:** mean predicted risk 11.5% against an observed 11.4%. The largest gap across deciles is 1.2 points.
* **Strongest associations:** prior inpatient visits, discharge disposition and diagnosis codes. These are associations, not causes.
* **Test:** no test patient was scored in version 1.1.

</details>

## Part 7 • Joint Test With AI Engineering
The app and API were built by the AI Engineering track. The joint session was on 19 December 2026, and T3 and T4 were rerun in Swagger on 22 December.

**Table 5 • T1 to T7**

| Test | What it checks | Result |
|---|---|---|
| T1 | A normal patient | Pass: 10.4%, below the follow-up threshold |
| T2 | A missing field | Pass: refused, "missing field: diag_1" |
| T3 | An expired or hospice discharge | Pass: refused as out of scope |
| T4 | Text in a number field | Pass on rerun: refused, "number_inpatient must be a number" |
| T5 | Required fields only | Pass: 11.0%, below the follow-up threshold |
| T6 | Threshold read from the config | Pass: the decision changes with no code change |
| T7 | Disclaimer shown | Pass: next to the estimate |

Run the same checks yourself with `python scripts/check_display.py`. Details are in [docs/HANDOFFS.md](docs/HANDOFFS.md), Part 5.

## Part 8 • Run It
**Google Colab:** open `notebooks/Hospital_Readmission_DS_Pipeline.ipynb`, choose Runtime, then Run all, and upload `diabetic_data.csv` and `split_assignment.csv` when asked. The run takes about 3 minutes. The last cell downloads `readmission_ds_outputs.zip`.

**Environments:** the final model was fitted and must be served and checked in **Python 3.11 with `requirements-inference.txt`** (exact versions). `requirements.txt` gives minimum versions for exploring the notebook, which ran on Python 3.13. Other set-ups can refit with small floating-point differences.

**Locally:**
```bash
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute --inplace notebooks/Hospital_Readmission_DS_Pipeline.ipynb
python src/predict.py outputs/sample_request.json     # score one encounter with the saved model
```

**API checks:** `python scripts/check_display.py` runs T1 to T7 and the display checks on the final model (Python 3.11).

**Final model:** `python scripts/final_fit.py` in the Python 3.11 set (`pip install -r requirements-inference.txt`). The test is already scored once and locked. `--reproduce` checks the delivered model's checksum and refits into a separate folder, comparing within a small tolerance, so it works on Windows as well as Linux.

## Part 9 • Limits
* Discrimination is modest (test ROC-AUC 0.669). Most flags are false alarms, so the score supports prioritising follow-up, not deciding care.
* 66% of missed readmissions on the test set had no prior inpatient stay. First-time admissions are the model's blind spot.
* On validation, recall is higher for under-50s (57.3%) than for 50 to 69 (35.5%) and 70+ (34.3%). Asian, Hispanic, Other and Missing race groups are too small to judge.
* Validation was in view when the threshold was set, so its scores are slightly optimistic. The test set gives the final figure.
* The 5 : 1 cost ratio is an assumption. My cost rule moves the threshold from 0.27 (3 : 1) to 0.09 (10 : 1).
* There are no dates. Time order is inferred from file position and patient numbers.
* The data come from historical US hospitals (Strack et al., 2014), so results may not transfer.

## Part 10 • Documents and Repository
**Table 6 • Project documents**

| Document | Read online | PDF | Editable |
|---|---|---|---|
| **Technical report** | n/a | [PDF](report/Hospital_Readmission_Technical_Report.pdf) | [Word](report/Hospital_Readmission_Technical_Report.docx) |
| **Project summary** | n/a | [PDF](report/Hospital_Readmission_Project_Summary.pdf) | [Word](report/Hospital_Readmission_Project_Summary.docx) |
| **Slides, with speaker notes** | n/a | [PDF](presentation/Hospital_Readmission_Slides.pdf) | [PowerPoint](presentation/Hospital_Readmission_Slides.pptx) |
| Model card | [MODEL_CARD.md](MODEL_CARD.md) | [PDF](docs/pdf/Model_Card.pdf) | [Word](docs/word/Model_Card.docx) |
| API contract | [docs/API_CONTRACT.md](docs/API_CONTRACT.md) | [PDF](docs/pdf/API_Contract.pdf) | [Word](docs/word/API_Contract.docx) |
| Evidence pack | [docs/EVIDENCE_PACK.md](docs/EVIDENCE_PACK.md) | [PDF](docs/pdf/Evidence_Pack.pdf) | [Word](docs/word/Evidence_Pack.docx) |
| Hand-offs | [docs/HANDOFFS.md](docs/HANDOFFS.md) | [PDF](docs/pdf/Handoffs.pdf) | [Word](docs/word/Handoffs.docx) |
| Work log | [docs/WORK_LOG.md](docs/WORK_LOG.md) | [PDF](docs/pdf/Work_Log.pdf) | [Word](docs/word/Work_Log.docx) |
| Step-by-step guide | [docs/STEP_BY_STEP_GUIDE.md](docs/STEP_BY_STEP_GUIDE.md) | [PDF](docs/pdf/Step_by_Step_Guide.pdf) | [Word](docs/word/Step_by_Step_Guide.docx) |

### Repository structure
```
data/            diabetic_data.csv (raw); split_assignment.csv, training_folds.csv and koffi_cv_reference_scores.csv (team files, by Koffi)
scripts/         compare_on_shared_folds.py (fold-by-fold model comparison), final_fit.py (final fit, threshold, single test score),
                 check_display.py (T1 to T7 and display checks), report_figures.py (figures 10 to 12)
tests/inputs/    request files for the T1 to T7 session (by Koffi)
notebooks/       Hospital_Readmission_DS_Pipeline.ipynb  (executed, Run all ready)
src/             readmit_features.py (feature builder inside the saved model), predict.py (API helper)
outputs/         figures/, models/, metrics.json, comparison_table.csv, confidence_intervals.csv,
                 experiment_table.csv, cv_folds.csv, threshold_table.csv, fairness.csv,
                 permutation_importance.csv, time_order_check.csv, input_schema.json,
                 sample_request.json, sample_response.json
docs/            HANDOFFS.md, API_CONTRACT.md, WORK_LOG.md, EVIDENCE_PACK.md, STEP_BY_STEP_GUIDE.md
                 word/ and pdf/: the same documents and the model card in the AMDOR format
report/          technical report and project summary (Word and PDF)
presentation/    slides with speaker notes (PowerPoint and PDF)
assets/          header banner, logos and social preview
MODEL_CARD.md    requirements.txt    requirements-inference.txt (exact versions for the API)
```

### Version history
* **v1.2-final (17 Dec 2026):** chosen on the shared folds, 38 raw fields (40 model inputs), fitted in Python 3.11, threshold 0.16 on validation, test scored once (ROC-AUC 0.669, PR-AUC 0.227).
* **v1.1 (17 Dec 2026):** team shared split, gender removed, threshold 0.155, validation comparison table, test locked.
* **v1.0 (17 Dec 2026):** my own 80/20 patient split, 42 inputs including gender, threshold 0.16. On that private test set: ROC-AUC 0.671, PR-AUC 0.235. Superseded, because other DS interns were tested on different patients.

## Part 11 • Team, Licence and References
**Table 7 • Who did what**

| Who | Track | Part in the project |
|---|---|---|
| **Ogheneughwe Godwin AKISE** | Data Science | The final model: candidate models, feature step, XGBoost pipeline, final fit, threshold record, API contract and display fields |
| KOUAME Koffi Fidèle | Data Science | Shared split and folds, the model-choice rule, models 1.0 and 1.1, independent rebuild, official package |
| Nkechika Julian Nnodiogu | Data Science | Independent five-model comparison (entry received, notebook to be added) |
| Okezie Amuzienwa Njoku | AI Engineering | Designed and built the Streamlit app, the FastAPI service and the model connection |
| Fanta Conta | AI Engineering | Tested the model and API independently, compared the results with Okezie's, and reviewed the documentation |
| Oluchi Loveth Agbo | AI Engineering | Ran the joint tests, checked the T3 and T4 error messages in Swagger, and linked the two teams |

**Ogheneughwe Godwin AKISE**, Data Science intern, AMDOR Analytics (AMD-2026-58859)
[GitHub](https://github.com/Ogheneughwe) · [X](https://x.com/ogheneughwe) · [Technical report](report/Hospital_Readmission_Technical_Report.pdf) · [My evidence pack](docs/EVIDENCE_PACK.md) · [Hand-offs](docs/HANDOFFS.md)

### Data source
`data/diabetic_data.csv` is the **Diabetes 130-US Hospitals for Years 1999-2008** dataset from the UCI Machine Learning Repository (Clore, Cios, DeShazo & Strack, 2014, https://doi.org/10.24432/C5230J), shared under the **Creative Commons Attribution 4.0 (CC BY 4.0)** licence, which allows sharing and adaptation with credit. It is de-identified. `outputs/models/` holds the superseded v1.1 model; the model to serve is in `outputs/final/model/`.

### Licence
The code, notebook, documentation and model files in this repository are released under the [MIT licence](LICENSE), copyright © 2026 Ogheneughwe Godwin AKISE. The dataset (CC BY 4.0), the shared team files by Koffi (Data Science track) and the AMDOR Analytics branding keep their own terms, as listed in [LICENSE](LICENSE).

### References
Clore, J., Cios, K., DeShazo, J., & Strack, B. (2014). *Diabetes 130-US hospitals for years 1999-2008* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5230J

Strack, B., DeShazo, J. P., Gennings, C., Olmo, J. L., Ventura, S., Cios, K. J., & Clore, J. N. (2014). Impact of HbA1c measurement on hospital readmission rates: Analysis of 70,000 clinical database patient records. *BioMed Research International, 2014*, Article 781670. https://doi.org/10.1155/2014/781670
