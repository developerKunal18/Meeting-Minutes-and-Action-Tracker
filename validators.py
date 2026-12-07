from datetime import datetime, date


def validate_text(value, field):
    value = value.strip()

    if not value:
        raise ValueError(f"{field} cannot be empty.")

    return value


def validate_date(value, field):
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError:
        raise ValueError(f"{field} must use YYYY-MM-DD format.")


def validate_time(value):
    try:
        datetime.strptime(value, "%H:%M")
        return value
    except ValueError:
        raise ValueError("Time must use HH:MM format (24-hour).")


def validate_priority(value):
    allowed = ["Low", "Medium", "High"]

    for priority in allowed:
        if value.strip().lower() == priority.lower():
            return priority

    raise ValueError("Priority must be Low, Medium, or High.")


def validate_task_status(value):
    allowed = ["Pending", "In Progress", "Completed"]

    for status in allowed:
        if value.strip().lower() == status.lower():
            return status

    raise ValueError(
        "Status must be Pending, In Progress, or Completed."
    )
