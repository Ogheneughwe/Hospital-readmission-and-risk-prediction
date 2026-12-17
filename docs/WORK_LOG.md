<img src="../assets/amdor_logo.png" width="160" alt="AMDOR Analytics">

# Work log: Ogheneughwe Godwin AKISE, Data Science track

**AMDOR Analytics** · Hospital Readmission Risk Prediction

Each day's entry is drafted from the brief's day plan. At the end of each day, change the status to **Done**, edit anything that went differently, and add names to the hand-offs.

| Day | Status | Work completed | Decisions made | Tools | Blockers | Hand-offs / collaboration |
|---|---|---|---|---|---|---|
| Pre-work (Thu 17 Dec) | Done | Profiled raw data. Built the full DS pipeline notebook. Pushed the repo to GitHub | Proposed: exclude expired or hospice discharges, drop payer_code and weight, race for fairness only, 5 : 1 cost ratio | Python, pandas, scikit-learn, XGBoost, Colab, Git | Curated data not yet published | Draft API contract ready for AI Engineering |
| Mon: Launch | Planned | Confirmed my modelling component, success criteria and dependencies. Shared the decision log with the DS track | Agreed the shared target (<30 = 1), patient-aware split, seed 42, metrics and modelling standards | Colab, pandas | Waiting for the data dictionary | Received the data dictionary and target mapping from Data Engineering. Started the API contract with AI Engineering |
| Tue: Build | Planned | Ran the baseline Logistic Regression on curated v0.1. Logged results in the shared experiment table | Kept the threshold choice on training CV only. Confirmed which fields go in the API contract | scikit-learn, pandas | v0.1 due at midday | Sent the input/output contract and baseline model to AI Engineering. Posted the first evidence to the track lead |
| Wed: Integrate | Planned | Re-ran on curated v1.0 and compared candidate models. Peer-reviewed another DS intern's notebook | Selected the model by CV PR-AUC (simplest within one standard error). Agreed the exclusions with Data Engineering | scikit-learn, XGBoost | Reconciling row counts with v1.0 | Reconciled counts with Data Analytics KPI checkpoints. Gave peer-review comments |
| Thu: Test | Planned | Froze the final model and threshold. Tested `predict.py` with the AI Engineering API. Logged defects and fixes | Froze threshold 0.16 (or the agreed value) and model version readmission-ds-v1.0 | joblib, Python, API test calls | Version match between my environment and the API | Final model, preprocessing and threshold to AI Engineering by midday. Joined the end-to-end rehearsal |
| Fri: Demo | Planned | Presented my component in the individual contribution round. Contributed DS slides to the shared demo | Final limitations and next steps agreed with the DS track | PowerPoint, GitHub | None expected | Final evidence pack and work log handed in to the track lead |

Hand-off details and ready-to-send messages are in [HANDOFFS.md](HANDOFFS.md).

## Open decisions to agree with the DS track
1. Exclude the 2,423 expired or hospice encounters? (needs Data Engineering too)
2. Drop `payer_code`, and keep `race` out of the model?
3. Cost ratio (5 : 1 proposed) and therefore the threshold (0.16)
4. Seed 42 and an 80/20 patient split as the shared standard?
5. Make the ICD-9 diagnosis grouping identical to the Data Analytics mapping
