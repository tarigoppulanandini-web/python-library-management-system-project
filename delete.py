def delete_book(books):
    book_id = input("Enter Book ID to delete: ")

    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            print("Book Deleted Successfully!")
            return

    print("Book not found.")