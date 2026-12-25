import requests

url = "https://jsonplaceholder.typicode.com/posts/1"
response = requests.get(url, timeout=10)
print("상태 코드:", response.status_code)
print("본문 형식:", response.headers["Content-Type"])
data = response.json()
print(type(data).__name__, "| 제목:", data["title"][:20])
