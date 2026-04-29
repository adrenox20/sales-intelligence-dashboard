import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Sales Dashboard", layout="wide")

# ---------------- LOAD DATA ---------------- #
@st.cache_data
def load_data():
    df = pd.read_csv("data/processed/cleaned_sales_data.csv")
    return df

df = load_data()

st.title("📊 Sales Intelligence Dashboard")

# ---------------- SIDEBAR FILTERS ---------------- #
st.sidebar.header("Filters")

region = st.sidebar.multiselect(
    "Select Region",
    df["Region"].unique(),
    default=df["Region"].unique()
)

category = st.sidebar.multiselect(
    "Select Category",
    df["Category"].unique(),
    default=df["Category"].unique()
)

year = st.sidebar.multiselect(
    "Select Year",
    df["Year"].unique(),
    default=df["Year"].unique()
)

filtered_df = df[
    (df["Region"].isin(region)) &
    (df["Category"].isin(category)) &
    (df["Year"].isin(year))
]

# ---------------- KPIs ---------------- #
col1, col2, col3 = st.columns(3)

col1.metric("💰 Total Sales", f"${filtered_df['Sales'].sum():,.0f}")
col2.metric("📈 Total Profit", f"${filtered_df['Profit'].sum():,.0f}")
col3.metric("📦 Orders", filtered_df["Order ID"].nunique())

# ---------------- CHARTS ---------------- #

col4, col5 = st.columns(2)

# Sales over time
with col4:
    st.subheader("Sales Over Time")
    sales_time = filtered_df.groupby("Year")["Sales"].sum()
    fig, ax = plt.subplots()
    ax.plot(sales_time.index, sales_time.values)
    st.pyplot(fig)

# Sales by region
with col5:
    st.subheader("Sales by Region")
    region_sales = filtered_df.groupby("Region")["Sales"].sum()
    fig, ax = plt.subplots()
    sns.barplot(x=region_sales.index, y=region_sales.values, ax=ax)
    st.pyplot(fig)

# ---------------- TOP PRODUCTS ---------------- #
st.subheader("Top 10 Products")

top_products = (
    filtered_df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

fig, ax = plt.subplots()
sns.barplot(x=top_products.values, y=top_products.index, ax=ax)
st.pyplot(fig)

# ---------------- SCATTER ---------------- #
st.subheader("Profit vs Sales")

fig, ax = plt.subplots()
sns.scatterplot(data=filtered_df, x="Sales", y="Profit", ax=ax)
st.pyplot(fig)

# ---------------- INSIGHTS ---------------- #
st.markdown("### 📌 Insights")
st.write("- Sales vary significantly across regions")
st.write("- Some high sales products generate low profit")
st.write("- Yearly trends show growth patterns")