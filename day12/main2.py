from fortune import make_fortune
from datetime import date

card = make_fortune("모모", "사자자리")
print(date.today(), card["message"])
