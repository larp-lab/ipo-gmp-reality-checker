import pandas as pd

def enrich_observations(df):
    df = df.copy()
    df["predicted_listing_price"] = df["issue_price"] + df["gmp"]
    df["predicted_gain_pct"] = (df["gmp"] / df["issue_price"]) * 100
    df["actual_gain_pct"] = ((df["actual_listing_price"] - df["issue_price"]) /
                             df["issue_price"]) * 100
    df["prediction_error_pp"] = df["predicted_gain_pct"] - df["actual_gain_pct"]
    df["absolute_error_pp"] = df["prediction_error_pp"].abs()
    # Exclude observations made on or after listing date from pre-listing prediction analysis.
    observed = pd.to_datetime(df["observed_date"], errors="coerce")
    listed = pd.to_datetime(df["listing_date"], errors="coerce")
    valid_date = listed.isna() | (observed < listed)
    df.loc[~valid_date, ["predicted_gain_pct", "prediction_error_pp", "absolute_error_pp"]] = None
    return df

def calculate_metrics(df):
    valid = df.dropna(subset=["predicted_gain_pct", "actual_gain_pct", "absolute_error_pp"])
    if valid.empty:
        return {"count": 0, "mae": None, "overestimated": 0, "underestimated": 0,
                "avg_actual": None, "directional_accuracy": None}
    return {
        "count": len(valid),
        "mae": float(valid["absolute_error_pp"].mean()),
        "overestimated": int((valid["prediction_error_pp"] > 0).sum()),
        "underestimated": int((valid["prediction_error_pp"] < 0).sum()),
        "avg_actual": float(valid["actual_gain_pct"].mean()),
        "directional_accuracy": float(((valid["predicted_gain_pct"] >= 0) ==
                                        (valid["actual_gain_pct"] >= 0)).mean() * 100)
    }
