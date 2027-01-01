# Model Card — Random Forest Regressor (`models/best_model.pkl`)

## Model Overview
- **Model Type:** `RandomForestRegressor` (`n_estimators=50`, `random_state=42`)
- **Task:** Regression — predicting order `revenue` from numeric order attributes in `data/sample_dataset.csv`
- **Training/Test Split:** 80/20 split (120 total rows)

## Evaluation Metrics
| Model | Day | Task | R² / ROC-AUC | MAE | RMSE | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `LinearRegression` | Day 1 | Regression | 0.7910 | 434.7773 | 542.8087 | Baseline |
| `LogisticRegression` | Day 2 | Classification | 0.9583 | — | — | High-value vs low-value (88% accuracy) |
| `DecisionTreeClassifier` | Day 3 | Classification | 0.9167 | — | — | `max_depth=4`, interpretable rules |
| `RandomForestRegressor (n=50)` | Day 4 | Regression | **0.9637** | **156.1460** | **226.3159** | 3-fold CV R² = 0.9128 |

## Improvement vs Baseline
- **R²:** +0.1727 improvement over Linear Regression (0.7910 → 0.9637)
- **MAE:** Reduced by 278.63 (434.78 → 156.15)
- **RMSE:** Reduced by 316.49 (542.81 → 226.32)

## Features Used
- Numeric order features from `data/sample_dataset.csv` (excluding target and ID columns).

## Limitations
- Trained on a synthetic 120-row dataset (`data/sample_dataset.csv`), so real-world generalization requires retraining on larger production order data.
- Does not yet incorporate categorical encodings (`region`, `category`, `channel`) or seasonal date features.
