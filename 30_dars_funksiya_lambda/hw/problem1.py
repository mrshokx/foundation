def remove_empty_strings(strings: list[str]) -> list[str]:
    natija = []
    for i in strings:
        if i!="":
            natija.append(i)
    return natija

print(remove_empty_strings(["salom", "", "hello", ""]))  # Output: ["salom", "hello"]
print(remove_empty_strings(["a", "b", "", "c"]))          # Output: ["a", "b", "c"]