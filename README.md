# 🇮🇳 India Data Analyst Job Market Analysis

An end-to-end Python Data Analytics project that explores the Indian Data Analyst job market through job postings, salary trends, company hiring patterns, experience requirements, and location-based opportunities.

The project uses Python libraries for data cleaning, analysis, and visualization, along with an interactive Streamlit dashboard to present meaningful insights.

## 🎯 Project Objectives

- Analyze Data Analyst job opportunities across Indian cities.
- Understand salary distributions and disclosed salary trends.
- Compare salaries across different locations.
- Identify companies with the highest number of job postings.
- Analyze experience-level requirements.
- Explore job market patterns through data visualization.
- Build an interactive dashboard for presenting insights.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming and analysis |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Streamlit | Interactive dashboard |
| Git & GitHub | Version control and project hosting |

## 📊 Dataset Overview

The project uses a prepared dataset containing Indian Data Analyst job postings.

**Dataset highlights:**
- Total job postings: 1,456
- Dataset columns: 17
- Companies analyzed: 1,052
- Salary information: Available for a subset of job postings.

The dataset contains information such as job titles, company names, locations, experience requirements, and salary details.

## 🔍 Key Analysis

1. **Salary Analysis:** Understand salary distributions and average disclosed salaries.
2. **Location Analysis:** Compare job opportunities and salary trends across Indian cities.
3. **Company Analysis:** Identify companies with more job postings.
4. **Experience Analysis:** Explore experience requirements for Data Analyst roles.
5. **Job Trends:** Analyze patterns in available job postings.
6. **Skills Analysis:** Practice identifying technical skills using a separately prepared sample dataset.

## 📈 Dashboard Features

- Total job postings.
- Average disclosed base salary.
- Number of hiring companies.
- Top hiring locations.
- Salary distribution charts.
- Experience distribution.
- Top hiring companies.

## 📁 Project Structure

```text
India-Data-Analyst-Job-Market-Analysis/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── load_data.py
│   ├── clean_data.py
│   ├── salary_analysis.py
│   ├── city_salary_analysis.py
│   ├── experience_salary_analysis.py
│   ├── company_analysis.py
│   ├── job_trends_analysis.py
│   └── skills_analysis.py
│
├── dashboard/
│   └── app.py
│
├── outputs/
│   └── charts/
│
├── notebooks/
│
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/neelavenipaladugu/-IT-Job-Market-Salary-Analyzer.git
```

### 2. Navigate to the project folder

```bash
cd -IT-Job-Market-Salary-Analyzer
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install required libraries

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit dashboard

```bash
streamlit run dashboard/app.py
```

The dashboard will open in your browser.

## ⚠️ Limitations

- Salary information is not available for every job posting.
- Analysis depends on the collected dataset.
- Results do not represent the entire Indian job market.
- Skills analysis uses a separately prepared sample dataset and does not represent actual skill demand from the job postings.
- Salary values and units should be interpreted according to the original dataset documentation.

## 🚀 Future Enhancements

- Integrate updated job market datasets.
- Add more interactive dashboard filters.
- Expand technical skills analysis using actual job descriptions.
- Include additional job roles and experience levels.
- Develop predictive salary analysis using Machine Learning.

## 👩‍💻 Author

**Neelaveni Paladugu**

Python | Data Analytics | Pandas | NumPy | Data Visualization

---

⭐ If you find this project useful, consider giving the repository a star!

## 📸 Dashboard Visualizations

### 1. Top 10 Job Locations
![Top Job Locations](screenshots/top_job_locations.png)

### 2. Salary Distribution
![Salary Distribution](screenshots/salary_distribution.png)

### 3. Top 10 Hiring Companies
![Top Hiring Companies](screenshots/top_hiring_companies.png)

### 4. Experience Requirements
![Experience Requirements](screenshots/experience_requirements.png)
