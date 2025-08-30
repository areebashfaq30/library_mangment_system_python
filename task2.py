import json

class LMS:
    def __init__(self, books=None, filename='Library.json'):
        self.filename = filename
        self.books = books if books is not None else []
        self.load_data()

    def save_data(self):
        with open(self.filename, 'w') as f:
            json.dump(self.books, f, indent=4)

    def load_data(self):
        try:
            with open(self.filename, 'r') as f:
                self.books = json.load(f)
        except FileNotFoundError:
            self.books = []

    def add_book(self):
        book_id = input("Enter Book ID: ")
        title = input("Enter Title: ")
        author = input("Enter Author: ")
        quantity = int(input("Enter Quantity: "))

        for book in self.books:
            if book["Book ID"] == book_id:
                print("This Book ID already exists!")
                return

        new_book = {
            "Book ID": book_id,
            "Title": title,
            "Author": author,
            "Quantity": quantity
        }
        self.books.append(new_book)
        print(f"Book '{title}' added successfully!")
        self.save_data()

    def view_books(self):
        if not self.books:
            print("No books available in library.")
        else:
            print("\nBooks in library:")
            for book in self.books:
                print(f"ID: {book['Book ID']} | {book['Title']} by {book['Author']} | Quantity: {book['Quantity']}")

    def borrow_book(self):
        book_id = input("Enter Book ID to borrow: ")
        for book in self.books:
            if book["Book ID"] == book_id:
                if book["Quantity"] > 0:
                    book["Quantity"] -= 1
                    print(f"You borrowed '{book['Title']}' successfully!")
                    self.save_data()
                else:
                    print("Sorry, this book is out of stock.")
                return
        print("Book not found.")

    def return_book(self):
        book_id = input("Enter Book ID to return: ")
        for book in self.books:
            if book["Book ID"] == book_id:
                book["Quantity"] += 1
                print(f"You returned '{book['Title']}' successfully!")
                self.save_data()
                return
        print("Book not found.")


# Testing
lib = LMS()
while True:
    print("\n--- Library Menu ---")
    print("1. Add Book")
    print("2. View Books")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        lib.add_book()
    elif choice == "2":
        lib.view_books()
    elif choice == "3":
        lib.borrow_book()
    elif choice == "4":
        lib.return_book()
    elif choice == "5":
        break
    else:
        print("Invalid choice! Please try again.")
