import fortune

print(len(fortune.SIGNS), "개의 별자리")
card = fortune.make_fortune("코비", "물병자리")
print(card["message"])
