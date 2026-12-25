import httpx

response = httpx.get("https://jsonplaceholder.typicode.com/posts/9999", timeout=10)
print("상태 코드:", response.status_code)
data = response.json()
print("제목:", data["title"])
