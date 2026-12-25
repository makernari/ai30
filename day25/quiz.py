import httpx

response = httpx.get("https://jsonplaceholder.typicode.com/posts/9999", timeout=10)
print(response.status_code, response.json())
