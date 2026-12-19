
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/processed/final_cleaned_jobs.csv")

# Select jobs with disclosed salaries
salary_df = df.dropna(subset=["base_salary", "max_salary"]).copy()

print("TOTAL JOBS:", len(df))
print("JOBS WITH SALARY DATA:", len(salary_df))

# Average salaries
print("\nAVERAGE MINIMUM SALARY:")
print(salary_df["base_salary"].mean())

print("\nAVERAGE MAXIMUM SALARY:")
print(salary_df["max_salary"].mean())

# Highest salaries
print("\nHIGHEST MINIMUM SALARY:")
print(salary_df["base_salary"].max())

print("\nHIGHEST MAXIMUM SALARY:")
print(salary_df["max_salary"].max())

# Salary statistics
print("\nSALARY SUMMARY:")
print(salary_df[["base_salary", "max_salary"]].describe())
