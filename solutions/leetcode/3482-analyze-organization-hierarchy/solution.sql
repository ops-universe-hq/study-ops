WITH RECURSIVE paths AS (
 SELECT employee_id AS boss, employee_id AS member_id, salary FROM Employees
 UNION ALL
 SELECT p.boss, e.employee_id, e.salary FROM paths p
 JOIN Employees e ON e.manager_id=p.member_id
), teams AS (
 SELECT boss, COUNT(*)-1 AS team_size, SUM(salary) AS budget FROM paths GROUP BY boss
), levels AS (
 SELECT member_id, COUNT(*) AS lvl FROM paths GROUP BY member_id
)
SELECT e.employee_id,e.employee_name,l.lvl AS level,t.team_size,t.budget
FROM Employees e JOIN teams t ON e.employee_id=t.boss
JOIN levels l ON l.member_id=e.employee_id
ORDER BY l.lvl,t.budget DESC,e.employee_name
