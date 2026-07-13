from utils import storage
def test_load():
    assert isinstance(storage.load(),list)
