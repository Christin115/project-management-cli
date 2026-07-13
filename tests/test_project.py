from models.project import Project


def test_create_project():
    project = Project("Website")

    assert project.title == "Website"
    assert project.tasks == []


def test_add_task():
    project = Project("Website")

    project.add_task("Login")

    assert len(project.tasks) == 1


def test_get_task():
    project = Project("Website")

    project.add_task("Login")

    task = project.get_task("Login")

    assert task.title == "Login"


def test_remove_task():
    project = Project("Website")

    project.add_task("Login")

    project.remove_task("Login")

    assert len(project.tasks) == 0