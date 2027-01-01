CREATE DATABASE IF NOT EXISTS job_tracker;
USE job_tracker;
CREATE TABLE IF NOT EXISTS applications (
    id INT AUTO_INCREMENT PRIMARY KEY,
    company VARCHAR(100) NOT NULL,
    `role` VARCHAR(100) NOT NULL,
    `status` VARCHAR(30) DEFAULT 'Applied'
);
