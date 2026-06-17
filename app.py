import json
from datetime import datetime


class Book:
    def __init__(self, title, author, book_id, available=True):
        self.title = title
        self.author = author
        self.book_id = book_id
        self.available = available

    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "book_id": self.book_id,
            "available": self.available
        }


class Library:
    def __init__(self):
        self.books = []
        self.load_books()

    def load_books(self):
        try:
            with open("library.json", "r") as file:
                self.books = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            self.books = []

    def save_books(self):
        with open("library.json", "w") as file:
            json.dump(self.books, file, indent=4)

    def add_book(self):
        title = input("Enter book title: ")
        author = input("Enter author name: ")
        book_id = input("Enter book ID: ")

        book = Book(title, author, book_id)
        self.books.append(book.to_dict())
        self.save_books()

        print("Book added successfully!")

    def view_books(self):
        if not self.books:
            print("No books available.")
            return

        print("\n===== BOOK LIST =====")
        for book in self.books:
            status = "Available" if book["available"] else "Borrowed"

            print(f"""
Book ID: {book['book_id']}
Title: {book['title']}
Author: {book['author']}
Status: {status}
-------------------------
""")

    def search_book(self):
        keyword = input("Enter title to search: ").lower()

        found = False

        for book in self.books:
            if keyword in book["title"].lower():
                print(f"""
Book ID: {book['book_id']}
Title: {book['title']}
Author: {book['author']}
""")
                found = True

        if not found:
            print("Book not found.")

    def remove_book(self):
        book_id = input("Enter Book ID to remove: ")

        for book in self.books:
            if book["book_id"] == book_id:
                self.books.remove(book)
                self.save_books()
                print("Book removed successfully!")
                return

        print("Book not found.")

    def borrow_book(self):
        book_id = input("Enter Book ID to borrow: ")

        for book in self.books:
            if book["book_id"] == book_id:

                if not book["available"]:
                    print("Book is already borrowed.")
                    return

                borrower = input("Enter borrower name: ")

                book["available"] = False
                self.save_books()

                self.save_history(
                    borrower,
                    book["title"],
                    "Borrowed"
                )

                print("Book borrowed successfully!")
                return

        print("Book not found.")

    def return_book(self):
        book_id = input("Enter Book ID to return: ")

        for book in self.books:
            if book["book_id"] == book_id:

                if book["available"]:
                    print("This book was not borrowed.")
                    return

                borrower = input("Enter borrower name: ")

                book["available"] = True
                self.save_books()

                self.save_history(
                    borrower,
                    book["title"],
                    "Returned"
                )

                print("Book returned successfully!")
                return

        print("Book not found.")

    def save_history(self, borrower, book_title, action):
        try:
            with open("borrow_history.json", "r") as file:
                history = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            history = []

        history.append({
            "borrower": borrower,
            "book": book_title,
            "action": action,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

        with open("borrow_history.json", "w") as file:
            json.dump(history, file, indent=4)

    def view_history(self):
        try:
            with open("borrow_history.json", "r") as file:
                history = json.load(file)

            if not history:
                print("No history found.")
                return

            print("\n===== BORROW HISTORY =====")

            for record in history:
                print(f"""
Borrower: {record['borrower']}
Book: {record['book']}
Action: {record['action']}
Date: {record['date']}
-------------------------
""")

        except:
            print("No history available.")


library = Library()

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Remove Book")
    print("5. Borrow Book")
    print("6. Return Book")
    print("7. View Borrow History")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        library.add_book()

    elif choice == "2":
        library.view_books()

    elif choice == "3":
        library.search_book()

    elif choice == "4":
        library.remove_book()

    elif choice == "5":
        library.borrow_book()

    elif choice == "6":
        library.return_book()

    elif choice == "7":
        library.view_history()

    elif choice == "8":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice.")
