
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load dataset
df = pd.read_csv("data/processed/final_cleaned_jobs.csv")

# 1. Top 10 job titles
top_titles = df["job_title"].value_counts().head(10)

print("\nTOP 10 JOB TITLES:")
print(top_titles)

# 2. Top 10 job locations
top_locations = df["primary_city"].value_counts().head(10)

print("\nTOP 10 JOB LOCATIONS:")
print(top_locations)

# 3. Job posting recency
df["joblisteddays_ago"] = pd.to_numeric(
    df["joblisteddays_ago"], errors="coerce"
)

print("\nJOB POSTING DAYS SUMMARY:")
print(df["joblisteddays_ago"].describe())

recent_jobs = df[df["joblisteddays_ago"] <= 7]

print("\nJOBS POSTED WITHIN THE LAST 7 DAYS:")
print(len(recent_jobs))

# Create charts folder
os.makedirs("outputs/charts", exist_ok=True)

# Chart 1: Top job titles
plt.figure(figsize=(10, 6))
top_titles.sort_values().plot(kind="barh")
plt.title("Top 10 Data Analyst Job Titles")
plt.xlabel("Number of Job Postings")
plt.ylabel("Job Title")
plt.tight_layout()
plt.savefig("outputs/charts/top_job_titles.png", dpi=300)
plt.show()

# Chart 2: Top locations
plt.figure(figsize=(10, 6))
top_locations.sort_values().plot(kind="barh")
plt.title("Top 10 Job Locations")
plt.xlabel("Number of Job Postings")
plt.ylabel("City")
plt.tight_layout()
plt.savefig("outputs/charts/top_job_locations.png", dpi=300)
plt.show()

print("\nJob trends analysis completed!")
print("Charts saved successfully!")