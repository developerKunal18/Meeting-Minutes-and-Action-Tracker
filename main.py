from meeting_manager import MeetingManager


manager = MeetingManager()


def display_meetings(meetings):
    if not meetings:
        print("\nNo meetings found.")
        return

    print("\n" + "=" * 90)

    for meeting in meetings:
        print(f"\nMeeting ID   : {meeting['id']}")
        print(f"Title        : {meeting['title']}")
        print(f"Date         : {meeting['meeting_date']}")
        print(f"Time         : {meeting['meeting_time']}")
        print(f"Location     : {meeting['location']}")
        print(f"Participants : {', '.join(meeting['participants'])}")
        print(f"Agenda       : {meeting['agenda']}")
        print(f"Discussion   : {meeting['discussion_notes'] or '-'}")

        tasks = manager.get_meeting_tasks(meeting["id"])

        print(f"Action Tasks : {len(tasks)}")

        print("-" * 90)


def display_tasks(tasks):
    if not tasks:
        print("\nNo action tasks found.")
        return

    print("\n" + "-" * 100)
    print(
        f"{'ID':<6}"
        f"{'Meeting':<10}"
        f"{'Task':<25}"
        f"{'Assigned To':<18}"
        f"{'Due Date':<14}"
        f"{'Priority':<12}"
        f"{'Status':<15}"
    )
    print("-" * 100)

    for task in tasks:
        meeting = manager.get_meeting(task["meeting_id"])
        meeting_title = meeting["title"] if meeting else "Unknown"

        print(
            f"{task['id']:<6}"
            f"{task['meeting_id']:<10}"
            f"{task['task_title'][:23]:<25}"
            f"{task['assigned_to'][:16]:<18}"
            f"{task['due_date']:<14}"
            f"{task['priority']:<12}"
            f"{task['status']:<15}"
        )

    print("-" * 100)


def add_meeting():
    print("\n========== ADD MEETING ==========")

    try:
        meeting = manager.add_meeting(
            input("Meeting Title: "),
            input("Meeting Date (YYYY-MM-DD): "),
            input("Meeting Time (HH:MM): "),
            input("Location: "),
            input("Participants (comma separated): "),
            input("Agenda: "),
            input("Discussion Notes: ")
        )

        print("\nMeeting saved successfully!")
        print(f"Meeting ID: {meeting['id']}")

    except ValueError as error:
        print(f"\nError: {error}")


def view_meetings():
    display_meetings(manager.get_all_meetings())


def search_meetings():
    keyword = input("\nSearch meeting title, participant, or location: ")
    display_meetings(manager.search_meetings(keyword))


def add_task():
    print("\n========== ADD ACTION TASK ==========")

    try:
        meeting_id = int(input("Meeting ID: "))

        if meeting_id <= 0:
            print("Meeting ID must be positive.")
            return

        task = manager.add_task(
            meeting_id,
            input("Task Title: "),
            input("Assigned To: "),
            input("Due Date (YYYY-MM-DD): "),
            input("Priority (Low/Medium/High): ")
        )

        print("\nAction task added successfully!")
        print(f"Task ID: {task['id']}")

    except ValueError as error:
        print(f"\nError: {error}")


def view_tasks():
    display_tasks(manager.get_all_tasks())


def update_task():
    print("\n========== UPDATE TASK ==========")

    try:
        task_id = int(input("Task ID: "))

        if task_id <= 0:
            print("Task ID must be positive.")
            return

        task = manager.get_task(task_id)

        if task is None:
            print("Task not found.")
            return

        print(f"Current Status: {task['status']}")

        status = input(
            "New Status (Pending/In Progress/Completed): "
        )

        updated = manager.update_task_status(task_id, status)

        if updated:
            print("Task status updated successfully.")

    except ValueError as error:
        print(f"\nError: {error}")


def search_tasks():
    keyword = input("\nSearch task title or assigned person: ")
    display_tasks(manager.search_tasks(keyword))


def overdue_tasks():
    print("\n========== OVERDUE TASKS ==========")
    display_tasks(manager.get_overdue_tasks())


def meeting_report():
    report = manager.get_report()

    print("\n========== MEETING REPORT ==========")
    print(f"Total Meetings    : {report['total_meetings']}")
    print(f"Total Tasks       : {report['total_tasks']}")
    print(f"Pending Tasks     : {report['pending_tasks']}")
    print(f"In Progress Tasks : {report['in_progress_tasks']}")
    print(f"Completed Tasks   : {report['completed_tasks']}")
    print(f"Overdue Tasks     : {report['overdue_tasks']}")
    print("====================================")


def main():
    actions = {
        "1": add_meeting,
        "2": view_meetings,
        "3": search_meetings,
        "4": add_task,
        "5": view_tasks,
        "6": update_task,
        "7": search_tasks,
        "8": overdue_tasks,
        "9": meeting_report
    }

    while True:
        print("\n======================================")
        print("     MEETING MINUTES AND ACTION TRACKER")
        print("======================================")
        print("1. Add Meeting")
        print("2. View All Meetings")
        print("3. Search Meetings")
        print("4. Add Action Task")
        print("5. View All Tasks")
        print("6. Update Task Status")
        print("7. Search Tasks")
        print("8. View Overdue Tasks")
        print("9. Meeting Report")
        print("10. Exit")
        print("======================================")

        choice = input("Enter your choice: ").strip()

        if choice == "10":
            print("\nThank you for using Meeting Action Tracker!")
            break

        action = actions.get(choice)

        if action:
            action()
        else:
            print("\nInvalid choice. Select 1 to 10.")


if __name__ == "__main__":
    main()
