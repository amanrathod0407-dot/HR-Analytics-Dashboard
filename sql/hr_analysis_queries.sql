-- =====================================
-- HR ANALYTICS DASHBOARD SQL ANALYSIS
-- =====================================


-- 1. Total Employees

SELECT 
COUNT(*) AS Total_Employees
FROM employees;



-- 2. Overall Attrition Count

SELECT 
Attrition,
COUNT(*) AS Employee_Count
FROM employees
GROUP BY Attrition;



-- 3. Attrition Rate

SELECT
ROUND(
(SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END)*100.0)
/
COUNT(*),2
) AS Attrition_Rate
FROM employees;



-- 4. Department Wise Employee Count

SELECT
Department,
COUNT(*) AS Total_Employees
FROM employees
GROUP BY Department
ORDER BY Total_Employees DESC;



-- 5. Department Wise Attrition

SELECT
Department,
Attrition,
COUNT(*) AS Employee_Count
FROM employees
GROUP BY Department, Attrition
ORDER BY Department;



-- 6. Job Role Wise Attrition

SELECT
JobRole,
COUNT(*) AS Attrition_Count
FROM employees
WHERE Attrition='Yes'
GROUP BY JobRole
ORDER BY Attrition_Count DESC;



-- 7. Average Salary By Department

SELECT
Department,
ROUND(AVG(MonthlyIncome),2) AS Average_Salary
FROM employees
GROUP BY Department;



-- 8. Overtime Impact On Attrition

SELECT
OverTime,
Attrition,
COUNT(*) AS Employee_Count
FROM employees
GROUP BY OverTime, Attrition;



-- 9. Age Group Analysis

SELECT
CASE
WHEN Age < 30 THEN 'Young'
WHEN Age BETWEEN 30 AND 45 THEN 'Mid Age'
ELSE 'Senior'
END AS Age_Group,

COUNT(*) AS Employees

FROM employees

GROUP BY Age_Group;



-- 10. Experience vs Attrition

SELECT
YearsAtCompany,
Attrition,
COUNT(*) AS Employee_Count

FROM employees

GROUP BY YearsAtCompany, Attrition

ORDER BY YearsAtCompany;



-- 11. Job Satisfaction Impact

SELECT
JobSatisfaction,
Attrition,
COUNT(*) AS Employee_Count

FROM employees

GROUP BY JobSatisfaction, Attrition;



-- 12. Top Paid Job Roles

SELECT
JobRole,
ROUND(AVG(MonthlyIncome),2) AS Avg_Salary

FROM employees

GROUP BY JobRole

ORDER BY Avg_Salary DESC;



-- 13. Gender Wise Attrition

SELECT
Gender,
Attrition,
COUNT(*) AS Employee_Count

FROM employees

GROUP BY Gender, Attrition;



-- 14. Business Travel Impact

SELECT
BusinessTravel,
Attrition,
COUNT(*) AS Employee_Count

FROM employees

GROUP BY BusinessTravel, Attrition;