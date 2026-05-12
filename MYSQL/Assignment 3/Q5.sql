UPDATE employees
SET email = 'not available'
WHERE department_id = 80
AND commission_pct < 0.20;