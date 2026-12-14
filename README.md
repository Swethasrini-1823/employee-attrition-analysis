# Employee Attrition Analysis

Analysing why employees leave a company and predicting which employees are at risk of leaving, using **Python, SQL and Power BI**.

**Live demo (risk predictor app):** https://employee-attrition-predictor-c1rs.onrender.com
*(Free hosting: the first visit after a quiet period can take about a minute to wake up.)*

**Presentation:** [presentation/Employee Attrition Analysis - Presentation.pdf](presentation/Employee%20Attrition%20Analysis%20-%20Presentation.pdf)

**Full project report:** [reports/Employee Attrition Analysis - Project Report.pdf](reports/Employee%20Attrition%20Analysis%20-%20Project%20Report.pdf)

![Power BI dashboard - Overview](reports/dashboard/01_overview.png)

## Business problem
Employee attrition costs companies money in hiring, training and lost productivity. HR wants to know:
1. Why do employees leave?
2. Which departments have high attrition?
3. How do salary, age, job satisfaction and experience affect attrition?
4. Which current employees are at risk of leaving?

## Dataset
IBM HR Analytics Employee Attrition dataset: 1,470 employees, 35 columns, 16.1% attrition (237 left).

## Project workflow (data science lifecycle)
| Phase | What was done | Tool | File |
|---|---|---|---|
| 1. Business Understanding | Problem, objectives, success criteria | - | this README |
| 2. Data Collection | Database and table created, CSV loaded | MySQL | `sql/01_create_database_and_table.sql` |
| 3. Data Understanding | Shape, types, target balance, nulls, duplicates | SQL + Python | `sql/02_data_understanding.sql`, `notebooks/01_...ipynb` |
| 4. Data Cleaning & Preparation | Dropped constant columns, encoded target, bands and ratio features | Python | `notebooks/01_...ipynb` |
| 5. Exploratory Data Analysis | 15 SQL business queries, 18 charts | SQL + Python | `sql/03_attrition_analysis.sql`, `notebooks/02_...ipynb` |
| 6. Model Development | Logistic Regression, Random Forest, XGBoost with GridSearchCV | Python | `notebooks/03_...ipynb` |
| 7. Model Evaluation | Recall, precision, F1, ROC-AUC, confusion matrix, threshold tuning, drivers | Python | `notebooks/03_...ipynb` |
| 8. Deployment | Saved model, risk score for every employee, Power BI dashboard, Streamlit app | Python, Power BI, Streamlit | `models/`, `powerbi/`, `app/` |
| 9. Monitoring & Maintenance | Retraining and monitoring plan | - | below |

## Key findings
| Factor | Finding |
|---|---|
| Overtime | **30.5%** attrition with overtime vs **10.4%** without (about 3x) |
| Department | **Sales 20.6%**, HR 19.0%, R&D 13.8% |
| Job role | **Sales Representatives 39.8%**, Lab Technicians 23.9% |
| Salary | Below 3k/month: **28.6%** vs 10k+: 8.9%. Leavers earn ~30% less on average |
| Age | Under 25: **39.2%**, 25-34: 20.2%, 35+: ~10-11% |
| Experience | 0-2 years total experience: **43.9%** |
| Job satisfaction | Low: 22.8% vs Very High: 11.3% |
| Work-life balance | Bad: 31.3% |
| Other | Single employees 25.5%, frequent travellers 24.9% |
| Worst combination | Sales + overtime: **37.5%** |

## Model results (test set, 294 employees never seen in training)
| Model | CV ROC-AUC | Test ROC-AUC | Test Recall (0.5) | Test F1 (0.5) |
|---|---|---|---|---|
| **Logistic Regression** (selected) | **0.831** | **0.814** | 0.681 | 0.492 |
| Random Forest | 0.817 | 0.800 | 0.617 | 0.532 |
| XGBoost | 0.819 | 0.784 | 0.638 | 0.488 |

Final model: Logistic Regression with a recall-focused threshold of 0.58 (tuned with F2 on training data only):
**Accuracy 0.83, Recall 0.64, Precision 0.48, F1 0.55, ROC-AUC 0.81.** It caught 30 of 47 leavers in the test set.

Top drivers from the model: overtime, Laboratory Technician / Sales Representative roles, frequent travel, years since last promotion, low total experience, being single, and having worked at many companies.

## Power BI dashboard
4 pages with a custom theme, Department/Gender slicers synced across pages, page-navigation buttons and an animated Play-axis chart.

| Attrition Drivers | At-Risk Employees |
|---|---|
| ![Drivers](reports/dashboard/02_attrition_drivers.png) | ![At risk](reports/dashboard/03_at_risk_employees.png) |

**Animated View:** press Play and each job-role bubble moves through the age groups (Under 25 to 45+), showing pay rising and attrition falling with age.

![Animated view](reports/dashboard/04_animated_view.png)

## Streamlit risk predictor
Live at https://employee-attrition-predictor-c1rs.onrender.com. Enter an employee's details and get a colour-coded risk score with the factors pushing it up or down.

<img src="reports/app/app_screenshot.png" width="520" alt="Streamlit app">

## Recommendations for HR
1. **Reduce and monitor overtime**, especially in Sales. Add compensation or time off for overtime.
2. **Fix pay for entry-level roles** (below 3k), especially Sales Representatives and Lab Technicians.
3. **Strong onboarding and mentoring for employees in their first 2 years** and under 25.
4. **Regular promotion and career-path reviews**; long gaps since last promotion increase risk.
5. **Limit frequent travel** or rotate it across the team.
6. **Run quarterly satisfaction surveys** and act on low job/environment satisfaction and bad work-life balance.
7. Use the **risk list** in the dashboard for proactive stay interviews with high-risk active employees.

## Monitoring & maintenance plan
- Retrain the model every quarter with new HR data.
- Track recall and ROC-AUC on recent leavers; retrain if recall drops below 0.55.
- Check data drift (e.g. salary, age and overtime distributions vs training data).
- Refresh the Power BI dataset on a schedule.
- Collect HR feedback on whether flagged employees actually left, to improve the model.

## How to run
```bash
pip install -r requirements.txt
jupyter notebook          # run notebooks 01, 02, 03 in order (inside the notebooks folder)
streamlit run app/app.py  # risk predictor app (run from the project folder)
```

**Deployment (Render):** build command `pip install -r requirements.txt`, start command
```bash
streamlit run app/app.py --server.port $PORT --server.address 0.0.0.0
```
Power BI: open `powerbi/attrition_dashboard.pbix` in Power BI Desktop. To rebuild it from scratch, follow `STEP_BY_STEP_GUIDE.md`.

## Project structure
```
employee-attrition-analysis/
├── data/
│   ├── raw/HR-Employee-Attrition.csv
│   └── processed/  employees_clean.csv, employee_risk_scores.csv
├── sql/            01_create_database_and_table.sql, 02_data_understanding.sql, 03_attrition_analysis.sql
├── notebooks/      01_data_understanding_and_cleaning, 02_exploratory_data_analysis, 03_model_development_and_evaluation
├── models/         attrition_model.joblib
├── reports/        project report (PDF), figures/ (21 charts), dashboard/ and app/ screenshots, model_comparison.csv
├── powerbi/        attrition_dashboard.pbix, attrition_powerbi_data.xlsx, attrition_theme.json, dax_measures.txt
├── app/            app.py (Streamlit)
├── requirements.txt (pinned versions)
└── README.md
```
