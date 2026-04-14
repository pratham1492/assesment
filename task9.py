lst = list(map(int, input("Enter list elements=").split()))
lst = list(set(lst))
lst.sort()
if len(lst) < 2:
    print("No second smallest number")
else:
    print("Second smallest:", lst[1])