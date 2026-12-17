
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def is_long(self):
        return self.pages > 300


def long_titles(books):
    result = []

    for book in books:
        if book.pages > 300:
            result.append(book.title)

    return result


books = [
    Book("Python", "Ann", 300),
    Book("Java", "John", 400),
    Book("C++", "Mike", 500)
]

print(long_titles(books))
print(long_titles([]))
