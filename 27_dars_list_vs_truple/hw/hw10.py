arr = [1, 4, 7, 9]

if arr == sorted(arr):
    print("o'sish")
elif arr == sorted(arr, reverse=True):
    print("kamayish")
else:
    print("tartibsiz")