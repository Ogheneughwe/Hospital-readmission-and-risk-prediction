"""Score my v1.1 pipeline on the DS track's shared training folds and compare it, fold by fold,
with Koffi's reference scores (decision rule agreed 17 Dec 2026). Run: python scripts/compare_on_shared_folds.py"""
import sys, json, numpy as np, pandas as pd
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
import readmit_features as rf
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler, FunctionTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.metrics import roc_auc_score, average_precision_score
from xgboost import XGBClassifier
DATA, SPLIT, FOLDS, REF, OUT = (str(ROOT / p) for p in ["data/diabetic_data.csv", "data/split_assignment.csv", "data/training_folds.csv", "data/koffi_cv_reference_scores.csv", "outputs"])
raw = pd.read_csv(DATA, keep_default_na=False, low_memory=False)
raw["target"] = (raw["readmitted"] == "<30").astype(int)
df = raw[~raw.discharge_disposition_id.isin(rf.EXCLUDED_DISCHARGE_IDS)].reset_index(drop=True)
df = df.merge(pd.read_csv(SPLIT), on="patient_nbr", how="left", validate="many_to_one")
tr = df[df.split == "train"].reset_index(drop=True)
folds = pd.read_csv(FOLDS)[["patient_nbr", "fold"]]
tr = tr.merge(folds, on="patient_nbr", how="left", validate="many_to_one")
assert tr.fold.notna().all() and len(tr) == 69_538
# Are Koffi's folds the same as my notebook's folds?
mine = np.zeros(len(tr), int)
for k, (_, b) in enumerate(StratifiedGroupKFold(5, shuffle=True, random_state=42).split(tr, tr.target, tr.patient_nbr)):
    mine[b] = k + 1
ct = pd.crosstab(mine, tr.fold)
same = int((ct.values.max(axis=1)).sum())
print(f"encounters in the same group as my notebook folds: {same:,} of {len(tr):,}")
DROP4_NUM, DROP4_CAT = ["n_meds_changed"], ["max_glu_serum", "diabetesMed", "change"]
def pipe(model, drop=False):
    num = [c for c in rf.NUM_OUT if not (drop and c in DROP4_NUM)]
    cat = [c for c in rf.CAT_OUT if not (drop and c in DROP4_CAT)]
    pre = ColumnTransformer([("num", Pipeline([("imp", SimpleImputer(strategy="median")), ("sc", StandardScaler())]), num),
                             ("cat", OneHotEncoder(handle_unknown="infrequent_if_exist", min_frequency=50, sparse_output=False), cat)])
    return Pipeline([("features", FunctionTransformer(rf.build_features)), ("pre", pre), ("model", model)])
xgb = lambda: XGBClassifier(n_estimators=400, learning_rate=0.05, max_depth=5, subsample=0.8, colsample_bytree=0.8,
                            tree_method="hist", n_jobs=-1, random_state=42, eval_metric="logloss")
variants = {"Ogheneughwe v1.1 (XGBoost, 41 inputs)": lambda: pipe(xgb()),
            "Ogheneughwe v1.1 minus 4 inputs (37 inputs)": lambda: pipe(xgb(), drop=True),
            "Ogheneughwe Logistic baseline (41 inputs)": lambda: pipe(LogisticRegression(C=1.0, max_iter=3000))}
X = tr[rf.MODEL_INPUTS]; y = tr.target.values; rows = []
for name, mk in variants.items():
    for k in range(1, 6):
        a, b = (tr.fold != k).values, (tr.fold == k).values
        p = mk().fit(X[a], y[a]).predict_proba(X[b])[:, 1]
        rows.append({"model": name, "fold": k, "roc_auc": roc_auc_score(y[b], p), "pr_auc": average_precision_score(y[b], p)})
    print(name, "done")
ref = pd.read_csv(REF)
ref["model"] = ref["model"].map({"v1.0 (24 inputs, ICD-9 chapters)": "Koffi v1.0 (XGBoost, 24 inputs)", "v1.1 (20 inputs, Strack groups)": "Koffi v1.1 (XGBoost, 20 inputs)"})
allr = pd.concat([pd.DataFrame(rows), ref], ignore_index=True)
allr.to_csv(f"{OUT}/cv_shared_folds.csv", index=False)
wide = allr.pivot(index="fold", columns="model", values="pr_auc")
summ = allr.groupby("model").agg(roc_auc=("roc_auc", "mean"), pr_auc=("pr_auc", "mean"), pr_auc_sd=("pr_auc", "std")).sort_values("pr_auc", ascending=False)
print(summ.round(4).to_string())
KV11 = "Koffi v1.1 (XGBoost, 20 inputs)"; RULE = 0.009  # fold-to-fold spread quoted in the agreed decision rule
from scipy import stats
res = {}
for m in [c for c in wide.columns if c.startswith("Ogheneughwe") and "Logistic" not in c]:
    d = wide[m] - wide[KV11]
    res[m] = {"mean_diff_pr_auc": round(float(d.mean()), 4), "sd_of_paired_diffs": round(float(d.std()), 4),
              "folds_won": int((d > 0).sum()), "per_fold_diff": [round(float(x), 4) for x in d],
              "paired_t": round(float(stats.ttest_1samp(d, 0).statistic), 2), "paired_p": round(float(stats.ttest_1samp(d, 0).pvalue), 4),
              "verdict_under_rule": "tie (|difference| < 0.009)" if abs(d.mean()) < RULE else ("better than Koffi v1.1" if d.mean() > 0 else "worse than Koffi v1.1")}
dec = {"rule_threshold": RULE, "fold_sd_pr_auc_koffi_v10": round(float(wide["Koffi v1.0 (XGBoost, 24 inputs)"].std()), 4), "fold_sd_pr_auc_koffi_v11": round(float(wide[KV11].std()), 4), "comparisons_vs_koffi_v11": res,
       "summary": summ.round(4).reset_index().to_dict("records")}
json.dump(dec, open(f"{OUT}/model_decision_shared_folds.json", "w"), indent=2)
print(json.dumps(res, indent=1))
print(wide.round(4).to_string())
