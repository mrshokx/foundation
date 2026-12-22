def get_unique_elements(elements: list) -> list:
    elements=set(elements)
    elements=list(elements)
    return elements

print(get_unique_elements([1, 2, 2, 3, 3, 3]))   # Output: [1, 2, 3]
print(get_unique_elements(["a", "b", "a"]))      # Output: ["a", "b"]