# Step-by-Step Guide: Employee Attrition Analysis

This guide assumes you are starting from zero. Follow the steps in order. Each step says what to install, what to click and what you should see.

---

## Step 0: Install the software (one time, ~1 hour)

| Software | Why | Where |
|---|---|---|
| **Anaconda** | Python + Jupyter Notebook in one install | anaconda.com/download (choose your OS) |
| **MySQL Community Server + MySQL Workbench** | SQL database | dev.mysql.com/downloads/installer (Windows: "MySQL Installer", choose *Developer Default*) |
| **Power BI Desktop** | Dashboard (Windows only) | Microsoft Store, search "Power BI Desktop" |
| **Git + GitHub account** (optional, for portfolio) | Upload the project | git-scm.com, github.com |

During MySQL install, set a **root password** and write it down.

**Install the Python libraries:**
1. Unzip the project folder, e.g. to `C:\projects\employee-attrition-analysis`.
2. Open **Anaconda Prompt** (search it in the Start menu).
3. Type these commands:
```
cd C:\projects\employee-attrition-analysis
pip install -r requirements.txt
```

---

## Step 1: Business Understanding (read and understand)

Open `README.md` and read the **Business problem** section. In interviews you should be able to say this in one line:

> "Attrition is expensive, so I analysed HR data to find why employees leave, which departments are worst, and built a model that flags employees at risk so HR can act early."

---

## Step 2: Data Collection (SQL)

1. Open **MySQL Workbench**, then click your local connection and enter your root password.
2. **File > Open SQL Script** and choose `sql/01_create_database_and_table.sql`.
3. Click the **lightning bolt** icon to run it. This creates the `hr_analytics` database and the `employees` table.
4. Load the CSV:
   - On the left panel click the refresh icon next to **SCHEMAS**, expand `hr_analytics` > `Tables`.
   - Right-click **employees**, choose **Table Data Import Wizard**.
   - Browse to `data/raw/HR-Employee-Attrition.csv`, then Next.
   - Choose **Use existing table: hr_analytics.employees**, then Next > Next > Finish.
5. Run `SELECT COUNT(*) FROM employees;` and you should see **1470**.

---

## Step 3: Data Understanding (SQL)

1. Open `sql/02_data_understanding.sql`.
2. Put your cursor on one query and press **Ctrl + Enter** to run just that query. Go through them one by one.
3. What you should see:
   - 1,470 employees
   - 237 left (16.12%), 1,233 stayed (83.88%)
   - No missing values, no duplicates
   - 3 departments: R&D (961), Sales (446), HR (63)

Take screenshots of the important results for your report.

---

## Step 4: Data Cleaning & Preparation (Python)

1. In Anaconda Prompt (inside the project folder) type `jupyter notebook`. A browser tab opens.
2. Open the `notebooks` folder, then `01_data_understanding_and_cleaning.ipynb`.
3. Click **Kernel > Restart & Run All** (or run each cell with **Shift + Enter**). Read the text cells; they explain every step.
4. Result: `data/processed/employees_clean.csv` is created.

---

## Step 5: Exploratory Data Analysis (SQL + Python)

**SQL part:** open `sql/03_attrition_analysis.sql` and run the 15 business questions one by one (Ctrl + Enter). Query 15 creates a view called `vw_employee_bands`.

**Python part:** open `notebooks/02_exploratory_data_analysis.ipynb` and Run All. 18 charts are saved in `reports/figures/`, each with an insight written below it.

The main findings you should remember:
- Overtime: 30.5% vs 10.4% attrition
- Sales department 20.6%; Sales Representatives ~40%
- Salary below 3k: 28.6%
- Under 25: 39.2%; 0-2 years experience: 43.9%
- Low job satisfaction: 22.8%; bad work-life balance: 31.3%

---

## Steps 6 and 7: Model Development & Evaluation (Python)

Open `notebooks/03_model_development_and_evaluation.ipynb` and Run All (takes 1-2 minutes).

What happens inside, in simple words:
1. The data is split 80% train / 20% test.
2. Three models are trained: Logistic Regression, Random Forest and XGBoost. GridSearchCV tries different settings for each.
3. The best model (by cross-validation) is **Logistic Regression**.
4. The decision threshold is tuned to **0.58** to catch more leavers.
5. Final test results: **Recall 0.64, Precision 0.48, F1 0.55, ROC-AUC 0.81**. It caught 30 of 47 leavers.
6. Every employee gets a **RiskScore**, a **RiskLevel** (High/Medium/Low) and their **TopRiskReasons**.

**Why not accuracy?** Only 16% left. A useless model that always says "stays" gets 84% accuracy, so we use recall, F1 and ROC-AUC instead.

Files created: `models/attrition_model.joblib`, `data/processed/employee_risk_scores.csv`, `powerbi/attrition_powerbi_data.xlsx`.

---

## Step 8: Deployment

### 8a. Power BI dashboard (~2-3 hours)

**Load the data**
1. Open Power BI Desktop and choose **Get data > Excel workbook**, then select `powerbi/attrition_powerbi_data.xlsx`.
2. Tick **Employees** (and DepartmentSummary, ModelComparison if you like), then **Load**.

**Add measures**
1. In the right panel click the **Employees** table.
2. **Home > New measure**, paste one measure from `powerbi/dax_measures.txt`, press Enter. Repeat for each measure.
3. For `Attrition Rate` and `Avg Risk Score`, select the measure, then **Measure tools > Format: Percentage**.

**Sort the bands correctly**
The Excel file already has sort columns (AgeGroupSort, SalaryBandSort, ExperienceBandSort, JobSatisfactionSort, RiskLevelSort).
1. Click the `AgeGroup` column in the Data pane, then **Column tools > Sort by column > AgeGroupSort**.
2. Repeat for SalaryBand, ExperienceBand, JobSatisfactionLabel and RiskLevel.

**Page 1: Overview**

| Visual | Settings |
|---|---|
| 4 **Card** visuals | Total Employees, Employees Left, Attrition Rate, Avg Monthly Income |
| **Donut chart** | Legend: Attrition; Values: Total Employees |
| **Clustered bar chart** | Y-axis: Department; X-axis: Attrition Rate |
| **Clustered bar chart** | Y-axis: JobRole; X-axis: Attrition Rate (sort descending) |
| **Slicers** | Department, Gender, OverTime |

**Page 2: Attrition Drivers**

| Visual | Settings |
|---|---|
| Column chart | X: SalaryBand; Y: Attrition Rate |
| Column chart | X: AgeGroup; Y: Attrition Rate |
| Column chart | X: ExperienceBand; Y: Attrition Rate |
| Column chart | X: JobSatisfactionLabel; Y: Attrition Rate |
| Clustered column chart | X: Department; Legend: OverTime; Y: Attrition Rate |
| Bar chart | Y: MaritalStatus or BusinessTravel; X: Attrition Rate |

**Page 3: At-Risk Employees**

| Visual | Settings |
|---|---|
| Card | High Risk Active Employees |
| Donut chart | Legend: RiskLevel; Values: Total Employees |
| Bar chart | Y: Department; X: Avg Risk Score |
| **Table** | EmployeeNumber, Department, JobRole, MonthlyIncome, OverTime, RiskPercent, RiskLevel, TopRiskReasons |

For the table: in the **Filters** pane set **Attrition = No** (we only care about people still working), sort by RiskPercent descending, and add **conditional formatting** on RiskPercent (**Background color**, red for high).

**Make it look professional**
- **View > Themes**: pick one simple theme. Use red for "left/risk" and blue for "stayed".
- Add a title text box on each page.
- Keep visuals aligned (Format > Align).
- **File > Save as** `powerbi/attrition_dashboard.pbix`, and take screenshots of each page into `reports/`.

### 8b. Streamlit app (bonus)
In Anaconda Prompt, inside the project folder:
```
streamlit run app/app.py
```
A browser page opens. Enter employee details and click **Predict attrition risk**. You get the risk % and the main factors. Take a screenshot for your report.

---

## Step 9: Monitoring & Maintenance
You can't run real monitoring on a portfolio project, so explain the plan (already written in the README):
- Retrain every quarter
- Watch recall and data drift
- Scheduled Power BI refresh
- HR feedback loop

---

## Step 10: Present the project

**GitHub**
1. Create a new repository called `employee-attrition-analysis` on github.com.
2. Click **Add file > Upload files**, drag in the whole project folder, then **Commit**.
3. Add your dashboard screenshots so they show in the README.

**Report (PDF):** use these sections: Problem, Data, Method (the 9 phases), Key findings (charts), Model results, Dashboard screenshots, Recommendations, Conclusion. You can copy the tables from the README.

**Interview questions to prepare**

| Question | Short answer |
|---|---|
| Why Logistic Regression? | Best cross-validation AUC, and it's explainable: HR can see why someone is at risk. |
| How did you handle imbalance? | `class_weight='balanced'`, stratified split, judged by recall/F1/AUC, tuned the threshold. |
| Why threshold 0.58? | Maximised F2 on training data, because missing a leaver costs more than a false alarm. |
| Biggest driver? | Overtime: about 3x higher attrition. |
| What would you improve? | More data (exit interviews, performance trends), SHAP explanations, cost-based threshold. |

---

## Checklist
- [ ] Software installed
- [ ] SQL table loaded (1470 rows)
- [ ] SQL queries run and screenshots taken
- [ ] Notebook 01 run
- [ ] Notebook 02 run (18 charts)
- [ ] Notebook 03 run (model + Excel file)
- [ ] Power BI dashboard (3 pages) saved
- [ ] Streamlit app tested
- [ ] GitHub repo uploaded
- [ ] Report PDF written
