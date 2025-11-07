"""
Notification utilities for task reminders
"""
from datetime import datetime, timedelta
from app import db
from app.models.task import Task

class NotificationService:
    """Service for handling task reminders and notifications"""

    @staticmethod
    def get_upcoming_tasks(days_ahead=7):
        """
        Get tasks with due dates in the next N days

        Args:
            days_ahead: Number of days to look ahead

        Returns:
            list of tasks that need reminders
        """
        today = datetime.utcnow()
        future_date = today + timedelta(days=days_ahead)

        tasks = Task.query.filter(
            Task.status.in_(['pending', 'in_progress']),
            Task.due_date.between(today, future_date),
            Task.reminder_sent == False
        ).all()

        return tasks

    @staticmethod
    def get_overdue_tasks():
        """
        Get all overdue tasks that haven't been completed

        Returns:
            list of overdue tasks
        """
        today = datetime.utcnow()

        tasks = Task.query.filter(
            Task.status.in_(['pending', 'in_progress']),
            Task.due_date < today
        ).all()

        return tasks

    @staticmethod
    def mark_reminder_sent(task_id):
        """
        Mark a task as having had a reminder sent

        Args:
            task_id: ID of the task
        """
        task = Task.query.get(task_id)
        if task:
            task.reminder_sent = True
            db.session.commit()

    @staticmethod
    def format_reminder_message(task):
        """
        Format a reminder message for a task

        Args:
            task: Task object

        Returns:
            dict with reminder message details
        """
        days_until_due = (task.due_date - datetime.utcnow()).days if task.due_date else None

        if days_until_due is not None:
            if days_until_due < 0:
                urgency = "OVERDUE"
                time_desc = f"{abs(days_until_due)} days overdue"
            elif days_until_due == 0:
                urgency = "URGENT"
                time_desc = "due today"
            elif days_until_due == 1:
                urgency = "IMPORTANT"
                time_desc = "due tomorrow"
            else:
                urgency = "REMINDER"
                time_desc = f"due in {days_until_due} days"
        else:
            urgency = "REMINDER"
            time_desc = "no due date set"

        return {
            'task_id': task.id,
            'project_id': task.project_id,
            'title': task.title,
            'urgency': urgency,
            'time_description': time_desc,
            'due_date': task.due_date.isoformat() if task.due_date else None,
            'priority': task.priority
        }

# Future: Integrate with email service or push notifications
# For now, this provides the foundation for a notification system
