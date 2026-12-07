from datetime import datetime
import math

from storage import load_data, save_data
from validators import (
    validate_text,
    validate_vehicle_number,
    validate_vehicle_type
)


class ParkingManager:

    def __init__(self):
        self.records = load_data("parking_records.json", [])
        self.config = load_data(
            "parking_config.json",
            {
                "total_slots": 20,
                "hourly_rates": {
                    "Car": 30,
                    "Bike": 15,
                    "Other": 40
                }
            }
        )

        if not isinstance(self.records, list):
            raise RuntimeError("Parking records must be a JSON list.")

        self.total_slots = self.config["total_slots"]
        self.rates = self.config["hourly_rates"]

        if not isinstance(self.total_slots, int) or self.total_slots <= 0:
            raise RuntimeError("Parking slot capacity must be positive.")

        if not isinstance(self.rates, dict):
            raise RuntimeError("Hourly rates must be a JSON object.")

        for vehicle_type in ("Car", "Bike", "Other"):
            rate = self.rates.get(vehicle_type)

            if (
                isinstance(rate, bool)
                or not isinstance(rate, (int, float))
                or rate <= 0
            ):
                raise RuntimeError(
                    f"Invalid hourly parking rate for {vehicle_type}."
                )

    def _save(self):
        save_data("parking_records.json", self.records)

    def get_active_records(self):
        return [
            record for record in self.records
            if record["status"] == "Parked"
        ]

    def get_available_slots(self):
        occupied = {
            record["slot_number"]
            for record in self.get_active_records()
        }

        return [
            slot for slot in range(1, self.total_slots + 1)
            if slot not in occupied
        ]

    def vehicle_entry(
        self,
        vehicle_number,
        owner_name,
        vehicle_type
    ):
        vehicle_number = validate_vehicle_number(vehicle_number)
        owner_name = validate_text(owner_name, "Owner name")
        vehicle_type = validate_vehicle_type(vehicle_type)

        for record in self.get_active_records():
            if record["vehicle_number"] == vehicle_number:
                raise ValueError(
                    "This vehicle is already parked."
                )

        available_slots = self.get_available_slots()

        if not available_slots:
            raise ValueError("Parking area is full.")

        record = {
            "id": max(
                (item.get("id", 0) for item in self.records),
                default=0
            ) + 1,
            "vehicle_number": vehicle_number,
            "owner_name": owner_name,
            "vehicle_type": vehicle_type,
            "slot_number": available_slots[0],
            "entry_time": datetime.now().isoformat(
                timespec="seconds"
            ),
            "exit_time": None,
            "duration_hours": None,
            "parking_fee": None,
            "status": "Parked"
        }

        self.records.append(record)
        self._save()

        return record

    def vehicle_exit(self, vehicle_number):
        vehicle_number = validate_vehicle_number(vehicle_number)

        record = next(
            (
                item for item in self.get_active_records()
                if item["vehicle_number"] == vehicle_number
            ),
            None
        )

        if record is None:
            raise ValueError("No active parking record found.")

        entry_time = datetime.fromisoformat(record["entry_time"])
        exit_time = datetime.now()

        duration_seconds = (
            exit_time - entry_time
        ).total_seconds()

        if duration_seconds < 0:
            raise ValueError("Invalid parking entry time.")

        # Minimum charge is one hour.
        # Any additional partial hour is rounded up.
        duration_hours = max(
            1,
            math.ceil(duration_seconds / 3600)
        )

        hourly_rate = self.rates[record["vehicle_type"]]
        parking_fee = round(duration_hours * hourly_rate, 2)

        record["exit_time"] = exit_time.isoformat(
            timespec="seconds"
        )
        record["duration_hours"] = duration_hours
        record["parking_fee"] = parking_fee
        record["status"] = "Exited"

        self._save()

        return record

    def search_vehicle(self, keyword):
        keyword = keyword.strip().upper()

        if not keyword:
            return []

        return [
            record for record in self.records
            if keyword in record["vehicle_number"]
        ]

    def get_all_records(self):
        return sorted(
            self.records,
            key=lambda item: item["id"]
        )

    def get_report(self):
        active = self.get_active_records()
        completed = [
            record for record in self.records
            if record["status"] == "Exited"
        ]

        revenue = sum(
            record["parking_fee"] or 0
            for record in completed
        )

        return {
            "total_records": len(self.records),
            "currently_parked": len(active),
            "completed_sessions": len(completed),
            "available_slots": len(self.get_available_slots()),
            "total_slots": self.total_slots,
            "total_revenue": round(revenue, 2)
        }
