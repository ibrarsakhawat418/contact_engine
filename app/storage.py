import csv
from pathlib import Path

from app.contact import Contact


class CSVStorage:
    """Reads and writes contacts in a CSV file."""

    HEADERS = ["id", "name", "phone", "email"]

    def __init__(self, file_path="contacts.csv"):
        self.file_path = Path(file_path)

    def load(self):
        if not self.file_path.exists():
            return []

        contacts = []
        with self.file_path.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                contacts.append(
                    Contact(
                        row["id"],
                        row["name"],
                        row["phone"],
                        row.get("email", "")
                    )
                )
        return contacts

    def save(self, contacts):
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        with self.file_path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(self.HEADERS)
            for contact in contacts:
                writer.writerow(contact.to_row())
