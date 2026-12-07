from app.contact import Contact
from app.search import SearchIndex
from app.utils import normalize_phone, validate_email, validate_name


class ContactManager:
    """Contains the application's contact-management operations."""

    def __init__(self, storage):
        self.storage = storage
        self.contacts = self.storage.load()
        self.next_id = max((c.contact_id for c in self.contacts), default=0) + 1
        self.search_index = SearchIndex()
        self._rebuild_index()
        self._check_existing_phones()

    def _check_existing_phones(self):
        phones = [c.phone for c in self.contacts]
        if len(phones) != len(set(phones)):
            raise ValueError("The CSV file contains duplicate phone numbers.")

    def _rebuild_index(self):
        self.search_index.build(self.contacts)

    def _save(self):
        self.storage.save(self.contacts)
        self._rebuild_index()

    def add_contact(self, name, phone, email=""):
        name = validate_name(name)
        phone = normalize_phone(phone)
        email = validate_email(email)

        if any(c.phone == phone for c in self.contacts):
            raise ValueError("A contact with this phone number already exists.")

        contact = Contact(self.next_id, name, phone, email)
        self.contacts.append(contact)
        self.next_id += 1
        self._save()
        return contact

    def get_all_contacts(self):
        return sorted(self.contacts, key=lambda c: c.contact_id)

    def search_contacts(self, query):
        matching_ids = self.search_index.search_ids(query)
        return [
            c for c in self.get_all_contacts()
            if c.contact_id in matching_ids
        ]

    def update_contact(self, contact_id, name=None, phone=None, email=None):
        contact = self._find_by_id(contact_id)

        new_name = contact.name if name is None else validate_name(name)
        new_phone = contact.phone if phone is None else normalize_phone(phone)
        new_email = contact.email if email is None else validate_email(email)

        for other in self.contacts:
            if other.contact_id != contact.contact_id and other.phone == new_phone:
                raise ValueError("Another contact already uses this phone number.")

        contact.name = new_name
        contact.phone = new_phone
        contact.email = new_email
        self._save()
        return contact

    def delete_contact(self, contact_id):
        contact = self._find_by_id(contact_id)
        self.contacts.remove(contact)
        self._save()
        return contact

    def _find_by_id(self, contact_id):
        try:
            contact_id = int(contact_id)
        except (TypeError, ValueError):
            raise ValueError("Contact ID must be a number.")

        for contact in self.contacts:
            if contact.contact_id == contact_id:
                return contact
        raise ValueError(f"No contact found with ID {contact_id}.")
