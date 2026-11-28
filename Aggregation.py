# Aggregation = Represents a relationship where one object (the whole)
#               contains references to one or more INDEPENDENT objects (the parts)

class Library:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def list_books(self):
        return [f"{book.title} by {book.author}" for book in self.books]

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

library = Library("Seaham Public Library")

book1 = Book("Market Wizards", "Jack D.Schwarger")
book2 = Book("The Man Who Solved the Market: How Jim Simons Launched the Quant Revolution", "Gregory Zuckerman")

library.add_book(book1)
library.add_book(book2)

print(library.name)

for book in library.list_books():
    print(book)


