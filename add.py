def add_book(books):
    book_id = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")

    books.append({
        "id": book_id,
        "title": title,
        "author": author
    })

    print("Book Added Successfully!")