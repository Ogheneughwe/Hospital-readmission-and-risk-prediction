"""Integration and display checks for the readmission API response (run in Python 3.11).

    python scripts/check_display.py            exit code 0 = all checks passed

Checks T1 to T7 of the API contract plus the display fields (one decimal, decision line, above-threshold case).
Test inputs in tests/inputs/ were prepared by Koffi (Data Science track) for the joint T1 to T7 session."""
import copy, json, platform, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "src"))
import predict as P
REQ = json.loads((ROOT / "outputs/final/sample_request.json").read_text())
RESP = json.loads((ROOT / "outputs/final/sample_response.json").read_text())
T = ROOT / "tests/inputs"; ok = True
def test(name, cond, detail=""):
    global ok; ok &= bool(cond); print(("PASS " if cond else "FAIL ") + name + (f"  ({detail})" if detail else ""))
print(f"Python {platform.python_version()} | model {P.CONFIG['model_version']} | threshold {P.CONFIG['threshold']}")
r = P.predict(REQ); test("T1 happy path", r == RESP, f"p={r['probability_readmit_30d']}, class {r['predicted_class']}")
r = P.predict({k: v for k, v in REQ.items() if k != "diag_1"}); test("T2 missing required field", not r["ok"], r.get("errors", [""])[0])
r = P.predict(json.loads((T / "T3_out_of_scope_disposition_11.json").read_text())); test("T3 out of scope", not r["ok"] and len(r["errors"]) == 1, r["errors"][0])
r = P.predict({**REQ, "number_inpatient": "abc"}); test("T4 wrong type", not r["ok"], r["errors"][0])
req_only = json.loads((ROOT / "outputs/final/input_schema.json").read_text())["required"]
r = P.predict({k: REQ[k] for k in req_only}); test("T5 required fields only", r["ok"], f"{r['risk_percent']}%")
cfg = copy.deepcopy(P.CONFIG); cfg["threshold"] = 0.05; P.CONFIG = cfg
r = P.predict(REQ); test("T6 threshold from config", r["threshold"] == 0.05 and r["predicted_class"] == 1, r["display"]["decision"])
P.CONFIG = json.loads((P.MODEL_DIR / "model_config.json").read_text())
test("T7 disclaimer returned", bool(P.predict(REQ)["disclaimer"]))
r = P.predict(REQ); test("Display: one decimal + decision", r["display_text"].startswith("Estimated 30-day readmission risk: 10.4%. Below"), r["display_text"][:60] + "...")
r = P.predict(json.loads((T / "D1_above_threshold_display.json").read_text())); test("Display: above threshold (D1)", r["predicted_class"] == 1, f"{r['risk_percent']}% {r['display']['decision']}")
r = P.predict(json.loads((T / "D2_near_threshold_rounding.json").read_text()))
test("Display: rounding below threshold (D2)", r["predicted_class"] == 0 and r["risk_percent"] < r["threshold_percent"],
     f"{r['risk_percent']}% {r['display']['decision']}")
print("ALL CHECKS PASSED" if ok else "SOME CHECKS FAILED")
sys.exit(0 if ok else 1)
