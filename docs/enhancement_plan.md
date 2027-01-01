# Week 4 Enhancement Plan — Predictive Revenue & High-Value Order Scoring in Metabase

## 1. Enhancement Chosen
**AI/ML Enhancement:** Integrate our trained Random Forest regression predictions (`models/best_model.pkl`) and Logistic Regression high-value order scores (`data/scored_records.csv`) directly into Metabase dashboards as predictive KPIs.

## 2. What It Does
- Runs `models/best_model.pkl` across the full dataset to attach `predicted_revenue` and prediction error (`residual`) alongside actual order revenue.
- Combines those predictions with `predicted_prob_high` from `data/scored_records.csv` so stakeholders can filter high-value orders and compare predicted vs actual revenue in Metabase.

## 3. Why It Adds Value
- Upgrades Metabase from historical reporting to forward-looking predictive analytics.
- Surface model-driven KPIs (MAE, RMSE, predicted revenue trend, and high-value probability) without requiring users to leave the BI dashboard.

## 4. Implementation Plan & Files to Modify
1. `models/train_week3.py` — Keep reproducible training pipeline and export full-dataset predictions.
2. `data/scored_records.csv` — Load into Metabase as a new table/dataset alongside `sample_dataset.csv`.
3. `models/best_model.pkl` — Used in Week 4 to generate batch predictions and evaluate hyperparameter tuning.
4. `README.md` — Document Week 3 model metrics and Week 4 dashboard integration steps.
