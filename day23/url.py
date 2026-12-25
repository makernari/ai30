from urllib.parse import urlsplit

url = "https://jsonplaceholder.typicode.com/comments?postId=1"
parts = urlsplit(url)
print("약속:", parts.scheme)
print("가게:", parts.netloc)
print("창구:", parts.path)
print("조건:", parts.query)
