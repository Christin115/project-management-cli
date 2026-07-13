from datetime import datetime


class Task:
    """Represents a task within a project."""

    def __init__(self, title, description="", due_date=None, completed=False):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.completed = completed
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def complete(self):
        """Mark the task as completed."""
        self.completed = True

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "completed": self.completed,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data):
        task = cls(
            data["title"],
            data.get("description", ""),
            data.get("due_date"),
            data.get("completed", False),
        )
        task.created_at = data.get("created_at", task.created_at)
        return task

    def __str__(self):
        status = "Completed" if self.completed else "Pending"
        return f"{self.title} ({status})"
    
    def __repr__(self):
        status = "Completed" if self.completed else "Pending"
        return f"Task(title='{self.title}', status='{status}')"