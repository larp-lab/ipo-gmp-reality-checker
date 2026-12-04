import streamlit as st
from database.db import get_observations

st.set_page_config(page_title="Reality Checker", page_icon="🔎", layout="wide")
st.title("🔎 GMP Reality Checker")
df = get_observations()
if df.empty:
    st.info("No observations available yet. Add records from the main dashboard.")
else:
    names = sorted(df["company_name"].unique())
    name = st.selectbox("Select IPO", names)
    subset = df[df["company_name"] == name].copy()
    st.dataframe(subset[["company_name","issue_price","gmp","observed_date",
                         "predicted_listing_price","predicted_gain_pct",
                         "actual_listing_price","actual_gain_pct",
                         "prediction_error_pp","source_name","source_url"]],
                 use_container_width=True, hide_index=True)
    latest = subset.sort_values("observed_date").iloc[-1]
    if latest["actual_listing_price"] is not None and not __import__("pandas").isna(latest["actual_listing_price"]):
        error = latest["prediction_error_pp"]
        if error > 1:
            st.warning(f"GMP overestimated listing gain by {error:.2f} percentage points.")
        elif error < -1:
            st.warning(f"GMP underestimated listing gain by {abs(error):.2f} percentage points.")
        else:
            st.success("Prediction was within 1 percentage point of actual listing gain.")
    else:
        st.info("Actual listing price not entered yet; this prediction cannot be evaluated.")
