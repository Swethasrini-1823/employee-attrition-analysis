-- =====================================================================
-- Phase 3: Data Understanding  -  first look at the data
-- =====================================================================
USE hr_analytics;

-- 1. Look at the first 10 rows
SELECT * FROM employees LIMIT 10;

-- 2. How many employees in total?
SELECT COUNT(*) AS total_employees FROM employees;

-- 3. Target balance: how many left vs stayed?
SELECT Attrition,
       COUNT(*) AS employees,
       ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM employees), 2) AS pct
FROM employees
GROUP BY Attrition;

-- 4. Check for missing values in key columns (all should be 0)
SELECT
    SUM(CASE WHEN Age IS NULL THEN 1 ELSE 0 END)             AS null_age,
    SUM(CASE WHEN Attrition IS NULL THEN 1 ELSE 0 END)       AS null_attrition,
    SUM(CASE WHEN Department IS NULL THEN 1 ELSE 0 END)      AS null_department,
    SUM(CASE WHEN MonthlyIncome IS NULL THEN 1 ELSE 0 END)   AS null_income,
    SUM(CASE WHEN JobSatisfaction IS NULL THEN 1 ELSE 0 END) AS null_job_sat
FROM employees;

-- 5. Duplicate employee numbers? (should return no rows)
SELECT EmployeeNumber, COUNT(*) AS cnt
FROM employees
GROUP BY EmployeeNumber
HAVING COUNT(*) > 1;

-- 6. Columns that have only one value (useless for analysis)
SELECT COUNT(DISTINCT EmployeeCount) AS employeecount_values,
       COUNT(DISTINCT Over18)        AS over18_values,
       COUNT(DISTINCT StandardHours) AS standardhours_values
FROM employees;

-- 7. Basic statistics of numeric columns
SELECT MIN(Age) AS min_age, MAX(Age) AS max_age, ROUND(AVG(Age), 1) AS avg_age,
       MIN(MonthlyIncome) AS min_income, MAX(MonthlyIncome) AS max_income,
       ROUND(AVG(MonthlyIncome), 0) AS avg_income,
       ROUND(AVG(YearsAtCompany), 1) AS avg_years_at_company
FROM employees;

-- 8. Employees per department
SELECT Department, COUNT(*) AS employees
FROM employees
GROUP BY Department
ORDER BY employees DESC;
