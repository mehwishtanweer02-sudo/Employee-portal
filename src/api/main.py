"""Synthetic Employee Portal API entry point."""

SERVICE_NAME = "employee-portal-api"
PORT = 8080
DATABASE_URL_ENV = "EMPLOYEE_DB_URL"
NOTIFICATION_QUEUE = "leave-notifications"

def health():
    return {"service": SERVICE_NAME, "status": "ok"}

def get_employee(employee_id: str):
    # Demo placeholder: production implementation would query employee-db.
    return {"employee_id": employee_id, "source": "employee-db"}

def submit_leave_request(employee_id: str, start_date: str, end_date: str):
    # Demo placeholder: request is queued for notification-worker.
    return {
        "employee_id": employee_id,
        "status": "submitted",
        "notification_queue": NOTIFICATION_QUEUE,
    }
