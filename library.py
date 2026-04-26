import json
from functools import wraps


class Books:
    def __init__(self, title, author, pages, year, genre):
        self.title = title
        self.author = author
        self.pages = pages
        self.year = year
        self.genre = genre

    def __str__(self):
        return f' Title: {self.title}\n Written by: {self.author}\n Pages: {self.pages} pages\n Year: {self.year}\n Genre: {self.genre}'

    def to_dict(self):
        return {
            'title': self.title,
            'author': self.author,
            'pages': self.pages,
            'year': self.year,
            'genre': self.genre,
            'type': 'Book'
        }


class Ebook(Books):
    def __init__(self, title, author, pages, year, genre, filesize):
        super().__init__(title, author, pages, year, genre)
        self.filesize = filesize

    def __str__(self):
        return f'{super().__str__()}\n File Size: {self.filesize}'

    def to_dict(self):
        data = super().to_dict()
        data['filesize'] = self.filesize
        data['type'] = "Ebook"
        return data


def count_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        print(f"{func.__name__} is called {wrapper.call_count} times")
        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper


class Library:
    def __init__(self, name):
        self.name = name
        self.books = []

    @count_call
    def add_book(self, book):
        self.books.append(book)

    def book_iterator(self, genre_filter):
        for book in self.books:
            if book.genre.lower() == genre_filter.lower():
                yield book

    def print_books(self, genre_filter):
        found = False
        for book in self.book_iterator(genre_filter):
            print(book)
            found = True
        if not found:
            print("No books found")

    def to_dict(self):
        return {
            "name": self.name,
            "books": [book.to_dict() for book in self.books]
        }



def save_library(library):
    try:
        with open('library.json', 'w', encoding='utf-8') as f:
            json.dump(library.to_dict(), f, indent=4, ensure_ascii=False)
        print("Library saved successfully")
    except Exception as e:
        print("Error while saving:", e)



def load_library():
    try:
        with open('library.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
        print("Library loaded successfully")
        return data
    except FileNotFoundError:
        print("File not found")
    except json.JSONDecodeError:
        print("JSON decode error")
    except Exception as e:
        print("Unknown error:", e)


if __name__ == "__main__":
    lib = Library("My Library")


    b1 = Books("1984", "George Orwell", 328, 1949, "Dystopia")
    b2 = Ebook("Python Guide", "John Doe", 200, 2023, "Education", "5MB")
    b3 = Books("Animal Farm", "George Orwell", 112, 1945, "Dystopia")
    b4 = Books("Black Beauty", "Anna Sewell", 255, 1877, "Fiction")
    b5 = Books("Sirli Bağ", "Frances Hodgson Burnett", 300, 1911, "Fiction")
    b6 = Books("Anna Macəraları", "Lucy Maud Montgomery", 320, 1908, "Fiction")

    lib.add_book(b1)
    lib.add_book(b2)
    lib.add_book(b3)
    lib.add_book(b4)
    lib.add_book(b5)
    lib.add_book(b6)

    print("\n--- Filter (Fiction) ---")
    lib.print_books("Fiction")

    print("\n--- Filter (Education) ---")
    lib.print_books("Education")


    print("\n--- Saving ---")
    save_library(lib)

    print("\n--- Loading ---")
    data = load_library()
    print(data)