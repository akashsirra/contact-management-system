contacts = {}
def add_contact():
    name = input("enter your name:")
    phone = input("enter your phone number:")
    contacts[name] = phone
    print(name, "added successfully!")

def view_contacts():
        for name in contacts:
            print(name, ":",contacts[name])
add_contact()
add_contact()
view_contacts()