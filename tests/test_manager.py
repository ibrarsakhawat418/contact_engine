import pytest


def test_add_and_read_contact(manager):
    contact = manager.add_contact("Ali", "03001234567", "ali@gmail.com")
    assert contact.contact_id == 1
    assert len(manager.get_all_contacts()) == 1
    assert manager.get_all_contacts()[0].name == "Ali"


def test_duplicate_phone_is_rejected_even_in_another_format(manager):
    manager.add_contact("Ali", "03001234567")
    with pytest.raises(ValueError, match="already exists"):
        manager.add_contact("Another Ali", "+92 300 1234567")


def test_search_by_name_phone_and_email(manager):
    manager.add_contact("Ali Khan", "03001234567", "ali@gmail.com")
    assert len(manager.search_contacts("ali")) == 1
    assert len(manager.search_contacts("3001")) == 1
    assert len(manager.search_contacts("gmail")) == 1
    assert manager.search_contacts("missing") == []


def test_update_contact(manager):
    contact = manager.add_contact("Ali", "03001234567")
    updated = manager.update_contact(
        contact.contact_id, name="Ali Raza", phone="03111234567"
    )
    assert updated.name == "Ali Raza"
    assert updated.phone == "+923111234567"
    assert manager.search_contacts("Ali Raza") == [updated]
    assert manager.search_contacts("0300") == []


def test_update_rejects_duplicate_phone(manager):
    first = manager.add_contact("Ali", "03001234567")
    second = manager.add_contact("Ahmed", "03111234567")
    with pytest.raises(ValueError, match="already uses"):
        manager.update_contact(second.contact_id, phone="03001234567")


def test_delete_contact(manager):
    contact = manager.add_contact("Ali", "03001234567")
    deleted = manager.delete_contact(contact.contact_id)
    assert deleted.name == "Ali"
    assert manager.get_all_contacts() == []
    assert manager.search_contacts("Ali") == []


def test_invalid_contact_id_is_rejected(manager):
    with pytest.raises(ValueError, match="No contact found"):
        manager.delete_contact(99)


def test_empty_search_returns_no_results(manager):
    manager.add_contact("Ali", "03001234567")
    assert manager.search_contacts("") == []
