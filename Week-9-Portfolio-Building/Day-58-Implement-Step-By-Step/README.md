
**Day 58 – Implement Step by Step (Part 2)**

**Project:** AWS Disaster Recovery Drill Simulator

**Objective**

Implement backup, restoration, recovery measurements, and a frontend dashboard.

**Features Implemented**

- Created JSON backups of disaster recovery drill records.
- Stored backup details in MySQL.
- Implemented a restore API using saved backup files.
- Simulated application failures.
- Calculated Recovery Time Objective (RTO).
- Calculated Recovery Point Objective (RPO).
- Built a React dashboard using Vite.
- Connected the React frontend to the Flask backend.
- Displayed drill history, status, RTO, and RPO.

**Technology Stack**

- Python and Flask
- React and Vite
- MySQL
- HTML and CSS
- REST API

**Testing Results**

- Created multiple recovery drills.
- Successfully generated JSON backups.
- Simulated application failures.
- Restored drills successfully.
- Verified recovery status and RTO/RPO values.
- Tested the complete workflow through the frontend dashboard.

**Sample Recovery Results**

| Drill | Status | RTO | RPO |
|---|---|---|---|
| Drill 2 | Recovered | 19 seconds | 17 seconds |
| Drill 3 | Recovered | 52 seconds | 29 seconds |

**Outcome**

Implemented and tested a local disaster recovery simulation with backup creation, failure simulation, restoration, recovery measurements, and a React dashboard.

**Note**

This project currently demonstrates local recovery of saved drill records. AWS S3 and CloudWatch integration remain optional future enhancements.
