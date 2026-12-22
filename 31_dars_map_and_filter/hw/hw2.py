items=["Ali, ali@gmail.com", "Vali, vali123@mail.ru", "Aziza, aziza@outlook.com"]
new=list(map(lambda x : x.split(" ") , items))
natija=list(map(lambda x : x[1], new))
print(natija)