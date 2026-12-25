from urllib.parse import urlsplit

for url in ["https://jsonplaceholder.typicode.com/posts/1",
            "https://jsonplaceholder.typicode.com/posts?userId=1"]:
    parts = urlsplit(url)
    print(parts.netloc, "|", parts.path, "|", parts.query or "(조건 없음)")
