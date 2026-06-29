contacts = {}

print("=" * 55)
print("             CONTACT BOOK")
print("=" * 55)

while True:

    print("\nMenu")
    print("1. Add Contact")
    print("2. View Contact List")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Total Contacts")
    print("7. Exit")

    choice = input("\nEnter your choice (1-7): ")

    # Add Contact
    if choice == "1":

        phone = input("Enter Phone Number: ")

        if phone in contacts:
            print("❌ Contact already exists with this phone number.")

        else:
            name = input("Enter Name: ")
            email = input("Enter Email: ")
            address = input("Enter Address: ")

            contacts[phone] = {
                "Name": name,
                "Email": email,
                "Address": address
            }

            print("✅ Contact Added Successfully!")

    # View Contacts
    elif choice == "2":

        if len(contacts) == 0:
            print("\nNo Contacts Found.")

        else:

            print("\n" + "=" * 55)
            print("CONTACT LIST")
            print("=" * 55)

            for phone, details in contacts.items():
                print(f"""
Name    : {details['Name']}
Phone   : {phone}
Email   : {details['Email']}
Address : {details['Address']}
---------------------------------------
""")

    # Search Contact
    elif choice == "3":

        search = input("Enter Name or Phone Number: ")

        found = False

        for phone, details in contacts.items():

            if search.lower() == details["Name"].lower() or search == phone:

                print("\nContact Found")
                print(f"Name    : {details['Name']}")
                print(f"Phone   : {phone}")
                print(f"Email   : {details['Email']}")
                print(f"Address : {details['Address']}")

                found = True
                break

        if not found:
            print("❌ Contact Not Found.")

    # Update Contact
    elif choice == "4":

        phone = input("Enter Phone Number to Update: ")

        if phone in contacts:

            print("Leave blank if you don't want to change a field.")

            name = input("New Name: ")
            email = input("New Email: ")
            address = input("New Address: ")

            if name:
                contacts[phone]["Name"] = name

            if email:
                contacts[phone]["Email"] = email

            if address:
                contacts[phone]["Address"] = address

            print("✅ Contact Updated Successfully!")

        else:
            print("❌ Contact Not Found.")

    # Delete Contact
    elif choice == "5":

        phone = input("Enter Phone Number to Delete: ")

        if phone in contacts:

            confirm = input("Are you sure? (y/n): ")

            if confirm.lower() == "y":
                del contacts[phone]
                print("✅ Contact Deleted Successfully!")

            else:
                print("Deletion Cancelled.")

        else:
            print("❌ Contact Not Found.")

    # Total Contacts
    elif choice == "6":

        print(f"\nTotal Contacts : {len(contacts)}")

    # Exit
    elif choice == "7":

        print("\nThank You for Using Contact Book!")
        break

    else:

        print("❌ Invalid Choice! Please Try Again.")