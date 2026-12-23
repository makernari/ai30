raw = input("별자리들을 쉼표로: ")
parts = raw.split(",")
print(parts)
signs = [p.strip() for p in parts if p.strip()]
print(signs)
print(sorted(set(signs)))
