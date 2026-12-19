
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/processed/final_cleaned_jobs.csv")

# Select jobs with salary information
salary_df = df.dropna(
    subset=["base_salary", "max_salary"]
).copy()

# Group salaries by city
city_salary = salary_df.groupby("primary_city").agg(
    salary_postings=("base_salary", "count"),
    avg_base_salary=("base_salary", "mean"),
    median_base_salary=("base_salary", "median")
).reset_index()

# Consider cities with at least 5 salary records
city_salary = city_salary[
    city_salary["salary_postings"] >= 5
].copy()

# Convert salary into lakhs
city_salary["avg_base_salary_lakhs"] = (
    city_salary["avg_base_salary"] / 100000
)

city_salary["median_base_salary_lakhs"] = (
    city_salary["median_base_salary"] / 100000
)

# Sort cities by average base salary
city_salary = city_salary.sort_values(
    by="avg_base_salary_lakhs",
    ascending=False
)

print("\nTOP CITIES BY AVERAGE BASE SALARY:")
print(
    city_salary[
        ["primary_city", "salary_postings",
         "avg_base_salary_lakhs",
         "median_base_salary_lakhs"]
    ].head(10).round(2).to_string(index=False)
)

import matplotlib.pyplot as plt
import os

# Create output folder if it does not exist
os.makedirs("outputs/charts", exist_ok=True)

# Select top 10 cities
top_cities = city_salary.head(10).sort_values(
    "avg_base_salary_lakhs"
)

# Create horizontal bar chart
plt.figure(figsize=(10, 6))

plt.barh(
    top_cities["primary_city"],
    top_cities["avg_base_salary_lakhs"]
)

plt.xlabel("Average Base Salary (LPA)")
plt.ylabel("City")
plt.title("Top 10 Cities by Average Data Analyst Salary")

plt.tight_layout()

# Save chart
plt.savefig("outputs/charts/city_salary.png", dpi=300)

plt.show()

print("Chart saved successfully!")

