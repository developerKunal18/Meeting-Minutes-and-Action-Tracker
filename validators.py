from datetime import datetime


def validate_text(value, field):
    value = value.strip()

    if not value:
        raise ValueError(f"{field} cannot be empty.")

    return value


def validate_vehicle_number(value):
    value = value.strip().upper().replace(" ", "")

    if len(value) < 5 or len(value) > 15:
        raise ValueError("Invalid vehicle number.")

    return value


def validate_vehicle_type(value):
    allowed = ["Car", "Bike", "Other"]

    for item in allowed:
        if value.strip().lower() == item.lower():
            return item

    raise ValueError("Vehicle type must be Car, Bike, or Other.")


def validate_positive_number(value, field):
    try:
        number = int(value)

        if number <= 0:
            raise ValueError

        return number

    except ValueError:
        raise ValueError(f"{field} must be a positive integer.")
