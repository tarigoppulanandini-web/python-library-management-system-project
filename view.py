def view_books(books):
    if not books:
        print("No books available.")
        return

    print("\n--- Book List ---")
    for book in books:
        print(f"ID: {book['id']}")
        print(f"Title: {book['title']}")
        print(f"Author: {book['author']}")
        print("-" * 20)