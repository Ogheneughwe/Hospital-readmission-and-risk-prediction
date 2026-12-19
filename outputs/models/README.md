# Superseded: version 1.1 model

The files in this folder (`readmission_pipeline.joblib`, `baseline_logreg_pipeline.joblib`, `model_config.json`, threshold 0.155) are the **v1.1 comparison model**, kept so the notebook's v1.1 results can be reproduced.

**Do not serve them.** The team's final model is in `outputs/final/model/` (`readmission-ds-v1.2-final`, threshold 0.16, SHA-256 e0d92478a2f11223be368fd74a9f2503e3b3f0ae25e1e360ae895bf366ece942). `src/predict.py` loads the final model by default.
