# India Data Analyst Job Market Analysis

## Project Overview
This project analyzes Data Analyst job postings in India using Python. It explores job locations, salary information, experience requirements, and hiring companies to understand the Indian Data Analyst job market.

## Project Objectives
- Analyze Data Analyst job postings across Indian cities.
- Understand disclosed salary information.
- Compare salary trends across locations.
- Identify companies with the highest number of job postings.
- Explore experience requirements.
- Build an interactive dashboard.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit
- Git and GitHub

## Project Structure
```text
India-Data-Analyst-Job-Market-Analysis/
|
|-- data/
|   |-- raw/
|   |-- processed/
|
|-- src/
|   |-- load_data.py
|   |-- clean_data.py
|   |-- salary_analysis.py
|   |-- city_salary_analysis.py
|   |-- experience_salary_analysis.py
|   |-- company_analysis.py
|   |-- job_trends_analysis.py
|   |-- skills_analysis.py
|
|-- dashboard/
|   |-- app.py
|
|-- outputs/
|   |-- charts/
|
|-- notebooks/
|-- requirements.txt
|-- .gitignore
|-- README.md

## Key Analysis
- Total job postings: 1,456
- Dataset columns: 17
- Companies analyzed: 1,052
- Salary information is available for a subset of job postings.
- Compared job postings across cities and companies.
- Explored salary and experience trends.

## Dashboard Features
- Total job postings
- Average disclosed base salary
- Number of hiring companies
- Top hiring locations
- Salary distribution
- Experience distribution
- Top hiring companies

## How to Run the Project

### 1. Clone the repository
```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the dashboard
```bash
streamlit run dashboard/app.py
```

## Dataset Information
The project uses a pre-cleaned dataset containing Indian Data Analyst job postings.

The dataset includes job titles, company names, experience requirements, salary information, locations, and other job details.

**Note:** The skills analysis uses a separately prepared sample dataset for practice. It does not represent actual skill demand from the job postings.

## Limitations
- Salary information is not available for every job posting.
- The analysis depends on the available dataset.
- Results represent the collected job postings, not the entire Indian job market.
- Salary values and units should be interpreted according to the original dataset documentation.

## Author
Created as a Python Data Analytics project for learning and placement preparation.