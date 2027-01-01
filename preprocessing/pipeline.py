"""
Week 2 Day 5 — End-to-End Preprocessing Pipeline for Metabase AI/ML Project.
Handles missing values, feature engineering, and numeric scaling.
"""
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, MinMaxScaler


def preprocess_dataset(csv_path: str, output_path: str | None = None) -> pd.DataFrame:
    """
    Loads a raw CSV dataset, handles missing values, engineers analytical features,
    and adds scaled numeric columns.

    Args:
        csv_path: Path to the raw input CSV file.
        output_path: Optional path to save the processed CSV.

    Returns:
        Processed pandas DataFrame.
    """
    df = pd.read_csv(csv_path)

    # 1. Missing value handling
    num_cols = df.select_dtypes(include=[np.number]).columns
    cat_cols = df.select_dtypes(include=["object"]).columns
    for col in num_cols:
        df[col] = df[col].fillna(df[col].median())
    for col in cat_cols:
        if not df[col].mode().empty:
            df[col] = df[col].fillna(df[col].mode()[0])

    # 2. Feature engineering
    if {"revenue", "discount"}.issubset(df.columns):
        df["net_revenue"] = (df["revenue"] * (1 - df["discount"])).round(2)
    if "customer_rating" in df.columns:
        df["is_high_rating"] = (df["customer_rating"] >= 4.0).astype(int)
    if "date" in df.columns:
        df["order_month"] = pd.to_datetime(df["date"]).dt.month

    # 3. Scaling numeric features
    scale_cols = [c for c in ["units", "unit_price", "revenue", "discount", "customer_rating", "net_revenue"] if c in df.columns]
    if scale_cols:
        std_scaler = StandardScaler()
        mm_scaler = MinMaxScaler()
        for col in scale_cols:
            df[f"{col}_std"] = std_scaler.fit_transform(df[[col]]).round(4)
            df[f"{col}_minmax"] = mm_scaler.fit_transform(df[[col]]).round(4)

    if output_path:
        df.to_csv(output_path, index=False)

    return df


if __name__ == "__main__":
    processed = preprocess_dataset(
        "data/sample_dataset.csv",
        "data/processed_dataset.csv"
    )
    print(f"Pipeline complete! Processed shape: {processed.shape}, Nulls: {processed.isnull().sum().sum()}")
