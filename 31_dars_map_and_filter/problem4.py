def remove_stopwords(text: str, stopwords: set[str]) -> list[str]:
    sozlar = text.split()
    filtered = list(filter(lambda x: x not in stopwords, sozlar))
    return filtered

text = "this is a simple text for testing"
stopwords = {"is", "a", "for"}
print(remove_stopwords(text,stopwords))