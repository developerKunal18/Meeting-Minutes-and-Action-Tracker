from parking_manager import ParkingManager


manager = ParkingManager()


def display_records(records):
    if not records:
        print("\nNo parking records found.")
        return

    print("\n" + "-" * 110)
    print(
        f"{'ID':<5}"
        f"{'Vehicle No.':<17}"
        f"{'Owner':<18}"
        f"{'Type':<10}"
        f"{'Slot':<8}"
        f"{'Entry Time':<22}"
        f"{'Status':<12}"
    )
    print("-" * 110)

    for record in records:
        print(
            f"{record['id']:<5}"
            f"{record['vehicle_number']:<17}"
            f"{record['owner_name'][:16]:<18}"
            f"{record['vehicle_type']:<10}"
            f"{record['slot_number']:<8}"
            f"{record['entry_time']:<22}"
            f"{record['status']:<12}"
        )

    print("-" * 110)


def vehicle_entry():
    print("\n========== VEHICLE ENTRY ==========")

    try:
        vehicle_number = input("Vehicle Number: ")
        owner_name = input("Owner Name: ")
        vehicle_type = input("Vehicle Type (Car/Bike/Other): ")

        record = manager.vehicle_entry(
            vehicle_number,
            owner_name,
            vehicle_type
        )

        print("\nVehicle entry recorded successfully!")
        print(f"Parking ID : {record['id']}")
        print(f"Slot Number: {record['slot_number']}")
        print(f"Entry Time : {record['entry_time']}")

    except ValueError as error:
        print(f"\nError: {error}")


def vehicle_exit():
    print("\n========== VEHICLE EXIT ==========")

    try:
        vehicle_number = input("Enter Vehicle Number: ")

        record = manager.vehicle_exit(vehicle_number)

        print("\nVehicle exit recorded successfully!")
        print(f"Vehicle      : {record['vehicle_number']}")
        print(f"Slot Released: {record['slot_number']}")
        print(f"Duration     : {record['duration_hours']} hour(s)")
        print(f"Parking Fee  : Rs. {record['parking_fee']:.2f}")
        print(f"Exit Time    : {record['exit_time']}")

    except ValueError as error:
        print(f"\nError: {error}")


def view_parked_vehicles():
    display_records(manager.get_active_records())


def view_all_records():
    display_records(manager.get_all_records())


def search_vehicle():
    keyword = input("\nEnter Vehicle Number: ")
    results = manager.search_vehicle(keyword)
    display_records(results)


def view_available_slots():
    available = manager.get_available_slots()

    print("\n========== PARKING SLOTS ==========")
    print(f"Total Slots    : {manager.total_slots}")
    print(f"Available Slots: {len(available)}")
    print(f"Occupied Slots : {manager.total_slots - len(available)}")

    if available:
        print("\nAvailable Slot Numbers:")
        print(", ".join(map(str, available)))
    else:
        print("\nNo parking slots available.")

    print("===================================")


def parking_report():
    report = manager.get_report()

    print("\n========== PARKING REPORT ==========")
    print(f"Total Records      : {report['total_records']}")
    print(f"Currently Parked   : {report['currently_parked']}")
    print(f"Completed Sessions : {report['completed_sessions']}")
    print(f"Available Slots    : {report['available_slots']}")
    print(f"Total Slots        : {report['total_slots']}")
    print(f"Total Revenue      : Rs. {report['total_revenue']:.2f}")
    print("====================================")


def main():
    while True:
        print("\n====================================")
        print("     VEHICLE PARKING MANAGER")
        print("====================================")
        print("1. Vehicle Entry")
        print("2. Vehicle Exit")
        print("3. View Parked Vehicles")
        print("4. View All Parking Records")
        print("5. Search Vehicle")
        print("6. View Available Parking Slots")
        print("7. Parking Report")
        print("8. Exit")
        print("====================================")

        choice = input("Enter your choice: ").strip()

        actions = {
            "1": vehicle_entry,
            "2": vehicle_exit,
            "3": view_parked_vehicles,
            "4": view_all_records,
            "5": search_vehicle,
            "6": view_available_slots,
            "7": parking_report
        }

        if choice == "8":
            print("\nThank you for using Vehicle Parking Manager!")
            break

        action = actions.get(choice)

        if action:
            action()
        else:
            print("\nInvalid choice. Please select 1 to 8.")


if __name__ == "__main__":
    main()
