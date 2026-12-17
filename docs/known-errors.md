# Known Errors and Troubleshooting

## EMP-101 — Employee profile lookup returns HTTP 500
Symptoms: profile page fails to load.
Possible cause: employee-portal-api cannot connect to employee-db.
Checks: inspect API logs and validate database connectivity.
Workaround: retry after database connectivity is restored. Escalate persistent failures.

## EMP-205 — Leave notification delayed
Symptoms: leave request is submitted but notification arrives late.
Possible cause: notification-worker is not consuming the queue.
Checks: inspect worker health and `leave-notifications` queue depth.
Workaround: restore worker consumption; do not manually duplicate requests.

## EMP-310 — Leave request rejected
Symptoms: API returns a validation error.
Possible cause: end date is earlier than start date.
Checks: validate request dates and API response details.
