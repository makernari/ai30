import httpx

url = "https://jsonplaceholder.typicode.com/comments"
response = httpx.get(url, params={"postId": 1}, timeout=10)
response.raise_for_status()
comments = response.json()
print(len(comments), "개 | 첫 댓글 번호:", comments[0]["id"])
