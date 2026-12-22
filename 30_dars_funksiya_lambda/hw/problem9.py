def count_words(text: str) -> int:
    n = len(text.split(" "))
    return n

print(count_words("Salom dunyo"))                  # Output: 2
print(count_words("Bugun juda yaxshi kun."))       # Output: 4