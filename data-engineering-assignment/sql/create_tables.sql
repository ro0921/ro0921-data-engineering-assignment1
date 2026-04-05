-- This file contains analytical queries used to extract insights 
-- from the cleaned employee dataset stored in PostgreSQL.

CREATE TABLE employees_clean (
    employee_id INTEGER PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    email_domain VARCHAR(50),
    hire_date DATE NOT NULL,
    job_title VARCHAR(100),
    department VARCHAR(50),
    salary DECIMAL(10,2),
    salary_band VARCHAR(20),
    manager_id INTEGER,
    address TEXT,
    city VARCHAR(50),
    state VARCHAR(2),
    zip_code VARCHAR(10),
    birth_date DATE,
    age INTEGER,
    tenure_years DECIMAL(3,1),
    status VARCHAR(20) DEFAULT 'Active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-- ============================================
-- ANALYTICAL QUERIES FOR EMPLOYEE DATA
-- ============================================


-- 1. Average Salary per Department
-- Purpose: Helps understand salary distribution across departments
SELECT 
    department, 
    AVG(salary) AS avg_salary
FROM employees_clean
GROUP BY department
ORDER BY avg_salary DESC;


-- 2. Employee Count by Salary Band
-- Purpose: Shows workforce distribution (Junior, Mid, Senior)
SELECT 
    salary_band, 
    COUNT(*) AS total_employees
FROM employees_clean
GROUP BY salary_band
ORDER BY total_employees DESC;


-- 3. Top 5 Highest Paid Employees
-- Purpose: Identify highest earners in the organization
SELECT 
    full_name, 
    department,
    salary
FROM employees_clean
ORDER BY salary DESC
LIMIT 5;


-- 4. Employees per Department
-- Purpose: Understand department size and distribution
SELECT 
    department, 
    COUNT(*) AS total_employees
FROM employees_clean
GROUP BY department
ORDER BY total_employees DESC;


-- 5. Employees per City
-- Purpose: Analyze geographic distribution of employees
SELECT 
    city, 
    COUNT(*) AS total_employees
FROM employees_clean
GROUP BY city
ORDER BY total_employees DESC;


-- 6. Average Tenure by Department
-- Purpose: Understand employee retention across departments
SELECT 
    department,
    AVG(tenure_years) AS avg_tenure
FROM employees_clean
GROUP BY department
ORDER BY avg_tenure DESC;


-- 7. Employees with Highest Tenure
-- Purpose: Identify most experienced employees
SELECT 
    full_name,
    department,
    tenure_years
FROM employees_clean
ORDER BY tenure_years DESC
LIMIT 5;


-- 8. Age Distribution Analysis
-- Purpose: Analyze workforce age demographics
SELECT 
    CASE 
        WHEN age < 25 THEN 'Under 25'
        WHEN age BETWEEN 25 AND 40 THEN '25-40'
        WHEN age BETWEEN 41 AND 60 THEN '41-60'
        ELSE '60+'
    END AS age_group,
    COUNT(*) AS total_employees
FROM employees_clean
GROUP BY age_group
ORDER BY total_employees DESC;


-- 9. Email Domain Distribution
-- Purpose: Identify common email providers/domains
SELECT 
    email_domain,
    COUNT(*) AS total_users
FROM employees_clean
GROUP BY email_domain
ORDER BY total_users DESC;


-- 10. Manager-wise Employee Count
-- Purpose: Analyze team size under each manager
SELECT 
    manager_id,
    COUNT(*) AS team_size
FROM employees_clean
GROUP BY manager_id
ORDER BY team_size DESC;


-- 11. Employees with Missing Optional Data
-- Purpose: Data quality check for incomplete records
SELECT *
FROM employees_clean
WHERE address IS NULL
   OR city IS NULL
   OR state IS NULL;


-- 12. Salary Distribution Insights
-- Purpose: Get min, max, and average salary in one query
SELECT 
    MIN(salary) AS min_salary,
    MAX(salary) AS max_salary,
    AVG(salary) AS avg_salary
FROM employees_clean;


-- 13. Department-wise Salary Summary
-- Purpose: Compare salary trends across departments
SELECT 
    department,
    MIN(salary) AS min_salary,
    MAX(salary) AS max_salary,
    AVG(salary) AS avg_salary
FROM employees_clean
GROUP BY department
ORDER BY avg_salary DESC;


-- 14. Recently Hired Employees (Last 1 Year)
-- Purpose: Identify recent hires in the organization
SELECT 
    full_name,
    hire_date,
    department
FROM employees_clean
WHERE hire_date >= CURRENT_DATE - INTERVAL '1 year'
ORDER BY hire_date DESC;


-- 15. Inactive or Terminated Employees
-- Purpose: Track non-active workforce
SELECT 
    full_name,
    status,
    department
FROM employees_clean
WHERE status <> 'Active';

