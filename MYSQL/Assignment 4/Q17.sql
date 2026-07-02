select last_name,job_id,salary 
from employees where job_id in
 ("IT_PROG","SH_CLERK") and 
 salary not in (45000,10000,15000);