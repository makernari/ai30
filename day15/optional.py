from typing import Optional

def greet(nickname: str, sign: Optional[str] = None) -> str:
    if sign is None:
        return f"{nickname}님, 반가워요!"
    return f"{nickname}님({sign}), 반가워요!"

print(greet("코비"))
print(greet("모모", "사자자리"))
