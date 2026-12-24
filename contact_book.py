contacts = {}

while True:
    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        phone = input("Enter Phone Number: ")
        email = input("Enter Email: ")

        contacts[name] = {
            "phone": phone,
            "email": email
        }

        print("Contact Added Successfully!")

    elif choice == "2":
        if not contacts:
            print("No Contacts Available")
        else:
            for name, details in contacts.items():
                print("\nName:", name)
                print("Phone:", details["phone"])
                print("Email:", details["email"])

    elif choice == "3":
        name = input("Enter Name to Search: ")

        if name in contacts:
            print("Name:", name)
            print("Phone:", contacts[name]["phone"])
            print("Email:", contacts[name]["email"])
        else:
            print("Contact Not Found")

    elif choice == "4":
        name = input("Enter Name to Update: ")

        if name in contacts:
            contacts[name]["phone"] = input("Enter New Phone: ")
            contacts[name]["email"] = input("Enter New Email: ")
            print("Contact Updated Successfully!")
        else:
            print("Contact Not Found")

    elif choice == "5":
        name = input("Enter Name to Delete: ")

        if name in contacts:
            del contacts[name]
            print("Contact Deleted Successfully!")
        else:
            print("Contact Not Found")

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")