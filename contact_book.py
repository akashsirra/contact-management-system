import json

contacts = {}

def save_contacts():
    file = open("contacts.json", "w")
    json.dump(contacts, file)
    file.close()

def load_contacts():
    global contacts
    try:
        file = open("contacts.json", "r")
        contacts = json.load(file)
        file.close()
    except:
        contacts = {}

load_contacts()

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    contacts[name] = phone
    print(name, "added successfully!")
    save_contacts()

def view_contacts():
    if len(contacts) == 0:
        print("No contacts saved yet.")
    else:
        for name in contacts:
            print(name, ":", contacts[name])

def delete_contact():
    name = input("Enter name to delete: ")
    if name in contacts:
        del contacts[name]
        print(name, "deleted successfully!")
        save_contacts()
    else:
        print(name, "not found.")

while True:
    print("\n1. Add Contact")
    print("2. View Contacts")
    print("3. Delete Contact")
    print("4. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        delete_contact()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.")
