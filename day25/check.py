import httpx

for number in [1, 9999]:
    url = f"https://jsonplaceholder.typicode.com/posts/{number}"
    try:
        response = httpx.get(url, timeout=10)
        response.raise_for_status()
        print(number, "성공:", response.json()["title"][:20])
    except httpx.HTTPStatusError as e:
        print(number, "실패: 상태 코드", e.response.status_code)
