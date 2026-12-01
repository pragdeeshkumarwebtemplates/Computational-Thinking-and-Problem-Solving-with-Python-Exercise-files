books = {"Python": 450, "Java": 500, "C": 300}

books["C++"] = 400
books.update({"Python": 480})
books.pop("C")
books.update({"SQL": 350})
book = books.copy()
book.clear()

print(books)
print(book)
print(len(books.keys()))
if "Java" in books.keys():
    print("Java is there")
