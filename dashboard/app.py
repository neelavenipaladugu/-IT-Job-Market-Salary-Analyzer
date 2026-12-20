
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page configuration
st.set_page_config(
    page_title="India Data Analyst Job Market",
    page_icon="📊",
    layout="wide"
)

# Dashboard title
st.title("📊 India Data Analyst Job Market Analysis")
st.write("Explore job postings, salaries, companies and locations.")

# Load dataset
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "data_analyst_skills.csv"

df = pd.read_csv(DATA_PATH)
st.write("Dataset Columns:", df.columns.tolist())
st.write(df.head())

# Sidebar
st.sidebar.header("Dashboard Filters")

cities = ["All"] + sorted(df["primary_city"].dropna().unique().tolist())

selected_city = st.sidebar.selectbox(
    "Select City",
    cities
)

# Filter data
if selected_city != "All":
    df = df[df["primary_city"] == selected_city]

# KPI metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Job Postings", len(df))

salary_df = df.dropna(subset=["base_salary"])

if not salary_df.empty:
    col2.metric(
        "Average Base Salary",
        f"₹{salary_df['base_salary'].mean():,.0f}"
    )
else:
    col2.metric("Average Base Salary", "N/A")

col3.metric(
    "Companies Hiring",
    df["company"].nunique()
)

st.divider()

# Top job locations
st.subheader("Top 10 Job Locations")

top_cities = df["primary_city"].value_counts().head(10)

fig, ax = plt.subplots(figsize=(10, 5))
top_cities.sort_values().plot(kind="barh", ax=ax)
ax.set_xlabel("Number of Jobs")
ax.set_ylabel("City")
st.pyplot(fig)

# Salary analysis
st.subheader("Salary Distribution")

salary_df = df.dropna(subset=["base_salary"])

if not salary_df.empty:
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.hist(salary_df["base_salary"], bins=20)
    ax.set_xlabel("Base Salary")
    ax.set_ylabel("Number of Jobs")
    st.pyplot(fig)
else:
    st.info("No salary information available for this selection.")

# Top companies
st.subheader("Top 10 Hiring Companies")

top_companies = df["company"].value_counts().head(10)

company_df = top_companies.reset_index()
company_df.columns = ["Company", "Job Postings"]

st.dataframe(company_df, hide_index=True)
# Experience analysis
st.subheader("Experience Requirements")

experience = df["min_exp"].dropna()

fig, ax = plt.subplots(figsize=(10, 5))
ax.hist(experience, bins=15)
ax.set_xlabel("Minimum Experience (Years)")
ax.set_ylabel("Number of Jobs")
st.pyplot(fig)

st.success("Dashboard loaded successfully!")
