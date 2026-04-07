-- Create Database
CREATE DATABASE IF NOT EXISTS audioshield_db;

-- Use Database
USE audioshield_db;

-- Create Users Table
CREATE TABLE IF NOT EXISTS users (
    user_id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create Audio Files Table
CREATE TABLE IF NOT EXISTS audio_files (
    audio_id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    file_name VARCHAR(255) NOT NULL,
    uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- Create Results Table
CREATE TABLE IF NOT EXISTS results (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    audio_id INT NOT NULL,
    prediction VARCHAR(50) NOT NULL, -- e.g., "FAKE", "REAL"
    confidence DECIMAL(5,2) NOT NULL, -- e.g., 98.75
    processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
    FOREIGN KEY (audio_id) REFERENCES audio_files(audio_id) ON DELETE CASCADE
);

-- Optional: Insert a sample user for testing (replace with desired values)
-- INSERT INTO users (username, email, password) VALUES ('testuser', 'test@example.com', 'password123');
