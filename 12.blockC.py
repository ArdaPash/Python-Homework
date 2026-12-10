books = ['Harry Potter', 'The Hobbit', 'Dune', '1984']

print('Books:', books)

old = int(input('Which book index? '))
new = int(input('New position? '))

if 0 <= old < len(books):
    book = books.pop(old)

    if 0 <= new <= len(books):
        books.insert(new, book)
    else:
        books.insert(old, book)
        print('Invalid position!')

print('Updated list:', books)




books = ['Harry Potter', 'Dune', '1984']

new_book = input('Enter book name: ')

if new_book.lower() not in [b.lower() for b in books]:
    books.append(new_book)
else:
    print('Book already exists!')

print(books)