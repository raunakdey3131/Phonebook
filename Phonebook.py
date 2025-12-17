class PhoneBook:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]

    
    def hash_function(self, key):
        return hash(key) % self.size

    
    def insert(self, name, number):
        index = self.hash_function(name)

        for pair in self.table[index]:
            if pair[0] == name:
                pair[1] = number
                print("Contact updated successfully.")
                return

        self.table[index].append([name, number])
        print("Contact added successfully.")

    
    def search(self, name):
        index = self.hash_function(name)

        for pair in self.table[index]:
            if pair[0] == name:
                print(f"Contact Found: {name} -> {pair[1]}")
                return

        print("Contact not found.")

    
    def delete(self, name):
        index = self.hash_function(name)

        for i, pair in enumerate(self.table[index]):
            if pair[0] == name:
                self.table[index].pop(i)
                print("Contact deleted successfully.")
                return

        print("Contact not found.")

    
    def display(self):
        print("\nPhonebook Contents:")
        for i, bucket in enumerate(self.table):
            if bucket:
                print(f"Index {i}: {bucket}")
            else:
                print(f"Index {i}: Empty")




def main():
    phonebook = PhoneBook()

    while True:
        print("\n--- PHONEBOOK MENU ---")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Delete Contact")
        print("4. Display Phonebook")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            name = input("Enter name: ")
            number = input("Enter phone number: ")
            phonebook.insert(name, number)

        elif choice == "2":
            name = input("Enter name to search: ")
            phonebook.search(name)

        elif choice == "3":
            name = input("Enter name to delete: ")
            phonebook.delete(name)

        elif choice == "4":
            phonebook.display()

        elif choice == "5":
            print("Exiting Phonebook. Thank you.")
            break

        else:
            print("Invalid choice. Please try again.")



if __name__ == "__main__":
    main()
