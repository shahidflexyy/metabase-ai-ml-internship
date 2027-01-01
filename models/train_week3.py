import os, warnings, joblib, numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error, classification_report, roc_auc_score
from sklearn.preprocessing import StandardScaler
warnings.filterwarnings("ignore")
os.makedirs("models", exist_ok=True)
df = pd.read_csv("data/sample_dataset.csv")
num = df.select_dtypes(include=[np.number]).columns.tolist()
target = "net_revenue" if "net_revenue" in num else ("revenue" if "revenue" in num else num[-1])
feats = [c for c in num if c != target and "id" not in c.lower()]
X = df[feats].astype(float).fillna(df[feats].median())
y = df[target].astype(float).fillna(df[target].median())
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=42)
res = []
lr = LinearRegression().fit(X_tr, y_tr)
p_lr = lr.predict(X_te)
r2, mae, rmse = r2_score(y_te, p_lr), mean_absolute_error(y_te, p_lr), np.sqrt(mean_squared_error(y_te, p_lr))
pd.DataFrame({"actual": y_te.values, "predicted": np.round(p_lr, 4), "residual": np.round(y_te.values - p_lr, 4)}).to_csv("models/linear_predictions.csv", index=False)
res.append({"day": "Day 1", "model": "LinearRegression", "task": "regression", "r2_or_auc": round(r2, 4), "mae": round(mae, 4), "rmse": round(rmse, 4), "notes": target})
print(f"[Day 1] LR R2={r2:.4f} MAE={mae:.4f} RMSE={rmse:.4f}")
med = y.median(); yc = (y > med).astype(int)
Xtrc, Xtec, ytrc, ytec = train_test_split(X, yc, test_size=0.2, random_state=42, stratify=yc)
sc = StandardScaler()
lgr = LogisticRegression(class_weight="balanced", max_iter=1000, random_state=42).fit(sc.fit_transform(Xtrc), ytrc)
auc = roc_auc_score(ytec, lgr.predict_proba(sc.transform(Xtec))[:, 1])
sdf = df.copy(); sdf["is_high_value"] = yc; sdf["predicted_class"] = lgr.predict(sc.transform(X)); sdf["predicted_prob_high"] = np.round(lgr.predict_proba(sc.transform(X))[:, 1], 4)
sdf.to_csv("data/scored_records.csv", index=False)
res.append({"day": "Day 2", "model": "LogisticRegression", "task": "classification", "r2_or_auc": round(auc, 4), "mae": "", "rmse": "", "notes": f"{target}>{med:.2f}"})
print(f"[Day 2] LogReg AUC={auc:.4f}\n" + classification_report(ytec, lgr.predict(sc.transform(Xtec)), zero_division=0))
dt = DecisionTreeClassifier(max_depth=4, random_state=42, class_weight="balanced").fit(Xtrc, ytrc)
open("models/decision_tree_rules.txt", "w").write(export_text(dt, feature_names=feats))
pd.Series(dt.feature_importances_, index=feats).sort_values().plot(kind="barh", title="Feature Importances")
plt.tight_layout(); plt.savefig("models/feature_importances.png", dpi=150); plt.close()
dt_auc = roc_auc_score(ytec, dt.predict_proba(Xtec)[:, 1])
res.append({"day": "Day 3", "model": "DecisionTree", "task": "classification", "r2_or_auc": round(dt_auc, 4), "mae": "", "rmse": "", "notes": "max_depth=4"})
print(f"[Day 3] DT AUC={dt_auc:.4f}")
best_n, best_cv = max(((n, cross_val_score(RandomForestRegressor(n_estimators=n, random_state=42), X_tr, y_tr, cv=3, scoring="r2").mean()) for n in [50, 100, 200]), key=lambda x: x[1])
rf = RandomForestRegressor(n_estimators=best_n, random_state=42).fit(X_tr, y_tr)
p_rf = rf.predict(X_te)
rr2, rmae, rrmse = r2_score(y_te, p_rf), mean_absolute_error(y_te, p_rf), np.sqrt(mean_squared_error(y_te, p_rf))
joblib.dump(rf, "models/best_model.pkl")
res.append({"day": "Day 4", "model": f"RandomForest(n={best_n})", "task": "regression", "r2_or_auc": round(rr2, 4), "mae": round(rmae, 4), "rmse": round(rrmse, 4), "notes": f"cv_r2={best_cv:.4f}"})
pd.DataFrame(res).to_csv("models/results.csv", index=False)
print(f"[Day 4] RF(n={best_n}) CV_R2={best_cv:.4f} Test_R2={rr2:.4f} MAE={rmae:.4f} RMSE={rrmse:.4f}\nDone!")
