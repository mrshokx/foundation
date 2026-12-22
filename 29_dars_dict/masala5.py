currency_rates = {"USD": 11650, "EUR": 12500, "RUB": 150}
search_currency = input("Valyuta: ")
if search_currency in currency_rates:
    print(f"1 {search_currency} = {currency_rates[search_currency]} so'm")
else:
    print("Bunday valyuta mavjud emas")