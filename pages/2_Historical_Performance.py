import streamlit as st
import plotly.express as px
from database.db import get_observations
from modules.calculator import calculate_metrics

st.set_page_config(page_title="Historical Performance", page_icon="📈", layout="wide")
st.title("📈 Historical Performance")
df = get_observations()
if df.empty:
    st.info("No observations yet.")
else:
    valid = df.dropna(subset=["predicted_gain_pct","actual_gain_pct","absolute_error_pp"])
    if valid.empty:
        st.info("Add actual listing prices and pre-listing GMP observations to calculate performance.")
    else:
        m = calculate_metrics(df)
        a,b,c = st.columns(3)
        a.metric("Mean absolute error", f'{m["mae"]:.2f} pp')
        b.metric("Directional accuracy", f'{m["directional_accuracy"]:.1f}%')
        c.metric("Evaluated observations", m["count"])
        fig = px.bar(valid, x="company_name", y="absolute_error_pp", color="market",
                     labels={"absolute_error_pp":"Absolute error (percentage points)"})
        st.plotly_chart(fig, use_container_width=True)
        st.caption("Accuracy statistics are descriptive, not guarantees of future performance.")
