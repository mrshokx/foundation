def find_min_max(numbers: list[int]) -> tuple[int, int]:
    mini=min(numbers)
    maxi=max(numbers)
    new=[]
    new.append(mini)
    new.append(maxi)
    return tuple(new)

print(find_min_max([3, 5, 1, 8]))       # Output: (1, 8)
print(find_min_max([-10, 0, 10]))       # Output: (-10, 10)