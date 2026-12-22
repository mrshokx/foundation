def find_long_words(text: str) -> list[tuple]:
    words = text.split()
    long_words = filter(lambda w: len(w) >= 5, words)
    return list(map(lambda w: (w, len(w)), long_words))


print(find_long_words("hello my friend from uzbekistan"))

def find_long_words(text: str) -> list[tuple]:
    royxat=[]
    for i in text.split():
        if len(i)>=5:     
            n=len(i)
            juft=(i,n)
            royxat.append(juft)
    return royxat

print(find_long_words("hello my friend from uzbekistan"))