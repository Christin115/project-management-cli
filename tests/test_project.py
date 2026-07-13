from models.project import Project
def test_task():
    p=Project("X");p.add_task("T");assert p.complete_task("T")
