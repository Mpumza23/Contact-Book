contacts = []


def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone: ")
    email = input("Enter email: ")
    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }
    contacts.append(contact)
    print("Contact added successfully.")


def search_contact(name):
    for contact in contacts:
        if contact["name"].lower() == name.lower():
            return contact
    return None


def delete_contact(name):
    contact = search_contact(name)

    if contact:
        contacts.remove(contact)
        print("Contact deleted successfully.")
    else:
        print("Contact not found.")


def edit_contact(name):
    contact = search_contact(name)
    if not contact:
        print("Contact not found.")
        return

    new_name = input(f"Enter new name [{contact['name']}]: ").strip()
    new_phone = input(f"Enter new phone [{contact['phone']}]: ").strip()
    new_email = input(f"Enter new email [{contact['email']}]: ").strip()

    if new_name:
        contact["name"] = new_name
    if new_phone:
        contact["phone"] = new_phone
    if new_email:
        contact["email"] = new_email

    print("Contact updated successfully.")


def view_all():
    if not contacts:
        print("No contacts available.")
    else:
        print("\nContact List")
        print("-" * 40)
        for contact in contacts:
            print(f"Name : {contact['name']}")
            print(f"Phone: {contact['phone']}")
            print(f"Email: {contact['email']}")
            print("-" * 40)


def main():
    while True:
        print("\n===== Contact Book =====")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Delete Contact")
        print("4. Edit Contact")
        print("5. View All Contacts")
        print("6. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            name = input("Enter name to search: ")
            result = search_contact(name)
            if result:
                print(result)
            else:
                print("Contact not found.")
        elif choice == "3":
            name = input("Enter name to delete: ")
            delete_contact(name)
        elif choice == "4":
            name = input("Enter name to edit: ")
            edit_contact(name)
        elif choice == "5":
            view_all()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()