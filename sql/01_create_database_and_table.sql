-- =====================================================================
-- Employee Attrition Analysis
-- Phase 2: Data Collection  -  create the database and the table
-- Database: MySQL 8 (run in MySQL Workbench)
-- =====================================================================

CREATE DATABASE IF NOT EXISTS hr_analytics;
USE hr_analytics;

DROP TABLE IF EXISTS employees;

CREATE TABLE employees (
    Age                       INT,
    Attrition                 VARCHAR(3),     -- 'Yes' = left the company, 'No' = stayed
    BusinessTravel            VARCHAR(30),
    DailyRate                 INT,
    Department                VARCHAR(40),
    DistanceFromHome          INT,
    Education                 INT,            -- 1 Below College, 2 College, 3 Bachelor, 4 Master, 5 Doctor
    EducationField            VARCHAR(30),
    EmployeeCount             INT,
    EmployeeNumber            INT PRIMARY KEY,
    EnvironmentSatisfaction   INT,            -- 1 Low, 2 Medium, 3 High, 4 Very High
    Gender                    VARCHAR(10),
    HourlyRate                INT,
    JobInvolvement            INT,            -- 1 Low ... 4 Very High
    JobLevel                  INT,            -- 1 (junior) ... 5 (senior)
    JobRole                   VARCHAR(40),
    JobSatisfaction           INT,            -- 1 Low ... 4 Very High
    MaritalStatus             VARCHAR(15),
    MonthlyIncome             INT,
    MonthlyRate               INT,
    NumCompaniesWorked        INT,
    Over18                    VARCHAR(3),
    OverTime                  VARCHAR(3),
    PercentSalaryHike         INT,
    PerformanceRating         INT,            -- 3 Excellent, 4 Outstanding
    RelationshipSatisfaction  INT,            -- 1 Low ... 4 Very High
    StandardHours             INT,
    StockOptionLevel          INT,
    TotalWorkingYears         INT,
    TrainingTimesLastYear     INT,
    WorkLifeBalance           INT,            -- 1 Bad, 2 Good, 3 Better, 4 Best
    YearsAtCompany            INT,
    YearsInCurrentRole        INT,
    YearsSinceLastPromotion   INT,
    YearsWithCurrManager      INT
);

-- ---------------------------------------------------------------------
-- LOAD THE CSV
-- Easiest way: in MySQL Workbench, right-click the "employees" table
--   -> Table Data Import Wizard -> choose data/raw/HR-Employee-Attrition.csv
--   -> "Use existing table" -> Next until finished.
--
-- Alternative (command line): change the path below to where the file is
-- on your computer, then run it. Needs local_infile turned on.
-- ---------------------------------------------------------------------
-- SET GLOBAL local_infile = 1;
-- LOAD DATA LOCAL INFILE 'C:/projects/employee-attrition-analysis/data/raw/HR-Employee-Attrition.csv'
-- INTO TABLE employees
-- FIELDS TERMINATED BY ',' ENCLOSED BY '"'
-- LINES TERMINATED BY '\n'
-- IGNORE 1 ROWS;

-- Check: should return 1470
SELECT COUNT(*) AS total_rows FROM employees;
