def add_book(library: list, title: str, author: str, year: int) -> None:
    for lib in library:
        if lib["title"]==title:
            return "Mavjud"
    library.append({"title": title, "author": author, "year": year})
    return "Qo'shildi"

def remove_book(library: list, title: str) -> bool:
    for book in library:
        if book["title"] == title:
            library.remove(book)
            return True
    return False

def search_book(library: list, keyword: str) -> list:
    natija=[]
    k=keyword.lower()
    for book in library:
        if k in book["title"].lower() or k in book["author"].lower():
            natija.append(book)
    return natija
lib = []
print(add_book(lib, "Dunyo Tarixi", "Ali V", 2010))
print(add_book(lib, "Python Dasturlash", "Zarina K", 2021))
print(search_book(lib, "python"))  # -> [{'title': 'Python Dasturlash', ...}]
print(remove_book(lib, "Dunyo Tarixi"))  # -> True