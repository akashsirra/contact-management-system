contacts = {}
def add_contact():
    name = input("enter name:")
    phone = input("enter phone number:")
    contacts[name] = phone
    print(name, "added successfully!")

def view_contacts():
    if len(contacts) == 0:
        print("No contacts saved yet.")
    else:
        for name in contacts:
            print(name,":",contacts[name])

def delete_contact():
    name = input("Enter name to delete:")
    if name in contacts:
        del contacts[name] 
        print(name, "deleted successfully!") 
    else:
        print(name,"not found.")

while True:
    print("\n1.Add contact") 
    print("2.View contacts")
    print("3.Delete contact")
    print("4.Exit") 
    choice = input("choose an option:")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice =="3":
        delete_contact()
    elif choice == "4":
        print("goodbye!")
        break
    else:
        print("invalid choice, try again.")                        