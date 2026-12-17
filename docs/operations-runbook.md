# Operations Runbook

## Health check
Call `GET /health` on employee-portal-api. Expected response contains `status: ok`.

## Common support checks
1. Confirm the API process is running.
2. Check database connectivity using the configured `EMPLOYEE_DB_URL` secret reference.
3. Check the `leave-notifications` queue depth.
4. Confirm notification-worker is consuming messages.

## Restart guidance
Restart only the affected service after checking logs and active requests.
Do not restart PostgreSQL as a first-line response to an application issue.

## Escalation
Escalate persistent database connection failures to the database operations team.
Escalate a growing notification queue to the worker support owner.
