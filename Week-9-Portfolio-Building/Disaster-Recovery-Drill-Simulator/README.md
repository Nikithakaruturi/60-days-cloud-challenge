# AWS Disaster Recovery Drill Simulator

## Project Overview

The AWS Disaster Recovery Drill Simulator is a web-based application that demonstrates disaster recovery concepts through backup creation, failure simulation, and data restoration.

The project helps users understand how applications can recover from unexpected failures and how recovery performance can be measured.

## Problem Statement

Cloud applications may experience unexpected infrastructure failures, service interruptions, and data loss. Organizations need reliable backup and disaster recovery procedures to minimize downtime and protect important data.

This project provides a local simulation of a disaster recovery workflow.

## Project Objectives

- Simulate application failures.
- Create and manage backups.
- Restore application records from backups.
- Calculate Recovery Time Objective (RTO).
- Calculate Recovery Point Objective (RPO).
- Display recovery drill history through a dashboard.
- Understand disaster recovery and cloud reliability concepts.

## Architecture

The application follows a three-layer architecture.

**Architecture Diagram**

```text
          User
           |
           v
   React + Vite Frontend
       (Dashboard)
           |
           v
     Flask REST API
        (Backend)
           |
       +---+---+
       |       |
       v       v
    MySQL    JSON Backup
   Database    Files
       |       |
       +---+---+
           |
           v
    Recovery Workflow
           |
           v
    RTO and RPO Results
```

**Architecture Components**

1. Frontend: React and Vite provide the user interface and recovery dashboard.
2. Backend: Python and Flask handle REST API requests and recovery operations.
3. Database: MySQL stores disaster recovery drill records and backup metadata.
4. Backup Storage: JSON files store copies of drill records locally.

## Technology Stack

- Python
- Flask
- React
- Vite
- MySQL
- HTML and CSS
- REST API
- Git and GitHub
- Docker (previously used in the cloud challenge environment)

## Project Structure

```text
Disaster-Recovery-Drill-Simulator/
├── backend/
│   ├── app.py
│   ├── db.py
│   └── requirements.txt
├── database/
│   └── schema.sql
├── frontend/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
├── backups/
├── .gitignore
└── README.md
```

## Application Workflow

1. Create a disaster recovery drill.
2. Generate a JSON backup of the drill record.
3. Store backup metadata in MySQL.
4. Simulate an application failure.
5. Restore the drill record using the saved backup.
6. Calculate RTO and RPO.
7. Display recovery status and measurements on the dashboard.

## Installation and Setup

**Prerequisites**

- Python
- Node.js and npm
- MySQL
- Git

**Backend Setup**

1. Navigate to the backend directory.

```bash
cd backend
```

2. Create and activate a Python virtual environment.

```bash
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies.

```bash
pip install -r requirements.txt
```

4. Configure database credentials in `backend/.env`.

5. Ensure the MySQL database and tables are created using `database/schema.sql`.

6. Start the Flask backend.

```bash
python app.py
```

The backend runs on:

`http://localhost:5001`

**Frontend Setup**

Open another terminal and navigate to the frontend directory.

```bash
cd frontend
npm install
npm run dev
```

Open the Vite development URL displayed in the terminal, usually:

`http://localhost:5173`

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | Check backend and database health |
| GET | `/api/drills` | List recovery drills |
| POST | `/api/drills` | Create a drill |
| POST | `/api/drills/{id}/backup` | Create a backup |
| POST | `/api/drills/{id}/simulate-failure` | Simulate a failure |
| POST | `/api/drills/{id}/restore` | Restore a drill |

## Recovery Measurements

**Recovery Time Objective (RTO)**

RTO measures the time taken to complete the simulated recovery process.

**Recovery Point Objective (RPO)**

RPO measures the time difference between the backup timestamp and the simulated failure start.

These measurements help demonstrate recovery performance.

## Testing Results

The application was tested locally.

- Successfully created multiple recovery drills.
- Generated JSON backup files.
- Stored backup metadata in MySQL.
- Simulated application failures.
- Restored drill records successfully.
- Verified recovered status through the API.
- Tested the complete workflow through the React dashboard.
- Displayed RTO and RPO measurements.

**Sample Recovery Results**

| Drill | Status | RTO | RPO |
|---|---|---|---|
| Drill 2 | Recovered | 19 seconds | 17 seconds |
| Drill 3 | Recovered | 52 seconds | 29 seconds |

## Learning Outcomes

Through this project, I gained practical experience with:

- Designing a multi-layer web application architecture.
- Developing REST APIs using Flask.
- Connecting a backend application to MySQL.
- Creating and managing backup files.
- Implementing failure simulation and recovery workflows.
- Understanding Recovery Time Objective and Recovery Point Objective.
- Building a frontend dashboard using React.
- Understanding the importance of cloud reliability and disaster recovery planning.

## Implemented Features

The following features are currently implemented and tested locally:

- Disaster recovery drill creation.
- JSON backup generation.
- Backup metadata storage in MySQL.
- Application failure simulation.
- Restoration of saved drill records.
- RTO and RPO calculations.
- React-based recovery dashboard.

## Future Enhancements

The following features are planned for future development and are not currently implemented:

- AWS S3 integration for cloud backup storage.
- AWS EC2 deployment for application hosting.
- AWS CloudWatch integration for monitoring.
- Automated backup scheduling.
- Additional disaster recovery scenarios.
- Infrastructure provisioning using Terraform.
- Authentication and access control.

## Limitations

- The current application runs in a local development environment.
- Recovery restores saved drill records rather than performing a complete database disaster recovery.
- AWS services are not currently integrated.
- RTO and RPO values represent measurements from the local simulation.

## Conclusion

The AWS Disaster Recovery Drill Simulator demonstrates fundamental disaster recovery concepts through backup creation, failure simulation, restoration, and recovery performance measurement.

This project provides a foundation for exploring cloud infrastructure, reliability engineering, backup strategies, and disaster recovery using AWS services in future enhancements.
