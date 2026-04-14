lst=[1, 1, 1, 5, 5, 3, 1, 3, 3, 1, 4, 4, 4, 2, 2, 2, 2]
freq = {}
for i in lst:
    if i in freq:
        freq[i] = freq[i] + 1
    else:
        freq[i] = 1
for key in sorted(freq):
    print(key, ":", freq[key], end=" , ")