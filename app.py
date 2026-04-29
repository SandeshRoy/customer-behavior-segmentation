import streamlit as st
import pandas as pd
from sklearn.cluster import KMeans
import plotly.express as px

st.set_page_config(page_title="Customer Segmentation", layout="wide")

df = pd.read_csv("data.csv")

X = df[['Age', 'Annual Income (k$)', 'Spending Score (1-100)']]

kmeans = KMeans(n_clusters=5, random_state=42)
df['Cluster'] = kmeans.fit_predict(X)

def label_segment(row):
    if row['Spending Score (1-100)'] > 70:
        return "High Spenders"
    elif row['Annual Income (k$)'] > 70:
        return "High Income"
    else:
        return "Budget Customers"

df['Segment'] = df.apply(label_segment, axis=1)

# -------------------- STYLE --------------------
st.markdown("""
<style>
body {
    background-color: #0E1117;
}
h1 {
    color: #00ADB5;
}
.card {
    padding: 20px;
    border-radius: 10px;
    background-color: #1F2937;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# -------------------- HEADER --------------------
st.title("📊 Customer Behavior & Segmentation Dashboard")
st.markdown("Analyze customer groups using behavior and demographics")

# -------------------- SIDEBAR --------------------
segment_filter = st.sidebar.selectbox(
    "Select Segment",
    ["All"] + list(df['Segment'].unique())
)

filtered = df.copy()
if segment_filter != "All":
    filtered = filtered[filtered['Segment'] == segment_filter]

# -------------------- KPI CARDS --------------------
col1, col2, col3 = st.columns(3)

col1.markdown(f"<div class='card'><h3>Customers</h3><h2>{len(filtered)}</h2></div>", unsafe_allow_html=True)
col2.markdown(f"<div class='card'><h3>Avg Income</h3><h2>{int(filtered['Annual Income (k$)'].mean())}</h2></div>", unsafe_allow_html=True)
col3.markdown(f"<div class='card'><h3>Avg Spending</h3><h2>{int(filtered['Spending Score (1-100)'].mean())}</h2></div>", unsafe_allow_html=True)

st.markdown("---")

# -------------------- CHART --------------------
st.subheader("📊 Customer Segmentation")

fig = px.scatter(
    filtered,
    x="Annual Income (k$)",
    y="Spending Score (1-100)",
    color="Cluster",
    size="Age",
    hover_data=["Age", "Segment"],
    title="Cluster Distribution"
)

st.plotly_chart(fig, use_container_width=True)

# -------------------- INSIGHTS --------------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("📈 Segment Insights")
    cluster_summary = filtered.groupby('Cluster')[['Age','Annual Income (k$)','Spending Score (1-100)']].mean()
    st.dataframe(cluster_summary)

with col2:
    st.subheader("📊 Segment Distribution")
    st.bar_chart(filtered['Segment'].value_counts())

# -------------------- DATA TABLE --------------------
st.subheader("📋 Customer Data")
st.dataframe(filtered)

st.markdown("---")
st.markdown("Built with ❤️ using Streamlit")