from app.manager import ContactManager
from app.storage import CSVStorage


def test_contacts_persist_after_restarting_manager(tmp_path):
    file_path = tmp_path / "contacts.csv"

    first_run = ContactManager(CSVStorage(file_path))
    first_run.add_contact("Ali", "03001234567", "ali@gmail.com")
    first_run.add_contact("Sara", "03221234567")

    second_run = ContactManager(CSVStorage(file_path))
    contacts = second_run.get_all_contacts()

    assert len(contacts) == 2
    assert contacts[0].name == "Ali"
    assert contacts[1].name == "Sara"


def test_csv_file_is_created_when_saving(manager):
    manager.add_contact("Ali", "03001234567")
    assert manager.storage.file_path.exists()
