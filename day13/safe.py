text = input("행운의 숫자(1~9): ")
try:
    number = int(text)
    print(f"행운의 숫자 {number}, 좋아요!")
except ValueError:
    print("숫자로 입력해 주세요.")
print("프로그램은 계속 돌아가요.")
