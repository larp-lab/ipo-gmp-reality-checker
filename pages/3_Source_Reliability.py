import streamlit as st
from database.db import get_observations

st.set_page_config(page_title="Source Reliability", page_icon="🧾", layout="wide")
st.title("🧾 Source Reliability")
df = get_observations()
if df.empty:
    st.info("No source observations yet.")
else:
    valid = df.dropna(subset=["absolute_error_pp"])
    if valid.empty:
        st.info("Historical source performance will appear once actual listing prices are entered.")
    else:
        summary = valid.groupby("source_name").agg(
            evaluated_observations=("absolute_error_pp","count"),
            mean_absolute_error=("absolute_error_pp","mean")
        ).reset_index().sort_values("mean_absolute_error")
        st.dataframe(summary, use_container_width=True, hide_index=True)
        st.warning("A low error from a small sample does not prove a source is reliable. Always inspect sample size and source quality.")
