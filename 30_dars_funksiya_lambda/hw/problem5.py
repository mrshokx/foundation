def reverse_strings(strings: list[str]) -> list[str]:
    new=[]
    for i in strings:
        new.append(i[::-1])
    return new

print(reverse_strings(["salom", "dunyo"]))    # Output: ["molas", "oynud"]
print(reverse_strings(["abc", "123"]))        # Output: ["cba", "321"]