from models.user import User
def test_add_project():
    u=User("A");u.add_project("P");assert len(u.projects)==1
