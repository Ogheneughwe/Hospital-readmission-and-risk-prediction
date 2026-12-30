"""Charts for the report and slides, drawn only from recorded result files (no model is run, no test patient is scored).

Run: python scripts/report_figures.py
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
FIG = ROOT / "outputs/figures"
GREEN, ORANGE, DARK, GREY = "#63A537", "#D9730F", "#455F51", "#A6A6A6"
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": False,
                     "axes.titleweight": "bold", "axes.titlesize": 12})

# 10. threshold: cost and trade-off for the final model (validation)
t = pd.read_csv(ROOT / "outputs/final/threshold_table_validation.csv")
t = t[t.threshold <= 0.40]
best = t.loc[t.cost_5to1.idxmin()]
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
ax[0].plot(t.threshold, t.cost_5to1, color=GREEN, lw=2.2)
ax[0].axvline(best.threshold, color=ORANGE, lw=1.6, ls="--")
ax[0].annotate(f"lowest cost: {best.threshold:.2f}\n({best.cost_5to1:,.0f} units)", (best.threshold, best.cost_5to1),
               xytext=(0.2, 9500), color=ORANGE, fontweight="bold")
ax[0].set(title="Cost of mistakes at 5 : 1", xlabel="Threshold", ylabel="Cost units (validation)")
for c, col, lab, ls in [("recall", ORANGE, "Recall", "-"), ("precision", DARK, "Precision", "-"), ("flag_rate", GREY, "Share flagged", "--")]:
    ax[1].plot(t.threshold, t[c], color=col, lw=2.2, ls=ls, label=lab)
ax[1].axvline(best.threshold, color=ORANGE, lw=1.6, ls="--")
ax[1].set(title="What each threshold gives", xlabel="Threshold", ylabel="Share")
ax[1].legend(frameon=False)
fig.tight_layout(); fig.savefig(FIG / "10_final_threshold.png", dpi=150); plt.close(fig)

# 11. fold-by-fold comparison on the shared training folds
c = pd.read_csv(ROOT / "outputs/cv_shared_folds.csv")
mine = c[c.model.str.contains("minus 4 inputs")].set_index("fold").pr_auc
koffi = c[c.model.str.contains("Koffi v1.1")].set_index("fold").pr_auc
assert len(mine) == len(koffi) == 5
fig, ax = plt.subplots(figsize=(8, 4))
x = range(5); w = 0.38
b1 = ax.bar([i - w / 2 for i in x], mine, w, color=ORANGE, label=f"Final model design (mean {mine.mean():.3f})")
b2 = ax.bar([i + w / 2 for i in x], koffi, w, color=GREY, label=f"Koffi v1.1 (mean {koffi.mean():.3f})")
for b in (b1, b2):
    ax.bar_label(b, fmt="%.3f", padding=2, fontsize=9)
ax.set_xticks(list(x), [f"Fold {i}" for i in mine.index]); ax.set_ylim(0, 0.31)
ax.set(title="PR-AUC on the five shared training folds", ylabel="PR-AUC"); ax.legend(frameon=False, loc="upper right", ncol=2)
fig.tight_layout(); fig.savefig(FIG / "11_shared_folds.png", dpi=150); plt.close(fig)

# 12. recall by group, final model on the test set (only groups large enough to judge)
f = pd.read_csv(ROOT / "outputs/final/test_fairness.csv")
f = f[f.reliable].iloc[::-1]
fig, ax = plt.subplots(figsize=(8, 3.9))
b = ax.barh([{"AfricanAmerican": "African American", "<50": "Under 50", "50-69": "50 to 69", "70+": "70 and over"}.get(g, g) for g in f.group], f.recall, color=[{"gender": ORANGE, "race": GREEN, "age": DARK}[a] for a in f.attribute])
ax.bar_label(b, labels=[f"{v:.1%}" for v in f.recall], label_type="center", color="white", fontweight="bold")
ax.axvline(0.3308, color=GREY, ls="--", lw=1.4); ax.text(0.334, -0.62, "all patients 33.1%", color="#666666", fontsize=9)
ax.set(title="Recall by group at the 0.16 threshold (test)", xlabel="Share of 30-day readmissions caught"); ax.set_xlim(0, 0.46)
fig.tight_layout(); fig.savefig(FIG / "12_recall_by_group.png", dpi=150); plt.close(fig)
print("Saved 10_final_threshold.png, 11_shared_folds.png, 12_recall_by_group.png")
print(koffi.round(4).tolist(), mine.round(4).tolist())
