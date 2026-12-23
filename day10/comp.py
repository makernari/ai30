numbers = [1, 2, 3]
doubled = []
for n in numbers:
    doubled.append(n * 2)
print(doubled)
print([n * 2 for n in numbers])
print([n for n in numbers if n != 2])
