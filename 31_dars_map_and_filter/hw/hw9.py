items=[("Olma", 10000), ("Banan", 12000), ("Uzum", 15000)]
new=list(map(lambda x : (x[0] ,round(x[1]*0.9)) ,items))
print(new)