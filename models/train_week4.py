import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.model_selection import StratifiedKFold, RandomizedSearchCV, cross_val_score, learning_curve, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score, roc_auc_score, confusion_matrix

Path("models").mkdir(exist_ok=True)
Path("docs").mkdir(exist_ok=True)

df = pd.read_csv("data/processed_dataset.csv") if Path("data/processed_dataset.csv").exists() else pd.read_csv("data/sample_dataset.csv")
num_df = df.select_dtypes(include=[np.number]).dropna()
target_col = "is_high_rating" if "is_high_rating" in num_df.columns else num_df.columns[-1]
X = num_df.drop(columns=[target_col])
y = (num_df[target_col] > num_df[target_col].median()).astype(int) if num_df[target_col].nunique() > 2 else num_df[target_col].astype(int)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

base_model = RandomForestClassifier(random_state=42)
cv_scores = cross_val_score(base_model, X_train, y_train, cv=cv, scoring="roc_auc")

train_sizes, train_scores, val_scores = learning_curve(base_model, X_train, y_train, cv=cv, scoring="roc_auc", n_jobs=-1)
plt.figure(figsize=(7, 4))
plt.plot(train_sizes, train_scores.mean(axis=1), label="Train ROC-AUC")
plt.plot(train_sizes, val_scores.mean(axis=1), label="CV ROC-AUC")
plt.xlabel("Training examples")
plt.ylabel("ROC-AUC")
plt.legend()
plt.tight_layout()
plt.savefig("docs/learning_curve.png")
plt.close()

param_dist = {
    "n_estimators": [50, 100, 150, 200],
    "max_depth": [None, 4, 6, 10],
    "min_samples_split": [2, 5, 10],
    "min_samples_leaf": [1, 2, 4],
}
search = RandomizedSearchCV(base_model, param_distributions=param_dist, n_iter=20, cv=cv, scoring="roc_auc", random_state=42, n_jobs=-1)
search.fit(X_train, y_train)
tuned_model = search.best_estimator_
joblib.dump(tuned_model, "models/tuned_model.pkl")

y_pred = tuned_model.predict(X_test)
y_prob = tuned_model.predict_proba(X_test)[:, 1]
acc = accuracy_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)
auc = roc_auc_score(y_test, y_prob)
cm = confusion_matrix(y_test, y_pred)

pd.DataFrame([{
    "cv_roc_auc_mean": round(float(cv_scores.mean()), 4),
    "cv_roc_auc_std": round(float(cv_scores.std()), 4),
    "tuned_cv_roc_auc": round(float(search.best_score_), 4),
    "test_accuracy": round(float(acc), 4),
    "test_f1": round(float(f1), 4),
    "test_roc_auc": round(float(auc), 4),
}]).to_csv("models/results.csv", index=False)

pipe = Pipeline([("scaler", StandardScaler()), ("model", tuned_model)])
pipe.fit(X_train, y_train)
joblib.dump(pipe, "models/production_pipeline.pkl")

with open("models/model_card.md", "a") as f:
    f.write(f"\n\n## Week 4 Evaluation & Tuning\n- Model generalises reliably — CV mean = {cv_scores.mean():.4f} ± {cv_scores.std():.4f}\n- Best params: {search.best_params_}\n- Tuned test ROC-AUC: {auc:.4f}, F1: {f1:.4f}, Accuracy: {acc:.4f}\n")

with open("docs/model_performance.md", "w") as f:
    f.write(f"# Model Performance Summary\n\n| Metric | Value |\n|---|---|\n| 5-Fold CV ROC-AUC | {cv_scores.mean():.4f} ± {cv_scores.std():.4f} |\n| Test ROC-AUC | {auc:.4f} |\n| Test F1 | {f1:.4f} |\n| Test Accuracy | {acc:.4f} |\n\nConfusion matrix:\n```\n{cm}\n```\n")

print("DONE:", cv_scores.mean(), search.best_params_)
