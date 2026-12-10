CREATE TABLE departments (
    department_id   SERIAL PRIMARY KEY,
    department_name VARCHAR(100) NOT NULL UNIQUE,
    created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE employees (
    employee_id     SERIAL PRIMARY KEY,
    employee_name   VARCHAR(100) NOT NULL,
    email           VARCHAR(150) NOT NULL UNIQUE,
    department_id   INTEGER NOT NULL REFERENCES departments (department_id),
    designation     VARCHAR(100) NOT NULL,
    salary          NUMERIC(12, 2) NOT NULL CHECK (salary > 0),
    joining_date    DATE NOT NULL,
    created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);