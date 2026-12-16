"""A local command-line contact book backed by JSON."""

import json
import sys
import tempfile
from pathlib import Path

DATA_FILE = Path("contacts.json")


def save_contacts(contacts):
    # Write beside the destination so replacement is on the same filesystem.
    temp_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=DATA_FILE.parent,
            prefix=".contacts-", suffix=".tmp", delete=False
        ) as file:
            temp_path = Path(file.name)
            json.dump(contacts, file, ensure_ascii=False, indent=2)
            file.write("\n")
        temp_path.replace(DATA_FILE)
    finally:
        if temp_path is not None:
            temp_path.unlink(missing_ok=True)


def load_contacts():
    try:
        with DATA_FILE.open(encoding="utf-8") as file:
            contacts = json.load(file)
    except FileNotFoundError:
        return {}

    if not isinstance(contacts, dict) or any(
        not isinstance(phone, str) for phone in contacts.values()
    ):
        raise ValueError("expected a JSON object mapping names to phone strings")
    return contacts


def main():
    try:
        contacts = load_contacts()
    except (OSError, ValueError) as error:
        print(f"Cannot read {DATA_FILE}: {error}. Existing data was not changed.", file=sys.stderr)
        return 1

    try:
        while True:
            print("\n1. Add Contact")
            print("2. View Contacts")
            print("3. Delete Contact")
            print("4. Exit")
            choice = input("Choose an option: ")

            if choice == "1":
                name = input("Enter name: ")
                phone = input("Enter phone number: ")
                contacts[name] = phone
                save_contacts(contacts)
                print(name, "added successfully!")
            elif choice == "2":
                if not contacts:
                    print("No contacts saved yet.")
                for name, phone in contacts.items():
                    print(name, ":", phone)
            elif choice == "3":
                name = input("Enter name to delete: ")
                if name in contacts:
                    del contacts[name]
                    save_contacts(contacts)
                    print(name, "deleted successfully!")
                else:
                    print(name, "not found.")
            elif choice == "4":
                break
            else:
                print("Invalid choice, try again.")
    except EOFError:
        pass
    except OSError as error:
        print(f"Cannot save {DATA_FILE}: {error}.", file=sys.stderr)
        return 1

    print("Goodbye!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
