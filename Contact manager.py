import csv
import os

FILE_NAME = "contacts.csv"
FIELDS = ["ID", "Name", "Phone", "Email", "Address", "Category"]



def choose_category():
    print("\nSelect Category:")
    print("1. Friends")
    print("2. Family")
    print("3. Work")

    choice = input("Enter choice: ")

    if choice == "1":
        return "Friends"
    elif choice == "2":
        return "Family"
    elif choice == "3":
        return "Work"
    else:
        print("Invalid choice! Defaulting to Friends.")
        return "Friends"


class ContactManager:
    def __init__(self):
        self.create_file()

    def create_file(self):
        if not os.path.exists(FILE_NAME):
            with open(FILE_NAME, "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=FIELDS)
                writer.writeheader()

    def read_contacts(self):
        with open(FILE_NAME, "r") as f:
            reader = csv.DictReader(f)
            return list(reader)

    def write_contacts(self, contacts):
        with open(FILE_NAME, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(contacts)

    def generate_id(self, contacts):
        return str(len(contacts) + 1)


    def add_contact(self):
        contacts = self.read_contacts()

        contact = {
            "ID": self.generate_id(contacts),
            "Name": input("Name: "),
            "Phone": input("Phone: "),
            "Email": input("Email: "),
            "Address": input("Address: "),
            "Category": choose_category()
        }

        contacts.append(contact)
        self.write_contacts(contacts)
        print("\nContact added successfully!\n")

    
    def display_contacts(self):
        contacts = self.read_contacts()

        if not contacts:
            print("No contacts found.\n")
            return

        print("\nDISPLAY ALL CONTACTS:\n")
        print(f"{'Name':<18} | {'Phone':<12} | {'Category'}")
        print("-" * 18 + "-|-" + "-" * 12 + "-|-" + "-" * 10)

        total = len(contacts)
        friends = family = work = 0

        for c in contacts:
            print(f"{c['Name']:<18} | {c['Phone']:<12} | {c['Category']}")

            if c["Category"] == "Friends":
                friends += 1
            elif c["Category"] == "Family":
                family += 1
            elif c["Category"] == "Work":
                work += 1

        print("\nTotal Contacts:", total)
        print("Friends:", friends)
        print("Work:", work)
        print("Family:", family)
        print()

    
    def search_contact(self):
        keyword = input("Enter search keyword: ").lower()
        contacts = self.read_contacts()
        found = False

        print("\nSEARCH RESULTS:\n")
        print(f"{'Name':<18} | {'Phone':<12} | {'Category'}")
        print("-" * 18 + "-|-" + "-" * 12 + "-|-" + "-" * 10)

        for c in contacts:
            if (keyword in c["Name"].lower() or
                keyword in c["Phone"] or
                keyword in c["Category"].lower()):
                print(f"{c['Name']:<18} | {c['Phone']:<12} | {c['Category']}")
                found = True

        if not found:
            print("No matching contact found.")
        print()

    
    def update_contact(self):
        contacts = self.read_contacts()
        cid = input("Enter Contact ID to update: ")

        for c in contacts:
            if c["ID"] == cid:
                print("\nLeave blank to keep old value")

                c["Name"] = input(f"Name ({c['Name']}): ") or c["Name"]
                c["Phone"] = input(f"Phone ({c['Phone']}): ") or c["Phone"]
                c["Email"] = input(f"Email ({c['Email']}): ") or c["Email"]
                c["Address"] = input(f"Address ({c['Address']}): ") or c["Address"]

                print("\nUpdate Category:")
                c["Category"] = choose_category()

                self.write_contacts(contacts)
                print("\nContact updated successfully!\n")
                return

        print("Contact ID not found!\n")

    
    def delete_contact(self):
        contacts = self.read_contacts()
        cid = input("Enter Contact ID to delete: ")

        new_contacts = [c for c in contacts if c["ID"] != cid]

        if len(new_contacts) == len(contacts):
            print("Contact ID not found!\n")
            return

       
        for i, c in enumerate(new_contacts, start=1):
            c["ID"] = str(i)

        self.write_contacts(new_contacts)
        print("\nContact deleted successfully!\n")


 
def main():
    manager = ContactManager()

    while True:
        print("CONTACT MANAGER")
        print("1. Add Contact")
        print("2. Display All Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            manager.add_contact()
        elif choice == "2":
            manager.display_contacts()
        elif choice == "3":
            manager.search_contact()
        elif choice == "4":
            manager.update_contact()
        elif choice == "5":
            manager.delete_contact()
        elif choice == "6":
            print("Exiting Contact Manager.")
            break
        else:
            print("Invalid choice!\n")


if __name__ == "__main__":
    main()
