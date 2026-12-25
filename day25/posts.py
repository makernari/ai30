import httpx
from pydantic import BaseModel

class Post(BaseModel):
    userId: int
    id: int
    title: str
    body: str

url = "https://jsonplaceholder.typicode.com/posts"
response = httpx.get(url, params={"userId": 1}, timeout=10)
response.raise_for_status()
print("보낸 주소:", response.url)
posts = [Post.model_validate(item) for item in response.json()]
print(len(posts), "개 | 첫 글 번호:", posts[0].id)
