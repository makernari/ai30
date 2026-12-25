from fortune import SIGNS, make_fortune

for sign in SIGNS[:3]:
    card = make_fortune("코비", sign)
    print(f"{sign}: 행운의 숫자 {card['lucky_number']}")
