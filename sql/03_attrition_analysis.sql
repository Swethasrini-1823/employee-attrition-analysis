-- =====================================================================
-- Phase 5: Exploratory Data Analysis in SQL
-- Business questions about why employees leave
-- =====================================================================
USE hr_analytics;

-- Q1. Overall attrition rate
SELECT COUNT(*) AS total_employees,
       SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
       ROUND(100.0 * SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS attrition_rate_pct
FROM employees;

-- Q2. Which departments have the highest attrition?
SELECT Department,
       COUNT(*) AS total,
       SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS left_count,
       ROUND(100.0 * SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS attrition_rate_pct
FROM employees
GROUP BY Department
ORDER BY attrition_rate_pct DESC;

-- Q3. Which job roles have the highest attrition?
SELECT JobRole,
       COUNT(*) AS total,
       SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS left_count,
       ROUND(100.0 * SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS attrition_rate_pct
FROM employees
GROUP BY JobRole
ORDER BY attrition_rate_pct DESC;

-- Q4. Salary: do people who leave earn less?
SELECT Attrition,
       ROUND(AVG(MonthlyIncome), 0) AS avg_monthly_income,
       MIN(MonthlyIncome) AS min_income,
       MAX(MonthlyIncome) AS max_income
FROM employees
GROUP BY Attrition;

-- Q5. Attrition by salary band
SELECT CASE
           WHEN MonthlyIncome < 3000  THEN '1. Below 3k'
           WHEN MonthlyIncome < 6000  THEN '2. 3k-6k'
           WHEN MonthlyIncome < 10000 THEN '3. 6k-10k'
           ELSE '4. 10k+'
       END AS salary_band,
       COUNT(*) AS total,
       ROUND(100.0 * SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS attrition_rate_pct
FROM employees
GROUP BY salary_band
ORDER BY salary_band;

-- Q6. Attrition by age group
SELECT CASE
           WHEN Age < 25 THEN '1. Under 25'
           WHEN Age < 35 THEN '2. 25-34'
           WHEN Age < 45 THEN '3. 35-44'
           ELSE '4. 45+'
       END AS age_group,
       COUNT(*) AS total,
       ROUND(100.0 * SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS attrition_rate_pct
FROM employees
GROUP BY age_group
ORDER BY age_group;

-- Q7. Attrition by job satisfaction (1 = Low, 4 = Very High)
SELECT JobSatisfaction,
       COUNT(*) AS total,
       ROUND(100.0 * SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS attrition_rate_pct
FROM employees
GROUP BY JobSatisfaction
ORDER BY JobSatisfaction;

-- Q8. Attrition by experience (total working years)
SELECT CASE
           WHEN TotalWorkingYears <= 2  THEN '1. 0-2 yrs'
           WHEN TotalWorkingYears <= 5  THEN '2. 3-5 yrs'
           WHEN TotalWorkingYears <= 10 THEN '3. 6-10 yrs'
           ELSE '4. 10+ yrs'
       END AS experience_band,
       COUNT(*) AS total,
       ROUND(100.0 * SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS attrition_rate_pct
FROM employees
GROUP BY experience_band
ORDER BY experience_band;

-- Q9. Does overtime increase attrition?
SELECT OverTime,
       COUNT(*) AS total,
       ROUND(100.0 * SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS attrition_rate_pct
FROM employees
GROUP BY OverTime;

-- Q10. Marital status and attrition
SELECT MaritalStatus,
       COUNT(*) AS total,
       ROUND(100.0 * SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS attrition_rate_pct
FROM employees
GROUP BY MaritalStatus
ORDER BY attrition_rate_pct DESC;

-- Q11. Work-life balance and attrition (1 = Bad, 4 = Best)
SELECT WorkLifeBalance,
       COUNT(*) AS total,
       ROUND(100.0 * SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS attrition_rate_pct
FROM employees
GROUP BY WorkLifeBalance
ORDER BY WorkLifeBalance;

-- Q12. Business travel and attrition
SELECT BusinessTravel,
       COUNT(*) AS total,
       ROUND(100.0 * SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS attrition_rate_pct
FROM employees
GROUP BY BusinessTravel
ORDER BY attrition_rate_pct DESC;

-- Q13. Average profile: leavers vs stayers
SELECT Attrition,
       ROUND(AVG(Age), 1)                     AS avg_age,
       ROUND(AVG(MonthlyIncome), 0)           AS avg_income,
       ROUND(AVG(TotalWorkingYears), 1)       AS avg_experience,
       ROUND(AVG(YearsAtCompany), 1)          AS avg_years_at_company,
       ROUND(AVG(JobSatisfaction), 2)         AS avg_job_satisfaction,
       ROUND(AVG(DistanceFromHome), 1)        AS avg_distance_from_home
FROM employees
GROUP BY Attrition;

-- Q14. Department x OverTime (where is the problem worst?)
SELECT Department, OverTime,
       COUNT(*) AS total,
       ROUND(100.0 * SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS attrition_rate_pct
FROM employees
GROUP BY Department, OverTime
ORDER BY attrition_rate_pct DESC;

-- Q15. Create a reusable VIEW for Power BI with bands already added
CREATE OR REPLACE VIEW vw_employee_bands AS
SELECT e.*,
       CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END AS AttritionFlag,
       CASE WHEN Age < 25 THEN 'Under 25' WHEN Age < 35 THEN '25-34'
            WHEN Age < 45 THEN '35-44' ELSE '45+' END AS AgeGroup,
       CASE WHEN MonthlyIncome < 3000 THEN 'Below 3k' WHEN MonthlyIncome < 6000 THEN '3k-6k'
            WHEN MonthlyIncome < 10000 THEN '6k-10k' ELSE '10k+' END AS SalaryBand,
       CASE WHEN TotalWorkingYears <= 2 THEN '0-2 yrs' WHEN TotalWorkingYears <= 5 THEN '3-5 yrs'
            WHEN TotalWorkingYears <= 10 THEN '6-10 yrs' ELSE '10+ yrs' END AS ExperienceBand
FROM employees e;

SELECT * FROM vw_employee_bands LIMIT 10;
