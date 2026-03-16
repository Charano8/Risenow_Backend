-- Create the database
CREATE DATABASE IF NOT EXISTS risenow_db;
USE risenow_db;

-- Users table for authentication and profile data
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) NOT NULL UNIQUE,
    email VARCHAR(150) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    identity VARCHAR(255),
    identity_statement TEXT,
    streak INT DEFAULT 0,
    wake_consistency FLOAT DEFAULT 0.0,
    onboarding_complete BOOLEAN DEFAULT FALSE,
    otp VARCHAR(6),
    otp_expiry DATETIME,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Alarms table for synchronization
CREATE TABLE IF NOT EXISTS alarms (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    alarm_time VARCHAR(20) NOT NULL, -- Format "HH:mm"
    period VARCHAR(5) NOT NULL, -- "AM" or "PM"
    label VARCHAR(255),
    schedule VARCHAR(100), -- e.g., "Everyday", "Mon, Tue"
    is_active BOOLEAN DEFAULT TRUE,
    ringtone_name VARCHAR(255),
    ringtone_res_id INT,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Index for faster lookups
CREATE INDEX idx_user_id ON alarms(user_id);
