d={1: 50, 2: 30, 3: 40, 4: 20}
items = list(d.items())
for i in range(len(items)):
    for j in range(i + 1, len(items)):
        if items[i][1] > items[j][1]:
            items[i], items[j] = items[j], items[i]
asc_dict = {}
for i in items:
    asc_dict[i[0]] = i[1]
print("Ascending:", asc_dict)
for i in range(len(items)):
    for j in range(i + 1, len(items)):
        if items[i][1] < items[j][1]:
            items[i], items[j] = items[j], items[i]
desc_dict = {}
for i in items:
    desc_dict[i[0]] = i[1]
print("Descending:", desc_dict)