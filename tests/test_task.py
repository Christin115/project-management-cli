from models.task import Task
def test_complete():
    t=Task("A");t.complete();assert t.completed
