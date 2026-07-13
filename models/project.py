from models.task import Task


class Project:
    """Represents a project belonging to a user."""

    def __init__(self, title):
        self.title = title
        self.tasks = []
        self.contributors = []

    def add_task(self, title, description="", due_date=None):
        task = Task(title, description, due_date)
        self.tasks.append(task)

    def remove_task(self, title):
        self.tasks = [task for task in self.tasks if task.title != title]

    def get_task(self, title):
        for task in self.tasks:
            if task.title == title:
                return task
        return None

    def add_contributor(self, name):
        if name not in self.contributors:
            self.contributors.append(name)

    def to_dict(self):
        return {
            "title": self.title,
            "contributors": self.contributors,
            "tasks": [task.to_dict() for task in self.tasks],
        }

    @classmethod
    def from_dict(cls, data):
        project = cls(data["title"])
        project.contributors = data.get("contributors", [])
        project.tasks = [Task.from_dict(task) for task in data.get("tasks", [])]
        return project

    def __str__(self):
        return self.title
    
    def __repr__(self):
        return f"Project(title='{self.title}')"