import pytest

from app.manager import ContactManager
from app.storage import CSVStorage


@pytest.fixture
def manager(tmp_path):
    storage = CSVStorage(tmp_path / "contacts.csv")
    return ContactManager(storage)
