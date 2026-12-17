# Employee Portal — Transition Accelerator Demo

A small synthetic application repository for testing Application Transition Accelerator.
All names, endpoints, incidents, and operational details are fictional.

## Application
Employee Portal is a sample internal web application for viewing employee profiles,
submitting leave requests, and checking leave balances.

## Architecture
- `employee-portal-web`: browser UI
- `employee-portal-api`: REST API
- `employee-db`: PostgreSQL database
- `notification-worker`: sends leave-request notifications
- API calls the database and queues notification work.

## Suggested ingestion
Upload `architecture/employee-portal-architecture.svg` as the architecture diagram.
Connect this repository through your Git connector after creating a GitHub repository
from these files (or use your platform's supported local Git source workflow).

## Suggested discovery checks
Look for the web UI, API, database, notification worker, and their dependencies.
