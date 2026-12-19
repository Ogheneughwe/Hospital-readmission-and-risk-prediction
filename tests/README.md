# Test inputs

`inputs/` holds the request files for the joint T1 to T7 session with AI Engineering, prepared by Koffi (Data Science track):
T1 happy path, T2 missing `diag_1`, T3 out-of-scope discharge (code 11), T4 wrong type, T5 required fields only, D1 a patient above the follow-up threshold, and D2 a patient just below it (rounding rule: 15.996% shows as 15.9%).

Run all integration and display checks (Python 3.11, `requirements-inference.txt`):

```bash
python scripts/check_display.py
```
