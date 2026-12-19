# Test inputs

`inputs/` holds the request files for the joint T1 to T7 session with AI Engineering, prepared by Koffi (Data Science track):
T1 happy path, T2 missing `diag_1`, T3 out-of-scope discharge (code 11), T4 wrong type, T5 required fields only, and D1 a patient above the follow-up threshold.

Run all integration and display checks (Python 3.11, `requirements-inference.txt`):

```bash
python scripts/check_display.py
```
