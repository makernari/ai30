import time

def draw(sign):
    time.sleep(1)
    return f"{sign} 운세 완성"

start = time.perf_counter()
for sign in ["양자리", "게자리", "물병자리"]:
    print(draw(sign))
print(f"걸린 시간: {time.perf_counter() - start:.1f}초")
