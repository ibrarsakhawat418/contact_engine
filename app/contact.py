class Contact:
    """One contact record."""

    def __init__(self, contact_id, name, phone, email=""):
        self.contact_id = int(contact_id)
        self.name = name.strip()
        self.phone = phone
        self.email = email.strip()

    def to_row(self):
        """Return contact data in the order used by the CSV file."""
        return [self.contact_id, self.name, self.phone, self.email]
