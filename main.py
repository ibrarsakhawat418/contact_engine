from app.manager import ContactManager
from app.storage import CSVStorage


def show_contacts(contacts):
    if not contacts:
        print("\nNo contacts found.")
        return

    print("\nID | Name | Phone | Email")
    print("-" * 65)
    for contact in contacts:
        print(
            f"{contact.contact_id} | {contact.name} | "
            f"{contact.phone} | {contact.email}"
        )


def main():
    manager = ContactManager(CSVStorage("contacts.csv"))

    while True:
        print("\n===== CONTACT MANAGEMENT =====")
        print("1. Add contact")
        print("2. View all contacts")
        print("3. Search contacts")
        print("4. Update contact")
        print("5. Delete contact")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                name = input("Name: ")
                phone = input("Phone: ")
                email = input("Email (optional): ")
                contact = manager.add_contact(name, phone, email)
                print(f"Contact added. ID: {contact.contact_id}")

            elif choice == "2":
                show_contacts(manager.get_all_contacts())

            elif choice == "3":
                query = input("Search name, phone, or email: ")
                show_contacts(manager.search_contacts(query))

            elif choice == "4":
                contact_id = input("Contact ID to update: ")
                name = input("New name (press Enter to keep current): ")
                phone = input("New phone (press Enter to keep current): ")
                email = input("New email (press Enter to keep current): ")
                updated = manager.update_contact(
                    contact_id,
                    name=name if name else None,
                    phone=phone if phone else None,
                    email=email if email else None
                )
                print(f"Contact {updated.contact_id} updated.")

            elif choice == "5":
                contact_id = input("Contact ID to delete: ")
                deleted = manager.delete_contact(contact_id)
                print(f"Deleted {deleted.name}.")

            elif choice == "0":
                print("Goodbye!")
                break

            else:
                print("Please choose a valid menu option.")

        except ValueError as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
