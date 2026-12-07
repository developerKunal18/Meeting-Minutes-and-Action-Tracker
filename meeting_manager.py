from datetime import date

from storage import load_data, save_data
from validators import (
    validate_text,
    validate_date,
    validate_time,
    validate_priority,
    validate_task_status
)


class MeetingManager:

    def __init__(self):
        self.meetings = load_data("meetings.json")
        self.tasks = load_data("tasks.json")

    def _next_id(self, records):
        return max(
            (record.get("id", 0) for record in records),
            default=0
        ) + 1

    def add_meeting(
        self,
        title,
        meeting_date,
        meeting_time,
        location,
        participants,
        agenda,
        discussion_notes
    ):
        title = validate_text(title, "Meeting title")
        meeting_date = validate_date(meeting_date, "Meeting date")
        meeting_time = validate_time(meeting_time)
        location = validate_text(location, "Location")
        agenda = validate_text(agenda, "Agenda")
        discussion_notes = discussion_notes.strip()

        participant_list = [
            item.strip()
            for item in participants.split(",")
            if item.strip()
        ]

        if not participant_list:
            raise ValueError("Enter at least one participant.")

        meeting = {
            "id": self._next_id(self.meetings),
            "title": title,
            "meeting_date": meeting_date.isoformat(),
            "meeting_time": meeting_time,
            "location": location,
            "participants": participant_list,
            "agenda": agenda,
            "discussion_notes": discussion_notes
        }

        self.meetings.append(meeting)
        save_data("meetings.json", self.meetings)

        return meeting

    def get_all_meetings(self):
        return sorted(
            self.meetings,
            key=lambda item: (item["meeting_date"], item["meeting_time"]),
            reverse=True
        )

    def get_meeting(self, meeting_id):
        return next(
            (
                meeting for meeting in self.meetings
                if meeting["id"] == meeting_id
            ),
            None
        )

    def search_meetings(self, keyword):
        keyword = keyword.strip().lower()

        if not keyword:
            return []

        return [
            meeting for meeting in self.meetings
            if keyword in meeting["title"].lower()
            or keyword in meeting["location"].lower()
            or keyword in meeting["agenda"].lower()
            or any(
                keyword in participant.lower()
                for participant in meeting["participants"]
            )
        ]

    def add_task(
        self,
        meeting_id,
        task_title,
        assigned_to,
        due_date,
        priority
    ):
        meeting = self.get_meeting(meeting_id)

        if meeting is None:
            raise ValueError("Meeting not found.")

        task_title = validate_text(task_title, "Task title")
        assigned_to = validate_text(assigned_to, "Assigned person")
        due_date = validate_date(due_date, "Due date")
        priority = validate_priority(priority)

        task = {
            "id": self._next_id(self.tasks),
            "meeting_id": meeting_id,
            "task_title": task_title,
            "assigned_to": assigned_to,
            "due_date": due_date.isoformat(),
            "priority": priority,
            "status": "Pending"
        }

        self.tasks.append(task)
        save_data("tasks.json", self.tasks)

        return task

    def get_all_tasks(self):
        return sorted(
            self.tasks,
            key=lambda item: item["due_date"]
        )

    def get_task(self, task_id):
        return next(
            (
                task for task in self.tasks
                if task["id"] == task_id
            ),
            None
        )

    def update_task_status(self, task_id, status):
        task = self.get_task(task_id)

        if task is None:
            return None

        task["status"] = validate_task_status(status)
        save_data("tasks.json", self.tasks)

        return task

    def search_tasks(self, keyword):
        keyword = keyword.strip().lower()

        if not keyword:
            return []

        return [
            task for task in self.tasks
            if keyword in task["task_title"].lower()
            or keyword in task["assigned_to"].lower()
        ]

    def get_overdue_tasks(self):
        today = date.today()

        return [
            task for task in self.tasks
            if task["status"] != "Completed"
            and date.fromisoformat(task["due_date"]) < today
        ]

    def get_meeting_tasks(self, meeting_id):
        return [
            task for task in self.tasks
            if task["meeting_id"] == meeting_id
        ]

    def get_report(self):
        status_counts = {
            "Pending": 0,
            "In Progress": 0,
            "Completed": 0
        }

        for task in self.tasks:
            status = task.get("status")

            if status in status_counts:
                status_counts[status] += 1

        return {
            "total_meetings": len(self.meetings),
            "total_tasks": len(self.tasks),
            "pending_tasks": status_counts["Pending"],
            "in_progress_tasks": status_counts["In Progress"],
            "completed_tasks": status_counts["Completed"],
            "overdue_tasks": len(self.get_overdue_tasks())
        }
