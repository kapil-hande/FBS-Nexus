INSERT INTO jobs (job_id, job_title, min_salary, max_salary)
SELECT 5, 'HR Manager', 8000, 15000
FROM dual
WHERE NOT EXISTS
(
SELECT * FROM jobs WHERE job_id = 5
);