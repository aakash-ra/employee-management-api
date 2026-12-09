--real sample data departments

INSERT INTO departments (department_id, department_name) VALUES (1, 'IT');
INSERT INTO departments (department_id, department_name) VALUES (2, 'Talent Acquisition');
INSERT INTO departments (department_id, department_name) VALUES (3, 'Finance');
INSERT INTO departments (department_id, department_name) VALUES (4, 'Marketing');
INSERT INTO departments (department_id, department_name) VALUES (5, 'Operations');



--real sample data employees

INSERT INTO employees (employee_id, employee_name, email, department_id, designation, salary, joining_date) VALUES (1, 'Neel Joshi', 'neel.joshi@example.com', 1, 'Software Engineer', 65000.00, '2022-03-15');
INSERT INTO employees (employee_id, employee_name, email, department_id, designation, salary, joining_date) VALUES (2, 'Rahul Verma', 'rahul.verma@example.com', 1, 'Data Analyst', 72000.00, '2020-11-20');
INSERT INTO employees (employee_id, employee_name, email, department_id, designation, salary, joining_date) VALUES (3, 'Amit Trivedi', 'amit.trivedi@example.com', 1, 'DevOps Engineer', 80000.00, '2019-05-27');
INSERT INTO employees (employee_id, employee_name, email, department_id, designation, salary, joining_date) VALUES (4, 'Akash Patel', 'akash.patel@example.com', 1, 'QA Engineer', 48000.00, '2023-06-05');
INSERT INTO employees (employee_id, employee_name, email, department_id, designation, salary, joining_date) VALUES (5, 'Isha Rana', 'isha.rana@example.com', 1, 'Backend Developer', 68000.00, '2021-08-16');
INSERT INTO employees (employee_id, employee_name, email, department_id, designation, salary, joining_date) VALUES (6, 'Dev Pandya', 'dev.pandya@example.com', 1, 'Frontend Developer', 62000.00, '2022-12-01');
INSERT INTO employees (employee_id, employee_name, email, department_id, designation, salary, joining_date) VALUES (7, 'Priya Desai', 'priya.desai@example.com', 2, 'HR Manager', 58000.00, '2021-07-01');
INSERT INTO employees (employee_id, employee_name, email, department_id, designation, salary, joining_date) VALUES (8, 'Meera Nair', 'meera.nair@example.com', 2, 'Recruiter', 42000.00, '2023-02-13');
INSERT INTO employees (employee_id, employee_name, email, department_id, designation, salary, joining_date) VALUES (9, 'Kabir Singh', 'kabir.singh@example.com', 2, 'HR Executive', 38000.00, '2024-01-08');
INSERT INTO employees (employee_id, employee_name, email, department_id, designation, salary, joining_date) VALUES (10, 'Sneha Kapoor', 'sneha.kapoor@example.com', 3, 'Accountant', 54000.00, '2023-01-09');
INSERT INTO employees (employee_id, employee_name, email, department_id, designation, salary, joining_date) VALUES (11, 'Kavya Menon', 'kavya.menon@example.com', 3, 'Financial Analyst', 61000.00, '2022-09-12');
INSERT INTO employees (employee_id, employee_name, email, department_id, designation, salary, joining_date) VALUES (12, 'Rohan Shah', 'rohan.shah@example.com', 3, 'Finance Manager', 90000.00, '2018-04-23');
INSERT INTO employees (employee_id, employee_name, email, department_id, designation, salary, joining_date) VALUES (13, 'Diya Mehta', 'diya.mehta@example.com', 3, 'Auditor', 52000.00, '2021-10-04');
INSERT INTO employees (employee_id, employee_name, email, department_id, designation, salary, joining_date) VALUES (14, 'Aarav Joshi', 'aarav.joshi@example.com', 4, 'Marketing Executive', 36000.00, '2024-03-18');
INSERT INTO employees (employee_id, employee_name, email, department_id, designation, salary, joining_date) VALUES (15, 'Sana Khan', 'sana.khan@example.com', 4, 'Marketing Manager', 75000.00, '2019-09-30');
INSERT INTO employees (employee_id, employee_name, email, department_id, designation, salary, joining_date) VALUES (16, 'Vikram Chauhan', 'vikram.chauhan@example.com', 4, 'Account Manager', 57000.00, '2022-05-09');
INSERT INTO employees (employee_id, employee_name, email, department_id, designation, salary, joining_date) VALUES (17, 'Pooja Bhatt', 'pooja.bhatt@example.com', 4, 'Business Developer', 46000.00, '2023-07-24');
INSERT INTO employees (employee_id, employee_name, email, department_id, designation, salary, joining_date) VALUES (18, 'Nikhil Sharma', 'nikhil.sharma@example.com', 5, 'Operations Manager', 78000.00, '2018-11-12');
INSERT INTO employees (employee_id, employee_name, email, department_id, designation, salary, joining_date) VALUES (19, 'Tanvi Gupta', 'tanvi.gupta@example.com', 5, 'Logistics Executive', 34000.00, '2024-02-19');
INSERT INTO employees (employee_id, employee_name, email, department_id, designation, salary, joining_date) VALUES (20, 'Harsh Thakkar', 'harsh.thakkar@example.com', 5, 'Operations Analyst', 50000.00, '2022-06-27');




SELECT setval(pg_get_serial_sequence('departments', 'department_id'), (SELECT MAX(department_id) FROM departments));
SELECT setval(pg_get_serial_sequence('employees', 'employee_id'), (SELECT MAX(employee_id) FROM employees));