
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load dataset
df = pd.read_csv("data/processed/final_cleaned_jobs.csv")

# Count jobs posted by each company
company_jobs = df["company"].value_counts().head(10)

# Display results
print("\nTOP 10 COMPANIES BY JOB POSTINGS:")
print(company_jobs)

# Create charts folder
os.makedirs("outputs/charts", exist_ok=True)

# Create bar chart
plt.figure(figsize=(10, 6))

company_jobs.sort_values().plot(
    kind="barh",
    title="Top 10 Companies Posting Data Analyst Jobs"
)

plt.xlabel("Number of Job Postings")
plt.ylabel("Company")
plt.tight_layout()

# Save chart
plt.savefig("outputs/charts/company_jobs.png", dpi=300)

plt.show()

print("\nCompany analysis completed!")
print("Chart saved successfully!")
