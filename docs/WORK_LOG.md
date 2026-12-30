<p align="center"><img src="../assets/header.png" width="100%" alt="AMDOR Analytics, Intermediate Data Science Internship"></p>

**WORK LOG • DATA SCIENCE TRACK**

# Hospital Readmission Risk: Work Log
### What I did each day, what I decided and who I worked with

> A day-by-day record of my work on the project, with the decisions made, the tools used, the blockers and the hand-offs. Days marked Planned are still to be confirmed. Learning and research prototype, not a clinical decision tool.

**From** Ogheneughwe Godwin AKISE (AMD-2026-58859), Data Science track · **Model** `readmission-ds-v1.2-final` · **Updated** 30 December 2026

#### Outline
* **Part 1** Launch, build and integrate (to confirm)
* **Part 2** Final model and package
* **Part 3** Joint test and documentation
* **Part 4** Demo day (to confirm)
* **Part 5** Decisions agreed with the DS track (17 Dec)
* **Part 6** Still open

## Part 1 • Launch, build and integrate (to confirm)
These three days are drafted from the brief's day plan. Change each status to **Done** and edit anything that went differently.

### Monday: launch (Planned)

**Table 1 • Monday: launch**

| Heading | Detail |
|---|---|
| Work completed | Confirmed my modelling component, success criteria and dependencies. Shared the decision log with the DS track |
| Decisions made | Agreed the shared target (<30 = 1), patient-aware split, seed 42, metrics and modelling standards |
| Tools | Colab, pandas |
| Blockers | Waiting for the data dictionary |
| Hand-offs and collaboration | Received the data dictionary and target mapping from Data Engineering. Started the API contract with AI Engineering |

### Tuesday: build (Planned)

**Table 2 • Tuesday: build**

| Heading | Detail |
|---|---|
| Work completed | Ran the baseline Logistic Regression on curated v0.1. Logged results in the shared experiment table |
| Decisions made | Kept the threshold choice on training CV only. Confirmed which fields go in the API contract |
| Tools | scikit-learn, pandas |
| Blockers | v0.1 due at midday |
| Hand-offs and collaboration | Sent the input/output contract and baseline model to AI Engineering. Posted the first evidence to the track lead |

### Wednesday: integrate (Planned)

**Table 3 • Wednesday: integrate**

| Heading | Detail |
|---|---|
| Work completed | Re-ran on curated v1.0 and compared candidate models. Peer-reviewed another DS intern's notebook |
| Decisions made | Selected the model by CV PR-AUC (simplest within one standard error). Agreed the exclusions with Data Engineering |
| Tools | scikit-learn, XGBoost |
| Blockers | Reconciling row counts with v1.0 |
| Hand-offs and collaboration | Reconciled counts with Data Analytics KPI checkpoints. Gave peer-review comments |

## Part 2 • Final model and package
### Thursday 17 December (Done)

**Table 4 • Thursday 17 December**

| Heading | Detail |
|---|---|
| Work completed | Built the DS pipeline notebook and pushed the repo to GitHub. Reviewed Koffi's DS package: reproduced all his checks with his pinned versions and compared both models on the same validation patients (tied: ROC-AUC 0.684 vs 0.681). Sent my review and a follow-up on the 4 inputs (PDFs). Re-ran my pipeline in the team v1.1 setup and added my row to the comparison table (validation ROC-AUC 0.683, PR-AUC 0.245). Agreed Koffi's 3 rules for v1.1 and asked for his folds (PDF). Received the folds, verified them (identical to mine; his v1.0 scores reproduce) and scored my model on them: mean PR-AUC 0.230 (0.231 without the 4 inputs) against 0.220 for his v1.1, ahead on 5 of 5 folds. The track chose my model by the agreed rule. Final fit in the Python 3.11 set: threshold 0.16 set once on validation and written down before the test; test scored once, ROC-AUC 0.669 (0.654 to 0.684) and PR-AUC 0.227 (0.204 to 0.254), against 0.660 and 0.211 for Koffi's v1.0.0 on the same patients. Koffi checked the package: saved model passes on his Windows laptop, his independent build matches, threshold 0.16 agreed. Fixed the check mode on his advice: tolerance for cross-computer refits, and it no longer overwrites the delivered model |
| Decisions made | Agreed with Koffi: his split as team standard, 99,343 encounters, gender dropped, threshold 0.155, test locked until the joint decision, Koffi's v1.0.0 stays the reference. Diagnosis grouping goes to Data Analytics |
| Tools | Python, pandas, scikit-learn, XGBoost, Colab, Git, PDF |
| Blockers | Koffi's notebook and the names of the 4 inputs to drop not yet received |
| Hand-offs and collaboration | Received Koffi's shared split and reference results. Sent review to Koffi. Comparison row ready for the DS track |

### Friday 18 December, morning (Done)

**Table 5 • Friday 18 December, morning**

| Heading | Detail |
|---|---|
| Work completed | Fixed the check script on Koffi's Windows finding (refit threshold allowed one grid step, test metrics compared at the recorded 0.16) and re-tested. Reviewed Koffi's complete team package: hand-off model identical to my delivered file (same checksum); T1 to T7 and his hand-off checks pass in Python 3.11; report, textbook and deck carry the final numbers (0.669 / 0.227, threshold 0.16). Sent my review (PDF) |
| Decisions made | Proposed quoting my recorded 1,000-sample confidence intervals everywhere |
| Tools | Python 3.11, pdftotext, python-pptx, Git, PDF |
| Blockers | None |
| Hand-offs and collaboration | Received the team package from Koffi. Sent four small points: stale v1.0 hand-off note, label model 1.1's test score as computed before the decision, one set of CIs, Python version |

### Friday 18 December, midday (Done)

**Table 6 • Friday 18 December, midday**

| Heading | Detail |
|---|---|
| Work completed | Shared a view-only Drive folder of my readmission work with Koffi at his request (repo snapshot, executed notebook, final package). Koffi sent the final DS packages to AI Engineering, Data Analytics and Data Engineering for the DS track |
| Decisions made | Shared one dedicated folder only, view only |
| Tools | Google Drive |
| Blockers | The three packages were built before my review points; to check with Koffi |
| Hand-offs and collaboration | Sent to AI Engineering (T1 to T7 session requested), Data Analytics (diagnosis groups to confirm), Data Engineering (data formats to confirm) |

### Saturday 19 December, morning (Done)

**Table 7 • Saturday 19 December, morning**

| Heading | Detail |
|---|---|
| Work completed | AI Engineering now shows "Estimated 30-day readmission risk" instead of "Class 0". Added matching display fields to my predict.py (risk to one decimal, threshold, decision line, reference rate 11.4%, ready-made text), updated the contract and re-ran all checks |
| Decisions made | Additive change only: existing fields and T1 to T7 unchanged; one decimal to avoid false precision |
| Tools | Python 3.11, Git |
| Blockers | None |
| Hand-offs and collaboration | Reply drafted to AI Engineering; Koffi to add the same fields to the team package |

### Saturday 19 December, afternoon (Done)

**Table 8 • Saturday 19 December, afternoon**

| Heading | Detail |
|---|---|
| Work completed | Checked Koffi's updated official package (same model, same answers, 8 of 8 tests). Applied his repository review: rounding option B, one out-of-scope message, training-only API ranges, optional figure, Python 3.11 stated, data source and licence, v1.1 files marked superseded. Re-ran all checks |
| Decisions made | Chose option B: below the threshold, round the headline down |
| Tools | Python 3.11, Git, Google Drive |
| Blockers | None |
| Hand-offs and collaboration | Reply to Koffi with the changes to mirror |

### Saturday 19 December, display rule (Done)

**Table 9 • Saturday 19 December, display rule**

| Heading | Detail |
|---|---|
| Work completed | Koffi confirmed the official package now matches mine (option B mirrored, 8/8 tests on Windows, borderline D2 shows 15.9%). Added the contract rule never to display the raw probability field. Sent my reply to AI Engineering with screenshots |
| Decisions made | App shows `risk_percent`, never `probability_readmit_30d` |
| Tools | Git, PDF |
| Blockers | None |
| Hand-offs and collaboration | Both packages give one answer |

### Saturday 19 December, final package (Done)

**Table 10 • Saturday 19 December, final package**

| Heading | Detail |
|---|---|
| Work completed | Verified Koffi's final official package: same model, 8/8 tests, identical answers to mine on all 7 test inputs. Added his D2 rounding test to my repo and check script (all checks pass) |
| Decisions made | The official package is the version to serve |
| Tools | Python 3.11, Git |
| Blockers | None |
| Hand-offs and collaboration | Ready for the joint T1 to T7 session with AI Engineering |

## Part 3 • Joint test and documentation
### Saturday 19 December, joint test (Done)

**Table 11 • Saturday 19 December, joint test**

| Heading | Detail |
|---|---|
| Work completed | Checked the T1 to T7 screenshots from AI Engineering against the expected results: five passed at once; T4 and T5 needed a rerun. Reviewed the joint integration report and asked for evidence, credits and Intern IDs |
| Decisions made | A test counts as passed only with a real screenshot |
| Tools | Streamlit and Swagger screenshots, PDF |
| Blockers | None |
| Hand-offs and collaboration | Prepared the results note for AI Engineering and the hand-off notes for Data Engineering and Data Analytics |

### Tuesday 22 December (Done)

**Table 12 • Tuesday 22 December**

| Heading | Detail |
|---|---|
| Work completed | Reviewed Koffi's public repository and sent corrections (T4 evidence, input count, credits, licence). Added an MIT licence to my repository. Confirmed that the 11.4% reference is the training patients' rate (7,920 of 69,538). Corrected the input count in the documents from 37 to 40 model inputs (38 raw fields), checked against the delivered model file |
| Decisions made | Model and results unchanged; recorded result files keep their original labels |
| Tools | Python 3.11, Git |
| Blockers | None |
| Hand-offs and collaboration | Reviewed the AI Engineering documentation. Agree the wording of the 11.4% reference with Koffi |

### Wednesday 23 December (Done)

**Table 13 • Wednesday 23 December**

| Heading | Detail |
|---|---|
| Work completed | Checked the original T3, T4 and T5 evidence: all seven tests now pass with real screenshots. Checked the updated AI Engineering documentation |
| Decisions made | Signed off T1 to T7 for my part of Data Science |
| Tools | Swagger screenshots, Word |
| Blockers | Koffi's sign-off and the label wording |
| Hand-offs and collaboration | Prepared small wording fixes for AI Engineering |

### Tuesday 29 December (Done)

**Table 14 • Tuesday 29 December**

| Heading | Detail |
|---|---|
| Work completed | Prepared the AI Engineering documentation in the AMDOR format, with the wording fixes. Reviewed the contribution entry from Nkechika Julian Nnodiogu |
| Decisions made | Julian's comparison is listed as separate work, because it uses a different data split |
| Tools | Word, PDF |
| Blockers | Notebook for Julian's entry |
| Hand-offs and collaboration | Formatted document ready for the AI Engineering team to review |

### Wednesday 30 December (Done)

**Table 15 • Wednesday 30 December**

| Heading | Detail |
|---|---|
| Work completed | Updated all my project documents and the README to one AMDOR format. Wrote the technical report, the summary and the slides. Changed the 11.4% label in my package, re-ran the notebook (identical results) and all display checks (all pass) |
| Decisions made | Use the accurate label now in my package, and record that the official package and the app still show the old one |
| Tools | Word, PDF, PowerPoint, Git, Python 3.11 and 3.13 |
| Blockers | None |
| Hand-offs and collaboration | Repository and shared Drive folder updated |

## Part 4 • Demo day (to confirm)
### Demo day (Planned)

**Table 16 • Demo day**

| Heading | Detail |
|---|---|
| Work completed | Presented my component in the individual contribution round. Contributed DS slides to the shared demo |
| Decisions made | Final limitations and next steps agreed with the DS track |
| Tools | PowerPoint, GitHub |
| Blockers | None expected |
| Hand-offs and collaboration | Final evidence pack and work log handed in to the track lead |

## Part 5 • Decisions agreed with the DS track (17 Dec)
1. Shared split `split_assignment.csv` (70/15/15 by patient, seed 42) and 99,343 modelling encounters
2. Expired or hospice discharges excluded; `payer_code` dropped; `race` and `gender` not model inputs
3. Threshold: 0.155 for the v1.1 comparison; for the final model, set once on validation by the 5 : 1 cost rule, giving 0.16
4. Test set scored once, only after the joint decision
5. Koffi's v1.0.0 stayed the reference until the final model was chosen
6. Every choice by grouped CV on the training patients (shared folds), validation once for the threshold, test once at the end
7. The 4 inputs to drop: `max_glu_serum`, `n_drugs_changed`, `diabetesMed`, `change` (chosen by CV on train)
8. Threshold 0.16 confirmed by Koffi (0.15 is an equivalent operating point only if the coordinator asks for 1 in 5 for capacity)
9. Final model: mine (38 raw fields, 40 model inputs), chosen on the shared folds; threshold 0.16 by the 5 : 1 cost rule on validation; split of work: I do the final fit, Koffi packages and checks

## Part 6 • Still open
1. Koffi: sign-off on T1 to T7, and the new 11.4% label in the official package (then the app)
2. Data Analytics: confirm the diagnosis groups (Strack et al., 2014 if no preference) and the KPI counts
3. Data Engineering: confirm the counts and the data formats
4. AI Engineering: Intern IDs for two members, and Fanta's evidence
5. Watch points, now covered in the report: lower ROC-AUC for the latest patients (0.653) and a 7-point recall gap between women and men on test

Hand-off details and messages are in [HANDOFFS.md](HANDOFFS.md).
