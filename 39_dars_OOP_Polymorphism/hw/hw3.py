class Library:
    def __init__(self, book):
        self.books=book
    def add_book(self, book_name):
        self.books.append(book_name)
    def __len__(self):
        return len(self.books)
    def __str__(self):
        return f"Kutubxonada {self.books} kitoblar mavjud"

# Klassdan foydalanish

lib = Library(["Python Asoslari", "Sun'iy Intellekt"])
print(len(lib))
# 2

lib.add_book("Ma'lumotlar bazasi")
print(len(lib))
# 3

print(lib)
# Kutubxonada 3 ta kitob mavjud.