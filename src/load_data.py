
import pandas as pd

df = pd.read_csv("data/processed/cleaned_data_analyst_jobs_india.csv")

print("FIRST 5 ROWS:")
print(df.head())

print("\nDATASET SHAPE:")
print(df.shape)

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

print("\nDATASET INFORMATION:")
df.info()

print("\nMISSING VALUES:")
print(df.isnull().sum())


# Top 10 cities with most job postings
print("\nTOP 10 CITIES:")
print(df["primary_city"].value_counts().head(10))

# Top 10 companies with most job postings
print("\nTOP 10 COMPANIES:")
print(df["company"].value_counts().head(10))

# Experience statistics
print("\nEXPERIENCE STATISTICS:")
print(df[["min_exp", "max_exp"]].describe())


# Check duplicate records

print("\nDUPLICATE ROWS:")
print(df.duplicated().sum())

# Check duplicate job IDs
print("\nDUPLICATE JOB IDs:")
print(df["job_id"].duplicated().sum())

# Check salary disclosure
print("\nSALARY DISCLOSURE:")
print(df["is_salary_disclosed"].value_counts())

# Check unique cities
print("\nNUMBER OF UNIQUE CITIES:")
print(df["primary_city"].nunique())
