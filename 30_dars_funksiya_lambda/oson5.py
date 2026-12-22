def multiply_by_index(numbers: list[int]) -> list[int]:
    return [num*numbers[num] for num in range(len(numbers))]

print(multiply_by_index([1, 2, 3, 4]))    # Output: [0, 2, 6, 12]
print(multiply_by_index([5, 10, 15]))     # Output: [0, 10, 30]