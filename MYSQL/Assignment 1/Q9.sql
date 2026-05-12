CREATE TABLE department_managers (
    department_id DECIMAL(4,0) NOT NULL,
    manager_id DECIMAL(6,0) NOT NULL,
    manager_name VARCHAR(50) NOT NULL,
    PRIMARY KEY (department_id, manager_id)
);

ALTER TABLE employees
ADD CONSTRAINT fk_dept_manager
FOREIGN KEY (department_id, manager_id)
REFERENCES department_managers(department_id, manager_id);