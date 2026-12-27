import httpx

url = "https://jsonplaceholder.typicode.com/posts/1"
try:
    httpx.get(url, timeout=0.001)
except httpx.TimeoutException as e:
    print("시간 초과:", type(e).__name__)

response = httpx.get(url, timeout=10)
print("넉넉히 기다리면:", response.status_code)
