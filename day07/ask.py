count = 0
while True:
    sign = input("별자리(끝내려면 q): ")
    if sign == "q":
        break
    if sign == "":
        continue
    count += 1
    print(f"{sign} 접수!")
print(f"모두 {count}명 접수했어요.")
