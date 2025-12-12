import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# Set page configuration
st.set_page_config(
    page_title="Professional Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern look
st.markdown("""
<style>
    .reportview-container {
        background: #f0f2f6;
    }
    .main .block-container {
        padding-top: 2rem;
    }
    .metric-card {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        text-align: center;
    }
    h1, h2, h3 {
        color: #0e1117;
    }
</style>
""", unsafe_allow_html=True)

# Helper function to load data
@st.cache_data
def get_data():
    # Simulate a sales dataset
    dates = pd.date_range(start="2023-01-01", periods=100)
    data = pd.DataFrame({
        "Date": dates,
        "Sales": np.random.randint(100, 500, size=100),
        "Profit": np.random.randint(10, 100, size=100),
        "Region": np.random.choice(["North", "South", "East", "West"], size=100),
        "Category": np.random.choice(["Electronics", "Furniture", "Office Supplies"], size=100)
    })
    return data

df = get_data()

# Sidebar
st.sidebar.header("Dashboard Controls")
st.sidebar.markdown("---")

# Filters
selected_regions = st.sidebar.multiselect(
    "Select Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

selected_categories = st.sidebar.multiselect(
    "Select Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

# Filter Logic
filtered_df = df[
    (df["Region"].isin(selected_regions)) &
    (df["Category"].isin(selected_categories))
]

# Main Content
st.title("Interactive Business Dashboard")
st.markdown("Overview of sales performance across regions and categories.")

# Key Metrics Row
col1, col2, col3, col4 = st.columns(4)

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
avg_sales = filtered_df["Sales"].mean()
profit_margin = (total_profit / total_sales) * 100 if total_sales > 0 else 0

with col1:
    st.metric(label="Total Sales", value=f"${total_sales:,.0f}", delta=f"{np.random.randint(-5, 10)}%")
with col2:
    st.metric(label="Total Profit", value=f"${total_profit:,.0f}", delta=f"{np.random.randint(-5, 10)}%")
with col3:
    st.metric(label="Avg Sales per Day", value=f"${avg_sales:,.0f}")
with col4:
    st.metric(label="Profit Margin", value=f"{profit_margin:.1f}%")

st.markdown("---")

# Charts Row 1
col_chart1, col_chart2 = st.columns(2)

with col_chart1:
    st.subheader("Sales Over Time")
    # Daily aggregation
    daily_sales = filtered_df.groupby("Date")[["Sales", "Profit"]].sum().reset_index()
    fig_line = px.line(
        daily_sales, 
        x="Date", 
        y=["Sales", "Profit"],
        color_discrete_map={"Sales": "#0083B8", "Profit": "#00C689"},
        template="plotly_white"
    )
    fig_line.update_layout(xaxis_title="", yaxis_title="Amount ($)")
    st.plotly_chart(fig_line, use_container_width=True)

with col_chart2:
    st.subheader("Sales by Category")
    category_sales = filtered_df.groupby("Category")["Sales"].sum().reset_index()
    fig_pie = px.pie(
        category_sales, 
        values="Sales", 
        names="Category",
        hole=0.4,
        color_discrete_sequence=px.colors.sequential.RdBu,
        template="plotly_white"
    )
    st.plotly_chart(fig_pie, use_container_width=True)

# Charts Row 2
col_chart3, col_chart4 = st.columns(2)

with col_chart3:
    st.subheader("Sales by Region")
    region_sales = filtered_df.groupby("Region")["Sales"].sum().reset_index()
    fig_bar = px.bar(
        region_sales, 
        x="Region", 
        y="Sales",
        text_auto='.2s',
        color="Sales",
        color_continuous_scale="Viridis",
        template="plotly_white"
    )
    st.plotly_chart(fig_bar, use_container_width=True)

with col_chart4:
    st.subheader("Profit vs Sales Correlation")
    fig_scatter = px.scatter(
        filtered_df,
        x="Sales",
        y="Profit",
        color="Category",
        size="Sales",
        hover_data=["Date", "Region"],
        template="plotly_white"
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

# Data Table
with st.expander("View Raw Data"):
    st.dataframe(filtered_df.sort_values(by="Date", ascending=False), use_container_width=True)
