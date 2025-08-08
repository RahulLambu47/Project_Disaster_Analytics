

-- Create database if not exists
CREATE DATABASE IF NOT EXISTS disasterdb1;
USE disasterdb1;

-- Create table
CREATE TABLE IF NOT EXISTS canadian_disasters (
    id INT AUTO_INCREMENT PRIMARY KEY,
    event_category VARCHAR(100),
    event_group VARCHAR(100),
    event_subgroup VARCHAR(150),
    event_type VARCHAR(150),
    place VARCHAR(255),
    event_start_date DATE,
    event_end_date DATE,
    comments TEXT,
    fatalities INT,
    injured_infected INT,
    evacuated INT,
    estimated_total_cost DOUBLE,
    normalized_total_cost DOUBLE,
    federal_dfaa_payments DOUBLE,
    provincial_dfaa_payments DOUBLE,
    provincial_department_payments DOUBLE,
    municipal_costs DOUBLE,
    ogd_costs DOUBLE,
    insurance_payments DOUBLE,
    ngo_payments DOUBLE,
    utility_people_affected INT,
    magnitude DOUBLE
);
