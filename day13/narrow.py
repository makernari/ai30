text = input("행운의 숫자(1~9): ")
try:
    number = int(text)
except ValueError:
    print("숫자로 입력해 주세요.")
else:
    print(f"행운의 숫자 {numbr}")
