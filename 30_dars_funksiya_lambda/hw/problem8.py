def merge_lists(list1: list, list2: list) -> list:
    new=[]
    new=list1+list2
    return new

print(merge_lists([1, 2], [3, 4]))       # Output: [1, 2, 3, 4]
print(merge_lists(["a"], ["b", "c"]))    # Output: ["a", "b", "c"]