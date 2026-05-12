from operations import add_contact, search_contact, update_contact,  delete_contact, display_contact

while True:
    print("\n --------phonebook------------"0
          print("1. Add Contact")
          print("2. Search_contact")
          print("3. Update_contact")
          print("4, Delete_contact")
          print("5. Display contact")

        choice = input(" Enter you choice:")

        if choice == "1":
            add_contact()
        elif choice == "2":
            dearch_contact()
        elif choice == "3":
            update_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            display_contact()
        elif choice == "6":
            print("Exiting ")
        else:
            print("Invalid choice")

