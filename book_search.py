books = ["Python Programming", "Java Programming",
         "Database Management", "Web Development"]

query = input("Enter book name: ")

results = [book for book in books if query.lower() in book.lower()]

if results:
    for book in results:
        print(book)
else:
    print("No books found.")
