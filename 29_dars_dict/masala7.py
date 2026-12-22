books = {"Harry Potter": "J.K. Rowling", "1984": "George Orwell", "Dunyo ishlari": "O'tkir Hoshimov"}
search_book = input("Kitob nomi = ")
if search_book in books:
    print(f"{search_book} muallifi: {books[search_book]}")
else:
    print("Nato'g'ri kitib nomi")