# Work log: Ogheneughwe Godwin AKISE, Programme 03, Data Science track

Update this at the end of each day. Keep each entry short: what you did, what you decided, the tools you used, blockers and hand-offs.

| Day | Work completed | Decisions made | Tools | Blockers | Hand-offs / collaboration |
|---|---|---|---|---|---|
| Pre-work (Thu 17 Dec) | Profiled raw data. Built the full DS pipeline notebook (baseline, 3 candidates, threshold, test, time-ordered check, fairness, packaging) | Proposed: exclude expired or hospice; drop payer_code and weight; race for fairness only; 5 : 1 cost ratio | Python, pandas, scikit-learn, XGBoost, Colab | Curated data not yet published | Draft API contract ready for AI Engineering |
| Mon | | | | | |
| Tue | | | | | |
| Wed | | | | | |
| Thu | | | | | |
| Fri | | | | | |

## Open decisions to agree with the DS track
1. Exclude the 2,423 expired or hospice encounters? (needs Data Engineering too)
2. Drop `payer_code`, and keep `race` out of the model?
3. Cost ratio (5 : 1 proposed) and therefore the threshold (0.16)
4. Seed 42 and an 80/20 patient split as the shared standard?
5. Make the ICD-9 diagnosis grouping identical to the Data Analytics A7 mapping
