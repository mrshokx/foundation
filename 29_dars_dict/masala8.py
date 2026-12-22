weather = {"1-fevral": -2, "2-fevral": 0, "3-fevral": 3}
search_date = input("Qaysi kun?: ")
if search_date in weather:
    print(f"{search_date} harorati: {weather[search_date]}")
else:
    print("Xato sana")