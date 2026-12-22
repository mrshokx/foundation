def extract_even_numbers(numbers: list[int]) -> list[int]:
    return [num for num in numbers if num%2==0]

# print(extract_even_numbers([1, 2, 3, 4, 5, 6]))     
print(extract_even_numbers([7, 9, 12, 18]))         