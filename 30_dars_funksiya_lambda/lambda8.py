x = lambda i: {"yil": int(i.split("-")[0]), "oy": int(i.split("-")[1]), "kun": int(i.split("-")[2])}
print(x("2020-01-15"))