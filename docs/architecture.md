# Architecture Notes

1. Employees access the Employee Portal web UI through a browser.
2. The web UI calls the Employee Portal API over HTTPS.
3. The API reads and writes employee and leave-request data in PostgreSQL (`employee-db`).
4. The API places notification messages on the `leave-notifications` queue.
5. `notification-worker` consumes messages and sends notifications.

## Dependencies
- employee-portal-web -> employee-portal-api
- employee-portal-api -> employee-db
- employee-portal-api -> leave-notifications queue
- notification-worker -> leave-notifications queue
