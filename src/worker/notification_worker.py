"""Synthetic background worker for leave-request notifications."""

QUEUE_NAME = "leave-notifications"

def process_message(message: dict):
    # Demo placeholder: a real worker would send an email or in-app notification.
    return {"processed": True, "employee_id": message.get("employee_id")}
