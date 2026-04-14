main_list=list(map(int, input("Enter main list elements=").split()))
sub_list=list(map(int, input("Enter sublist elements=").split()))
found = False
for i in range(len(main_list) - len(sub_list) + 1):
    if main_list[i:i+len(sub_list)] == sub_list:
        found = True
        break
print(found)