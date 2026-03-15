# Contact Management System

contacts = []

def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)
    print("Contact added successfully!")

def view_contacts():
    if not contacts:
        print("No contacts available.")
        return

    for i, contact in enumerate(contacts):
        print("\nContact", i + 1)
        print("Name:", contact["name"])
        print("Phone:", contact["phone"])
        print("Email:", contact["email"])

def edit_contact():
    view_contacts()
    index = int(input("\nEnter contact number to edit: ")) - 1

    if 0 <= index < len(contacts):
        contacts[index]["name"] = input("Enter new name: ")
        contacts[index]["phone"] = input("Enter new phone: ")
        contacts[index]["email"] = input("Enter new email: ")

        print("Contact updated successfully!")
    else:
        print("Invalid contact number.")

def delete_contact():
    view_contacts()
    index = int(input("\nEnter contact number to delete: ")) - 1

    if 0 <= index < len(contacts):
        contacts.pop(index)
        print("Contact deleted successfully!")
    else:
        print("Invalid contact number.")

while True:
    print("\n=== Contact Management System ===")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Edit Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_contact()

    elif choice == "2":
        view_contacts()

    elif choice == "3":
        edit_contact()

    elif choice == "4":
        delete_contact()

    elif choice == "5":
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Please try again.")