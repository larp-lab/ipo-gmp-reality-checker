import streamlit as st
import pandas as pd
import plotly.express as px
from database.db import init_db, get_ipos, add_ipo, add_observation, get_observations
from modules.calculator import calculate_metrics

st.set_page_config(page_title="IPO GMP Reality Checker", page_icon="📊", layout="wide")
init_db()

st.markdown("""
<style>
.stApp { background: #0b1220; color: #edf2f7; }
[data-testid="stMetric"] { background: #121d30; padding: 16px; border-radius: 12px; border: 1px solid #26364d; }
section[data-testid="stSidebar"] { background: #101a2b; }
</style>
""", unsafe_allow_html=True)

st.title("📊 IPO GMP Reality Checker")
st.caption("Don't just follow the premium. Check the reality. | Educational research tool")

ipos = get_ipos()
obs = get_observations()
if not obs.empty:
    metrics = calculate_metrics(obs)
else:
    metrics = {"count": 0, "mae": None, "overestimated": 0, "underestimated": 0, "avg_actual": None}

c1, c2, c3, c4 = st.columns(4)
c1.metric("IPOs in database", len(ipos))
c2.metric("Comparable predictions", metrics["count"])
c3.metric("Mean absolute error", "—" if metrics["mae"] is None else f'{metrics["mae"]:.2f} pp')
c4.metric("Overestimated GMPs", metrics["overestimated"])

st.info("Demo records are fictional. GMP is unofficial and speculative; it is not an exchange-confirmed price or a guarantee.")
if ipos.empty:
    st.warning("No IPO records yet. Import the demo data or add an IPO from the sidebar.")
else:
    st.subheader("IPO records")
    st.dataframe(ipos, use_container_width=True, hide_index=True)

if not obs.empty:
    st.subheader("Reported GMP versus actual listing gain")
    chart = obs.dropna(subset=["predicted_gain_pct", "actual_gain_pct"])
    if not chart.empty:
        fig = px.scatter(chart, x="predicted_gain_pct", y="actual_gain_pct",
                         hover_name="company_name", color="market",
                         labels={"predicted_gain_pct":"Predicted listing gain (%)",
                                 "actual_gain_pct":"Actual listing gain (%)"})
        fig.add_shape(type="line", x0=chart[["predicted_gain_pct","actual_gain_pct"]].min().min(),
                      y0=chart[["predicted_gain_pct","actual_gain_pct"]].min().min(),
                      x1=chart[["predicted_gain_pct","actual_gain_pct"]].max().max(),
                      y1=chart[["predicted_gain_pct","actual_gain_pct"]].max().max(),
                      line=dict(dash="dash", color="#94a3b8"))
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.caption("Add actual listing prices to observations to enable comparison.")

with st.sidebar:
    st.header("Add IPO")
    with st.form("ipo_form"):
        name = st.text_input("Company name")
        market = st.selectbox("Market", ["India - NSE/BSE", "Pakistan - PSX", "Other"])
        issue_price = st.number_input("Issue price", min_value=0.01, value=100.0)
        listing_date = st.date_input("Listing date")
        submitted = st.form_submit_button("Save IPO")
        if submitted:
            if name.strip():
                add_ipo(name.strip(), market, float(issue_price), str(listing_date))
                st.success("IPO saved. Refresh the page to see it.")
            else:
                st.error("Enter a company name.")

    st.divider()
    st.header("Add GMP observation")
    if not ipos.empty:
        choices = {f'{r["company_name"]} (ID {r["id"]})': int(r["id"]) for _, r in ipos.iterrows()}
        with st.form("gmp_form"):
            selected = st.selectbox("IPO", list(choices))
            gmp = st.number_input("Reported GMP amount", value=0.0)
            observed = st.date_input("GMP observation date")
            source = st.text_input("Source name", value="Manually entered")
            url = st.text_input("Source URL (optional)")
            actual = st.number_input("Actual listing price (0 if not yet listed)", min_value=0.0, value=0.0)
            save = st.form_submit_button("Save observation")
            if save:
                add_observation(choices[selected], float(gmp), str(observed), source, url,
                                None if actual == 0 else float(actual))
                st.success("Observation saved. Refresh the page.")
    else:
        st.caption("Add an IPO first.")
