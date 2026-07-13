from models.user import User


def test_create_user():
    user = User("Alex")

    assert user.name == "Alex"
    assert user.projects == []


def test_add_project():
    user = User("Alex")

    user.add_project("Website")

    assert len(user.projects) == 1
    assert user.projects[0].title == "Website"


def test_get_project():
    user = User("Alex")

    user.add_project("Portfolio")

    project = user.get_project("Portfolio")

    assert project.title == "Portfolio"


def test_remove_project():
    user = User("Alex")

    user.add_project("Portfolio")
    user.remove_project("Portfolio")

    assert len(user.projects) == 0