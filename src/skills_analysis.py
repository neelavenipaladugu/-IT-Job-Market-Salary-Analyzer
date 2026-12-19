
import pandas as pd

# Load dataset
df = pd.read_csv("data/processed/final_cleaned_jobs.csv")

# Display all columns
print("DATASET COLUMNS:")
print(df.columns.tolist())

# Display first 5 rows
print("\nFIRST 5 ROWS:")
print(df.head())
