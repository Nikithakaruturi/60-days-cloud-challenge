CREATE DATABASE IF NOT EXISTS disaster_recovery_simulator;

USE disaster_recovery_simulator;

CREATE TABLE IF NOT EXISTS drills (
    id INT AUTO_INCREMENT PRIMARY KEY,
    drill_name VARCHAR(150) NOT NULL,
    failure_type VARCHAR(100) NOT NULL,
    status VARCHAR(50) DEFAULT 'Created',
    started_at DATETIME,
    completed_at DATETIME,
    rto_seconds DECIMAL(10,2),
    rpo_seconds DECIMAL(10,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS backups (
    id INT AUTO_INCREMENT PRIMARY KEY,
    drill_id INT,
    backup_name VARCHAR(150) NOT NULL,
    backup_path VARCHAR(255) NOT NULL,
    backup_time DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (drill_id) REFERENCES drills(id)
);
