**Day 56 – Design the Architecture**

**Project:** AWS Disaster Recovery Drill Simulator

**Objective**

Design the architecture of the Disaster Recovery Drill Simulator and understand how its components communicate to perform backup and recovery operations.

**Architecture Components**

1. **Frontend – React and Vite**
   - Display the disaster recovery dashboard.
   - Start and monitor recovery drills.
   - Display backup status and recovery results.
   - Show RTO and RPO measurements.

2. **Backend – Python and Flask**
   - Provide REST APIs for the frontend.
   - Manage disaster recovery drills.
   - Simulate application failures.
   - Handle backup and restore operations.
   - Calculate RTO and RPO.

3. **Database – MySQL**
   - Store drill information.
   - Store backup metadata.
   - Maintain recovery results and drill history.

4. **Backup Storage**
   - Store backup files locally during initial development.
   - AWS S3 may be integrated later as an optional backup storage service.

**Architecture Flow**

```text
React + Vite Frontend
         |
         | REST API
         v
    Flask Backend
         |
         +------ MySQL Database
         |
         +------ Backup and Restore Manager
                         |
                         v
                  Local Backup Storage
                         |
                         v
                    AWS S3
                  (Optional)
```

**Disaster Recovery Workflow**

1. Create a backup of application data.
2. Start a disaster recovery drill.
3. Simulate an application or data failure.
4. Restore data from the selected backup.
5. Verify that the application is working.
6. Calculate RTO and RPO.
7. Display the recovery results on the dashboard.

**RTO and RPO Design**

- **Recovery Time Objective (RTO):** Measures the time taken to restore service after a simulated failure.
- **Recovery Point Objective (RPO):** Measures the potential data loss in time based on the failure time and latest available recoverable backup.

**Technology Stack**

- Python
- Flask
- React
- Vite
- MySQL
- Docker
- Docker Compose
- AWS S3 (optional integration)
- AWS CloudWatch (optional integration)

**Implementation Approach**

The application will initially run locally using Docker and Docker Compose. Backup creation, failure simulation, and recovery will be tested locally before considering optional AWS integrations.

**Expected Outcome**

A documented architecture and recovery workflow that will guide the step-by-step implementation of the AWS Disaster Recovery Drill Simulator.
