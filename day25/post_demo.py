import httpx

url = "https://jsonplaceholder.typicode.com/posts"
letter = {"title": "오늘의 운세", "body": "작은 도전이 큰 기쁨이 돼요", "userId": 1}
response = httpx.post(url, json=letter, timeout=10)
print("상태 코드:", response.status_code)
print(response.json())
