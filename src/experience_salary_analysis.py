
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load dataset
df = pd.read_csv("data/processed/final_cleaned_jobs.csv")

# Select jobs with salary information
salary_df = df.dropna(
    subset=["base_salary", "max_salary"]
).copy()

# Create experience groups
salary_df["experience_level"] = pd.cut(
    salary_df["min_exp"],
    bins=[-1, 1, 3, 6, 10, 100],
    labels=[
        "Fresher (0-1)",
        "Junior (2-3)",
        "Mid-Level (4-6)",
        "Senior (7-10)",
        "Expert (10+)"
    ]
)

# Calculate average salary
experience_salary = salary_df.groupby(
    "experience_level", observed=True
)["base_salary"].mean() / 100000

print("\nAVERAGE BASE SALARY BY EXPERIENCE:")
print(experience_salary.round(2))

# Create chart
os.makedirs("outputs/charts", exist_ok=True)

experience_salary.plot(
    kind="bar",
    figsize=(9, 5),
    title="Average Base Salary by Experience Level"
)

plt.xlabel("Experience Level")
plt.ylabel("Average Base Salary (LPA)")
plt.xticks(rotation=20)
plt.tight_layout()

plt.savefig(
    "outputs/charts/experience_salary.png",
    dpi=300
)

plt.show()

print("\nChart saved successfully!")
