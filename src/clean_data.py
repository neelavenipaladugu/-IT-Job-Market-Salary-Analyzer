
import pandas as pd

# Load original dataset
df = pd.read_csv("data/processed/cleaned_data_analyst_jobs_india.csv")

# Remove duplicate rows
df = df.drop_duplicates()

# Remove duplicate job IDs, if any
df = df.drop_duplicates(subset=["job_id"])

# Standardize column names
df.columns = df.columns.str.strip().str.lower()

# Remove extra spaces from text columns
text_columns = df.select_dtypes(include=["str"]).columns

for col in text_columns:
    df[col] = df[col].str.strip()

# Save cleaned dataset
df.to_csv("data/processed/final_cleaned_jobs.csv", index=False)

print("Data cleaning completed successfully!")
print("Final dataset shape:", df.shape)
print("File saved successfully!")
