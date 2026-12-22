def count_positive_numbers(numbers: list[int]) -> int:
    sum=0
    for i in numbers:
        if i > 0:
            sum+=1
    return sum

print(count_positive_numbers([-1, 2, 3, -4, 5]))   # Output: 3
print(count_positive_numbers([-10, -5, 0, 1]))     # Output: 1