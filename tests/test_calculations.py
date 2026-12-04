import pandas as pd
from modules.calculator import enrich_observations

def test_calculation_example():
    df = pd.DataFrame([{
        "issue_price": 100.0, "gmp": 30.0, "actual_listing_price": 115.0,
        "observed_date": "2026-01-01", "listing_date": "2026-01-10"
    }])
    result = enrich_observations(df).iloc[0]
    assert result["predicted_listing_price"] == 130
    assert result["predicted_gain_pct"] == 30
    assert result["actual_gain_pct"] == 15
    assert result["prediction_error_pp"] == 15
