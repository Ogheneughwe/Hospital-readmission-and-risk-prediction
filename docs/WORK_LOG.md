<p align="center"><img src="../assets/header.png" width="100%" alt="AMDOR Analytics, Intermediate Data Science Internship"></p>

# Work log: Ogheneughwe Godwin AKISE, Data Science track

Hospital Readmission Risk Prediction

Rows marked **Planned** are drafted from the brief's day plan. At the end of each day, change the status to **Done**, edit anything that went differently, and add names to the hand-offs.

| Day | Status | Work completed | Decisions made | Tools | Blockers | Hand-offs / collaboration |
|---|---|---|---|---|---|---|
| Mon: Launch | Planned | Confirmed my modelling component, success criteria and dependencies. Shared the decision log with the DS track | Agreed the shared target (<30 = 1), patient-aware split, seed 42, metrics and modelling standards | Colab, pandas | Waiting for the data dictionary | Received the data dictionary and target mapping from Data Engineering. Started the API contract with AI Engineering |
| Tue: Build | Planned | Ran the baseline Logistic Regression on curated v0.1. Logged results in the shared experiment table | Kept the threshold choice on training CV only. Confirmed which fields go in the API contract | scikit-learn, pandas | v0.1 due at midday | Sent the input/output contract and baseline model to AI Engineering. Posted the first evidence to the track lead |
| Wed: Integrate | Planned | Re-ran on curated v1.0 and compared candidate models. Peer-reviewed another DS intern's notebook | Selected the model by CV PR-AUC (simplest within one standard error). Agreed the exclusions with Data Engineering | scikit-learn, XGBoost | Reconciling row counts with v1.0 | Reconciled counts with Data Analytics KPI checkpoints. Gave peer-review comments |
| Thu 17 Dec | Done | Built the DS pipeline notebook and pushed the repo to GitHub. Reviewed Koffi's DS package: reproduced all his checks with his pinned versions and compared both models on the same validation patients (tied: ROC-AUC 0.684 vs 0.681). Sent my review and a follow-up on the 4 inputs (PDFs). Re-ran my pipeline in the team v1.1 setup and added my row to the comparison table (validation ROC-AUC 0.683, PR-AUC 0.245). Agreed Koffi's 3 rules for v1.1 and asked for his folds (PDF). Received the folds, verified them (identical to mine; his v1.0 scores reproduce) and scored my model on them: mean PR-AUC 0.230 (0.231 without the 4 inputs) against 0.220 for his v1.1, ahead on 5 of 5 folds. The track chose my model by the agreed rule. Final fit in the Python 3.11 set: threshold 0.16 set once on validation and written down before the test; test scored once, ROC-AUC 0.669 (0.654 to 0.684) and PR-AUC 0.227 (0.204 to 0.254), against 0.660 and 0.211 for Koffi's v1.0.0 on the same patients. Koffi checked the package: saved model passes on his Windows laptop, his independent build matches, threshold 0.16 agreed. Fixed the check mode on his advice: tolerance for cross-computer refits, and it no longer overwrites the delivered model | Agreed with Koffi: his split as team standard, 99,343 encounters, gender dropped, threshold 0.155, test locked until the joint decision, Koffi's v1.0.0 stays the reference. Diagnosis grouping goes to Data Analytics | Python, pandas, scikit-learn, XGBoost, Colab, Git, PDF | Koffi's notebook and the names of the 4 inputs to drop not yet received | Received Koffi's shared split and reference results. Sent review to Koffi. Comparison row ready for the DS track |
| Fri 18 Dec (morning) | Done | Fixed the check script on Koffi's Windows finding (refit threshold allowed one grid step, test metrics compared at the recorded 0.16) and re-tested. Reviewed Koffi's complete team package: hand-off model identical to my delivered file (same checksum); T1 to T7 and his hand-off checks pass in Python 3.11; report, textbook and deck carry the final numbers (0.669 / 0.227, threshold 0.16). Sent my review (PDF) | Proposed quoting my recorded 1,000-sample confidence intervals everywhere | Python 3.11, pdftotext, python-pptx, Git, PDF | None | Received the team package from Koffi. Sent four small points: stale v1.0 hand-off note, label model 1.1's test score as computed before the decision, one set of CIs, Python version |
| Fri 18 Dec (midday) | Done | Shared a view-only Drive folder of my readmission work with Koffi at his request (repo snapshot, executed notebook, final package). Koffi sent the final DS packages to AI Engineering, Data Analytics and Data Engineering for the DS track | Shared one dedicated folder only, view only | Google Drive | The three packages were built before my review points; to check with Koffi | Sent to AI Engineering (T1 to T7 session requested), Data Analytics (diagnosis groups to confirm), Data Engineering (data formats to confirm) |
| Sat 19 Dec | Done | AI Engineering now shows "Estimated 30-day readmission risk" instead of "Class 0". Added matching display fields to my predict.py (risk to one decimal, threshold, decision line, reference rate 11.4%, ready-made text), updated the contract and re-ran all checks | Additive change only: existing fields and T1 to T7 unchanged; one decimal to avoid false precision | Python 3.11, Git | None | Reply drafted to AI Engineering; Koffi to add the same fields to the team package |
| Sat 19 Dec (afternoon) | Done | Checked Koffi's updated official package (same model, same answers, 8 of 8 tests). Applied his repository review: rounding option B, one out-of-scope message, training-only API ranges, optional figure, Python 3.11 stated, data source and licence, v1.1 files marked superseded. Re-ran all checks | Chose option B: below the threshold, round the headline down | Python 3.11, Git, Google Drive | None | Reply to Koffi with the changes to mirror |
| Fri: Demo | Planned | Presented my component in the individual contribution round. Contributed DS slides to the shared demo | Final limitations and next steps agreed with the DS track | PowerPoint, GitHub | None expected | Final evidence pack and work log handed in to the track lead |

Hand-off details and ready-to-send messages are in [HANDOFFS.md](HANDOFFS.md).

## Decisions agreed with the DS track (17 Dec)
1. Shared split `split_assignment.csv` (70/15/15 by patient, seed 42) and 99,343 modelling encounters
2. Expired or hospice discharges excluded; `payer_code` dropped; `race` and `gender` not model inputs
3. Threshold: 0.155 for the v1.1 comparison; for the final model, set once on validation by the 5 : 1 cost rule, giving 0.16
4. Test set scored once, only after the joint decision
5. Koffi's v1.0.0 stays the reference until v1.1 is checked
6. Every choice by grouped CV on the training patients (shared folds), validation once for the threshold, test once at the end
7. The 4 inputs to drop: `max_glu_serum`, `n_drugs_changed`, `diabetesMed`, `change` (chosen by CV on train)
8. Threshold 0.16 confirmed by Koffi (0.15 is an equivalent operating point only if the coordinator asks for 1 in 5 for capacity)
9. Final model: mine (37-input version), chosen on the shared folds; threshold 0.16 by the 5 : 1 cost rule on validation; split of work: I do the final fit, Koffi packages and checks

## Still open
0. Koffi to apply the four review points (hand-off note, model 1.1 test wording, one set of CIs, Python version), and confirm whether the packages sent to the other tracks need a v1.2.1 update
00. Replies awaited: AI Engineering (T1 to T7 session), Data Analytics (diagnosis groups), Data Engineering (data formats)
1. Diagnosis grouping: Data Analytics to choose (Strack et al., 2014 if no preference)
2. Koffi builds the package and runs T1 to T7 with AI Engineering (numbers already confirmed)
3. Library versions: final model fitted in the Python 3.11 set; confirmed loading on Koffi's Windows laptop; AI Engineering to confirm in the service
4. Watch points to report: lower ROC-AUC for the latest patients (0.653) and a 7-point recall gap between women and men on test
