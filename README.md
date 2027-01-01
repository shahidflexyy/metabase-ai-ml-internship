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

## Week 1 Day 4: Sample Dataset Documentation
- **Name:** `data/sample_dataset.csv`
- **Source:** Synthetically generated via Python (`csv` + `random`, seed 42) for local Metabase analytics.
- **Rows:** 120
- **Columns (10):** `order_id`, `date`, `region`, `category`, `channel`, `units`, `unit_price`, `revenue`, `discount`, `customer_rating`
