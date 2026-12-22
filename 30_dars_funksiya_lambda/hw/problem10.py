def sum_even_numbers(numbers: list[int]) -> int:
    sum=0
    for i in numbers:
        if i%2==0:
            sum+=i
    return sum

print(sum_even_numbers([1, 2, 3, 4, 5]))   # Output: 6
print(sum_even_numbers([10, 15, 20]))      # Output: 30