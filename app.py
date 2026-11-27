
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Retail Analytics",
    page_icon="📊",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------
st.markdown("""
<style>
.stApp {
    background-color: #101827;
    color: #F8FAFC;
}
[data-testid="stSidebar"] {
    background-color: #172235;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}
h1, h2, h3 {
    color: #F8FAFC !important;
}
.metric-card {
    background: #1D2A3D;
    padding: 22px;
    border-radius: 12px;
    border: 1px solid #34445B;
    min-height: 115px;
}
.metric-label {
    color: #AAB8CA;
    font-size: 14px;
}
.metric-value {
    color: #FFFFFF;
    font-size: 27px;
    font-weight: 700;
    margin-top: 8px;
}
div[data-testid="stSelectbox"] {
    background-color: #172235;
}
</style>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------
df = pd.read_csv("cleaned_retail_data.csv")

# ---------------- HEADER ----------------
st.title("📊 Retail Sales Analytics")
st.caption("Retail Sales & Business Performance Dashboard")
st.divider()

# ---------------- SIDEBAR FILTER ----------------
st.sidebar.title("Dashboard Controls")
st.sidebar.markdown("### Filter Data")

countries = ["All Countries"] + sorted(
    df["Country"].dropna().unique().tolist()
)

selected_country = st.sidebar.selectbox(
    "Select Country",
    countries
)

if selected_country == "All Countries":
    filtered_df = df.copy()
else:
    filtered_df = df[df["Country"] == selected_country].copy()

st.sidebar.divider()
st.sidebar.caption("Developed using Python, Pandas, Matplotlib & Streamlit")

# ---------------- KPI CALCULATIONS ----------------
revenue = filtered_df["Revenue"].sum()
orders = filtered_df["InvoiceNo"].nunique()
customers = filtered_df["CustomerID"].nunique()
products = filtered_df["StockCode"].nunique()

# ---------------- KPI CARDS ----------------
st.subheader("Business Overview")

c1, c2, c3, c4 = st.columns(4)

kpis = [
    (c1, "TOTAL REVENUE", f"£{revenue:,.2f}"),
    (c2, "TOTAL ORDERS", f"{orders:,}"),
    (c3, "TOTAL CUSTOMERS", f"{customers:,}"),
    (c4, "TOTAL PRODUCTS", f"{products:,}")
]

for col, label, value in kpis:
    with col:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """, unsafe_allow_html=True)

st.divider()

# ---------------- CHART STYLE ----------------
def style_chart(ax, title):
    ax.set_title(title, color="white", fontsize=13, pad=15)
    ax.set_facecolor("#1D2A3D")
    ax.tick_params(colors="#DCE5F1")
    ax.xaxis.label.set_color("white")
    ax.yaxis.label.set_color("white")
    for spine in ax.spines.values():
        spine.set_color("#52627A")
    ax.grid(axis="x", alpha=0.2, color="white")

# ---------------- REVENUE BY COUNTRY ----------------
st.subheader("Sales Performance")

left, right = st.columns(2)

with left:
    country_revenue = (
        filtered_df.groupby("Country")["Revenue"]
        .sum()
        .sort_values(ascending=True)
    )

    fig, ax = plt.subplots(figsize=(8, 5))
    fig.patch.set_facecolor("#1D2A3D")

    ax.barh(
        country_revenue.index,
        country_revenue.values,
        color="#38BDF8"
    )

    ax.set_xlabel("Revenue (£)")
    style_chart(ax, "Revenue by Country")
    fig.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

# ---------------- TOP PRODUCTS BY REVENUE ----------------
with right:
    top_products = (
        filtered_df.groupby("Description")["Revenue"]
        .sum()
        .nlargest(10)
        .sort_values()
    )

    fig, ax = plt.subplots(figsize=(8, 5))
    fig.patch.set_facecolor("#1D2A3D")

    ax.barh(
        top_products.index,
        top_products.values,
        color="#A78BFA"
    )

    ax.set_xlabel("Revenue (£)")
    style_chart(ax, "Top 10 Products by Revenue")
    ax.tick_params(axis="y", labelsize=8)
    fig.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

# ---------------- QUANTITY ANALYSIS ----------------
st.divider()
st.subheader("Product Analysis")

quantity = (
    filtered_df.groupby("Description")["Quantity"]
    .sum()
    .nlargest(10)
    .sort_values()
)

fig, ax = plt.subplots(figsize=(12, 5))
fig.patch.set_facecolor("#1D2A3D")

ax.barh(
    quantity.index,
    quantity.values,
    color="#34D399"
)

ax.set_xlabel("Units Sold")
style_chart(ax, "Top 10 Products by Quantity Sold")
ax.tick_params(axis="y", labelsize=9)
fig.tight_layout()

st.pyplot(fig)
plt.close(fig)

# ---------------- DATA TABLE ----------------
st.divider()
st.subheader("Detailed Retail Data")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

st.caption("Retail Sales Analytics | Interactive Data Analysis Project")

