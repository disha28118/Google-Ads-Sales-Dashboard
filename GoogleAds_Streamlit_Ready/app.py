import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Google Ads Dashboard",
    layout="wide"
)

# ---------------- CUSTOM SOFT THEME ----------------
st.markdown("""
<style>
body {
    background-color: #f7f9fc;
}
.block-container {
    padding-top: 2rem;
}
h1, h2, h3 {
    color: #2c3e50;
}
div[data-testid="metric-container"] {
    background-color: #ffffff;
    border-radius: 10px;
    padding: 15px;
    box-shadow: 0px 2px 6px rgba(0,0,0,0.05);
}
</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.title(" Google Ads Performance Dashboard")
st.caption("Clean & calm view of campaign performance")

# ---------------- LOAD DATA ----------------
@st.cache_data
def load_data():
    return pd.read_csv("Cleaned_GoogleAds_Data.csv")

df = load_data()

# ---------------- DATA CHECK ----------------
required_cols = {"Clicks", "Impressions", "Cost"}
if not required_cols.issubset(df.columns):
    st.error("Required columns missing in dataset")
    st.stop()

# ---------------- METRICS ----------------
total_clicks = int(df["Clicks"].sum())
total_impressions = int(df["Impressions"].sum())
total_cost = round(df["Cost"].sum(), 2)

ctr = round((total_clicks / total_impressions) * 100, 2) if total_impressions else 0
cpc = round(total_cost / total_clicks, 2) if total_clicks else 0

st.subheader(" Key Performance Indicators")

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Clicks", total_clicks)
c2.metric("Impressions", total_impressions)
c3.metric("Cost (₹)", total_cost)
c4.metric("CTR (%)", ctr)
c5.metric("CPC (₹)", cpc)

st.markdown("---")

# ---------------- TRENDS ----------------
st.subheader(" Performance Trends")

left, right = st.columns(2)

with left:
    fig1, ax1 = plt.subplots()
    ax1.plot(df["Clicks"], label="Clicks", linewidth=2)
    ax1.plot(df["Impressions"], label="Impressions", linewidth=2)
    ax1.set_title("Clicks vs Impressions")
    ax1.legend()
    ax1.grid(alpha=0.2)
    st.pyplot(fig1)

with right:
    fig2, ax2 = plt.subplots()
    ax2.plot(df["Cost"], label="Cost", linewidth=2)
    ax2.set_title("Cost Trend")
    ax2.grid(alpha=0.2)
    st.pyplot(fig2)

st.markdown("---")

# ---------------- CTR DISTRIBUTION ----------------
st.subheader(" CTR Distribution")

df["CTR"] = (df["Clicks"] / df["Impressions"]) * 100

fig3, ax3 = plt.subplots()
ax3.hist(df["CTR"].dropna(), bins=15)
ax3.set_xlabel("CTR (%)")
ax3.set_ylabel("Frequency")
ax3.grid(alpha=0.2)
st.pyplot(fig3)

st.markdown("---")

# ---------------- TOP COST TABLE ----------------
st.subheader(" Highest Cost Entries")

top_cost_df = df.sort_values("Cost", ascending=False).head(10)
st.dataframe(top_cost_df, use_container_width=True)

# ---------------- FOOTER ----------------
st.caption("Designed for clarity • Built with Streamlit • Deployment ready 🚀")
