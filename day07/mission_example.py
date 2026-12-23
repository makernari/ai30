signs = ["물병자리", "양자리", "사자자리"]
number = 0
for sign in signs:
    number += 1
    print(f"{number}. {sign}의 운세를 준비해요")
n = 3
while n > 0:
    print(f"{n}초 뒤 공개")
    n -= 1
print("운세 공개!")
