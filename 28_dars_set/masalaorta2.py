store_a = ["laptop", "mouse", "keyboard", "monitor"]
store_b = ["tablet", "keyboard", "monitor"]

store_a=set(store_a)
store_b=set(store_b)

natija=store_a.difference(store_b)
print(natija)