from utils import storage


def test_load_data():
    users = storage.load_data()

    assert isinstance(users, list)