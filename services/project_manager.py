from models.user import User
from utils.storage import load_data, save_data


class ProjectManager:
    """Manages users, projects, and tasks."""

    def __init__(self):
        self.users = load_data()

    def save(self):
        save_data(self.users)

    def add_user(self, name):
        if any(user.name == name for user in self.users):
            return False

        self.users.append(User(name))
        self.save()
        return True

    def list_users(self):
        return self.users

    def get_user(self, name):
        for user in self.users:
            if user.name == name:
                return user
        return None

    def add_project(self, username, title):
        user = self.get_user(username)

        if user is None:
            return False

        if user.get_project(title):
            return False

        user.add_project(title)
        self.save()
        return True

    def list_projects(self, username):
        user = self.get_user(username)

        if user is None:
            return []

        return user.projects

    def add_task(self, username, project_title, task_title):
        user = self.get_user(username)

        if user is None:
            return False

        project = user.get_project(project_title)

        if project is None:
            return False

        project.add_task(task_title)
        self.save()
        return True

    def list_tasks(self, username, project_title):
        user = self.get_user(username)

        if user is None:
            return []

        project = user.get_project(project_title)

        if project is None:
            return []

        return project.tasks

    def complete_task(self, username, project_title, task_title):
        user = self.get_user(username)

        if user is None:
            return False

        project = user.get_project(project_title)

        if project is None:
            return False

        task = project.get_task(task_title)

        if task is None:
            return False

        task.complete()
        self.save()
        return True