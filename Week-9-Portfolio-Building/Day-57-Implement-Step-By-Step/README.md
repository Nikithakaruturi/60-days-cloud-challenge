**Day 57 – Implement Step by Step (Part 1)**

**Project:** AWS Disaster Recovery Drill Simulator

**Objective**

Develop the initial Flask backend and connect it to a MySQL database.

**Technology Used**
- Python
- Flask
- MySQL
- MySQL Connector
- Docker (existing MySQL container)

**Implementation Completed**

1. Created the project folder structure.
2. Set up a Python virtual environment.
3. Installed the required Python dependencies.
4. Created the `disaster_recovery_simulator` database.
5. Created the `drills` and `backups` tables.
6. Configured the MySQL database connection using environment variables.
7. Developed Flask API endpoints.

**API Endpoints**

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | Check API and database health |
| POST | `/api/drills` | Create a recovery drill |
| GET | `/api/drills` | Retrieve all drills |
| POST | `/api/drills/{id}/simulate-failure` | Simulate an application failure |

**Practical Testing**

- Verified the Flask API health endpoint.
- Confirmed successful MySQL connectivity.
- Created a recovery drill through the API.
- Retrieved the saved drill from MySQL.
- Simulated an application failure.
- Verified that the drill status and start time were updated.

**Security**

- Stored database credentials in a `.env` file.
- Added `.env` and the Python virtual environment to `.gitignore`.
- Restricted the application database user's privileges to the project database.

**Outcome**

Successfully implemented and tested the initial backend of the AWS Disaster Recovery Drill Simulator, including database connectivity, drill creation, retrieval, and controlled failure simulation.

**Next Step**

Implement backup creation, data restoration, recovery measurements (RTO and RPO), and the frontend dashboard.
