# Metabase AI/ML Internship Project

## Week 1 Day 1: Setup Notes
- Created project workspace (`ai-ml-internship`) and Python virtual environment (`venv`).
- Downloaded `metabase.jar` from `https://downloads.metabase.com/latest/metabase.jar`.
- Started Metabase locally with `java -jar metabase.jar` and verified at `http://localhost:3000`.

## Week 1 Day 2: Project Folder Structure
- `metabase.jar` — Main runnable Metabase BI & analytics application (Clojure/Java backend + React frontend bundled in one JAR).
- `metabase.db.mv.db` — Local H2 application database storing users, saved questions, and dashboards.
- `venv/` — Python virtual environment for data generation, preprocessing, and ML scripts.
- `data/` — Directory for raw, cleaned, and scored CSV datasets (created in Week 1 Day 4).
- `docs/` — Documentation, screenshots (`week1_output.png`), and enhancement plans.
- `models/` — Saved ML models (`best_model.pkl`, `tuned_model.pkl`) and evaluation results (Week 3–4).
- `preprocessing/` — Reusable Python data pipeline scripts (`pipeline.py`).

### Entry Point & Configuration
- **Main entry point:** `java -jar metabase.jar` (starts the Jetty web server on port `3000`).
- **3 key modules/components:**
  1. `metabase.jar` — Core query engine, database connectors, and dashboard web UI.
  2. `preprocessing/pipeline.py` — Handles missing values, feature engineering, and scaling (Week 2).
  3. `models/` scripts — Train regression, classification, and Random Forest models to feed predictive KPIs into Metabase (Week 3).
- **Configuration / environment variables:** Controlled via `MB_*` environment variables (e.g., `MB_JETTY_PORT`, `MB_DB_TYPE`, `MB_DB_FILE`) passed when launching the JAR.

## Week 1 Day 3: Data Flow Diagram
- **Input:** CSV datasets (uploaded/connected to Metabase) and Python-generated predictive KPI tables.
- **Processing:** Python (`pandas`, `numpy`, `scikit-learn`) cleans data, engineers features, and trains models; Metabase query engine aggregates and filters tables.
- **Output:** Interactive BI dashboards, charts, KPI cards, and ML-scored records at `http://localhost:3000`.
- **NumPy usage:** Used in our Python preprocessing and ML pipeline for vectorized array operations, scaling, and numerical feature transformations (Metabase itself runs on the JVM/Clojure).

```text
```text
+-------------------+      +------------------------+      +-----------------------+
|   Raw CSV Data    | ---> |  Python Pipeline       | ---> |  Metabase (Port 3000) |
|  (data/*.csv)     |      |  (NumPy / Pandas / ML) |      |  H2 / Connected DB    |
+-------------------+      +------------------------+      +-----------+-----------+
                                                                       |
                                                                       v
                                                           +-----------------------+
                                                           |  Dashboards, Charts   |
                                                           |  & Predictive KPIs    |
                                                           +-----------------------+

```

## Week 1 Day 4: Sample Dataset Documentation
- **Name:** `data/sample_dataset.csv`
- **Source:** Synthetically generated via Python (`csv` + `random`, seed 42) for local Metabase analytics.
- **Rows:** 120
- **Columns (10):** `order_id`, `date`, `region`, `category`, `channel`, `units`, `unit_price`, `revenue`, `discount`, `customer_rating`

## Week 1 Day 5: First Dashboard & Observations
- **Screenshot:** `docs/week1_output.png`
- **Dashboard:** Created `Week 1 — Sales & KPI Dashboard` in Metabase with Revenue KPI, Revenue by product category, and Orders trend charts.
- **3 Observations:**
  1. The sample dataset loaded cleanly with all numeric and categorical columns properly typed.
  2. Revenue and order volume vary noticeably across product categories, making bar charts effective for quick comparison.
  3. Interactive filtering and grouping in Metabase works instantaneously on the local database.

## Week 2: Feature Engineering & Preprocessing Pipeline
- **Day 1 (`notebooks/week2_day1_eda.ipynb`):** Exploratory data analysis on `data/sample_dataset.csv` — inspected shape, data types, missing values, numeric distributions, correlation matrix, and recorded 3 key observations.
- **Day 2 (`data/cleaned_dataset.csv`):** Verified and applied missing-value handling strategies (median fill for numeric, mode fill for categorical). Confirmed **0 nulls**.
- **Day 3 (`notebooks/feature_engineering.ipynb`):** Engineered 3 derived analytical features:
  - `net_revenue` = `revenue * (1 - discount)` (realized revenue after discounts)
  - `is_high_rating` = `1 if customer_rating >= 4.0 else 0` (binary satisfaction flag)
  - `order_month` = month extracted from `date` (seasonal trend grouping)
- **Day 4 (`notebooks/scaling.ipynb`, `data/scaled_dataset.csv`):** Compared `StandardScaler` and `MinMaxScaler` distributions before and after scaling. Confirmed Metabase does not perform ML feature scaling internally (BI/SQL engine on JVM/Clojure), so scaling is handled in Python.
- **Day 5 (`preprocessing/pipeline.py`, `data/processed_dataset.csv`):** Built a reusable, callable Python pipeline (`preprocess_dataset`) combining missing-value handling, feature engineering, and scaling into a single end-to-end step (output shape: `120 x 25`, `0` nulls).

## Week 2: Feature Engineering, Preprocessing & Saved Questions
- **Screenshots:** `docs/` (3 Week 2 screenshots pushed in commit `fde0c42`)
- **Collection / Pipeline:** Saved 5 GUI-built questions in Shahid Afridi's Personal Collection (`Avg Order Value by Source (Pivot)`, `Monthly Revenue Trend (Line)`, `Order Share by Category (Pie)`, `High-Value Orders by Quarter (Filtered)`, `Revenue by Product Category (Bar)`) and produced `data/processed_dataset.csv` (`120 x 25`, `0` nulls) via `preprocessing/pipeline.py`.
- **3 Observations:**
  1. Median/mode imputation and engineered features (`net_revenue`, `is_high_rating`, `order_month`) eliminated missing values before scaling.
  2. Metabase's JVM/Clojure query engine does not perform ML feature scaling internally, keeping `StandardScaler` and `MinMaxScaler` workflows in Python.
  3. Organizing all 5 GUI chart types in one collection makes it straightforward to compare category share, quarterly filters, and average order value.

## Week 3: ML Models, Evaluation & Enhancement Plan
- **Artifacts:** `models/train_week3.py`, `models/results.csv`, `models/linear_predictions.csv`, `data/scored_records.csv`, `models/decision_tree_rules.txt`, `models/feature_importances.png`, `models/best_model.pkl`, `models/model_card.md`, `docs/enhancement_plan.md` (commit `2b94518`)
- **Models:** Trained `LinearRegression` (`R² = 0.7910`, `MAE = 434.7773`, `RMSE = 542.8087`), balanced `LogisticRegression` (`ROC-AUC = 0.9583`, `88%` accuracy), `DecisionTreeClassifier` (`max_depth=4`, `ROC-AUC = 0.9167`), and tuned `RandomForestRegressor` (`n_estimators=50`, 3-fold CV `R² = 0.9128`, Test `R² = 0.9637`, `MAE = 156.1460`, `RMSE = 226.3159`).
- **3 Observations:**
  1. The tuned Random Forest model reduced RMSE from `542.81` to `226.32` (`+0.1727` R² over the Linear Regression baseline).
  2. Balanced Logistic Regression separated high-value records reliably (`ROC-AUC = 0.9583`), providing a clean probability column (`predicted_prob_high`) for Metabase scoring.
  3. Exporting `max_depth=4` tree rules and feature importances bridges model behavior with business filters planned in `docs/enhancement_plan.md`.
