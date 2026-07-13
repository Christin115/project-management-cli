from models.project import Project


class User:
    """Represents a user of the project management system."""

    def __init__(self, name):
        self.name = name
        self.projects = []

    def add_project(self, title):
        self.projects.append(Project(title))

    def remove_project(self, title):
        self.projects = [
            project for project in self.projects
            if project.title != title
        ]

    def get_project(self, title):
        for project in self.projects:
            if project.title == title:
                return project
        return None

    def to_dict(self):
        return {
            "name": self.name,
            "projects": [project.to_dict() for project in self.projects],
        }

    @classmethod
    def from_dict(cls, data):
        user = cls(data["name"])
        user.projects = [
            Project.from_dict(project)
            for project in data.get("projects", [])
        ]
        return user

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"User(name='{self.name}')"