def get_negative_numbers(numbers: list[int]) -> list[int]:
    return [num for num in numbers if num<0]

print(get_negative_numbers([3, -1, 5, -7]))       
print(get_negative_numbers([-10, 5, 9, -3]))        