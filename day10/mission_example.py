raw = " 사자자리 ,게자리,, 사자자리, 처녀자리 "
signs = [p.strip() for p in raw.split(",") if p.strip()]
print(signs)
kinds = sorted(set(signs))
print(f"모두 {len(signs)}개, 종류 {len(kinds)}개: {kinds}")
best = ("사자자리", 1)
sign, number = best
print(f"{sign}의 행운의 숫자는 {number}")
