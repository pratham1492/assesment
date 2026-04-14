d = {1: 50, 2: 80, 3: 30, 4: 90, 5: 60}
values = list(d.values())
values.sort(reverse=True)
top3 = values[:3]
print("Highest 3 values:", top3)