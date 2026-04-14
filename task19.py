def unique_list(lst):
    new_list = []
    for i in lst:
        if i not in new_list:
            new_list.append(i)
    return new_list
lst = list(map(int, input("Enter list elements=").split()))
print(unique_list(lst))