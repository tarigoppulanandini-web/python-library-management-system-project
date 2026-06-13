from add import add_book
from view import view_books
from delete import delete_book

books = []

while True:
    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Delete Book")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book(books)

    elif choice == "2":
        view_books(books)

    elif choice == "3":
        delete_book(books)

    elif choice == "4":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")