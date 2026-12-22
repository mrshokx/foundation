text="Python dasturlash tili juda kuchli va sodda"
def soz(text):
    for i in text.split():
        if len(i)>5:
            return i
new=list(filter(soz, text.split()))
print(new)