import streamlit as st
import plotly.express as px
from database.db import get_observations

st.set_page_config(page_title="IPO Comparison", page_icon="⚖️", layout="wide")
st.title("⚖️ IPO Comparison")
df = get_observations()
if df.empty:
    st.info("No observations available.")
else:
    options = sorted(df["company_name"].unique())
    selected = st.multiselect("Choose IPOs to compare", options, default=options[:min(3,len(options))])
    view = df[df["company_name"].isin(selected)]
    st.dataframe(view[["company_name","market","issue_price","gmp","predicted_gain_pct",
                       "actual_listing_price","actual_gain_pct","prediction_error_pp"]],
                 use_container_width=True, hide_index=True)
    valid = view.dropna(subset=["predicted_gain_pct","actual_gain_pct"])
    if not valid.empty:
        fig = px.bar(valid, x="company_name", y=["predicted_gain_pct","actual_gain_pct"],
                     barmode="group", title="Predicted versus actual listing gain")
        st.plotly_chart(fig, use_container_width=True)
