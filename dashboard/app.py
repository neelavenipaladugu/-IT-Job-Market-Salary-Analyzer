
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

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
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "processed" / "final_cleaned_jobs.csv"

df = pd.read_csv(DATA_PATH)

# Sidebar filters
st.sidebar.header("Dashboard Filters")

# 1. City filter
cities = ["All"] + sorted(
    df["primary_city"].dropna().unique().tolist()
)

selected_city = st.sidebar.selectbox(
    "Select City",
    cities
)

# 2. Company filter
companies = ["All"] + sorted(
    df["company"].dropna().unique().tolist()
)

selected_company = st.sidebar.selectbox(
    "Select Company",
    companies
)

# 3. Experience filter
experience_values = sorted(
    df["min_exp"].dropna().unique().tolist()
)

experience_options = ["All"] + experience_values

selected_experience = st.sidebar.selectbox(
    "Select Minimum Experience (Years)",
    experience_options
)

# 4. Salary range filter
salary_values = df["base_salary"].dropna()

if not salary_values.empty:
    min_salary = float(salary_values.min())
    max_salary = float(salary_values.max())

    if min_salary < max_salary:
        salary_range = st.sidebar.slider(
            "Select Salary Range",
            min_value=min_salary,
            max_value=max_salary,
            value=(min_salary, max_salary),
            step=10000.0,
            format="₹%.0f"
        )
    else:
        salary_range = (min_salary, max_salary)
        st.sidebar.info("Only one salary value is available.")
else:
    salary_range = None
    st.sidebar.info("Salary data is unavailable.")

# Apply filters
filtered_df = df.copy()

if selected_city != "All":
    filtered_df = filtered_df[
        filtered_df["primary_city"] == selected_city
    ]

if selected_company != "All":
    filtered_df = filtered_df[
        filtered_df["company"] == selected_company
    ]

if selected_experience != "All":
    filtered_df = filtered_df[
        filtered_df["min_exp"] == selected_experience
    ]

if salary_range is not None:
    filtered_df = filtered_df[
        filtered_df["base_salary"].between(
            salary_range[0],
            salary_range[1]
        )
        | filtered_df["base_salary"].isna()
    ]

df = filtered_df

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

if not top_cities.empty:
    fig, ax = plt.subplots(figsize=(10, 5))
    top_cities.sort_values().plot(kind="barh", ax=ax)
    ax.set_xlabel("Number of Jobs")
    ax.set_ylabel("City")
    st.pyplot(fig)
    plt.close(fig)
else:
    st.info("No location data available.")

# Salary distribution
st.subheader("Salary Distribution")

if not salary_df.empty:
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.hist(salary_df["base_salary"], bins=20)
    ax.set_xlabel("Base Salary")
    ax.set_ylabel("Number of Jobs")
    st.pyplot(fig)
    plt.close(fig)
else:
    st.info("No salary information available for this selection.")

# Top companies
st.subheader("Top 10 Hiring Companies")

top_companies = df["company"].value_counts().head(10)

if not top_companies.empty:
    company_df = top_companies.reset_index()
    company_df.columns = ["Company", "Job Postings"]
    st.dataframe(company_df, hide_index=True)
else:
    st.info("No company data available.")

# Experience analysis
st.subheader("Experience Requirements")

experience = df["min_exp"].dropna()

if not experience.empty:
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.hist(experience, bins=15)
    ax.set_xlabel("Minimum Experience (Years)")
    ax.set_ylabel("Number of Jobs")
    st.pyplot(fig)
    plt.close(fig)
else:
    st.info("No experience information available.")

st.success("Dashboard loaded successfully!")
