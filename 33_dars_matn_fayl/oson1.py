name="Ali"
age=20
village="Toshkent"

text=f"Ism: {name}\nYosh: {age}\nShaxar: {village}\n"
with open("meningmalumotim.txt", "w") as data:
    data.write(text)