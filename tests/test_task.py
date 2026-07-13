from models.task import Task


def test_create_task():
    task = Task("Homepage")

    assert task.title == "Homepage"
    assert task.completed is False


def test_complete_task():
    task = Task("Homepage")

    task.complete()

    assert task.completed is True