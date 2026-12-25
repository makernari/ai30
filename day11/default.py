def lucky_number(sign, base=7):
    return base + len(sign)

print(lucky_number("양자리"))
print(lucky_number("양자리", 1))
print(lucky_number(sign="물병자리", base=2))
