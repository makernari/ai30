from urllib.parse import urlsplit

parts = urlsplit("https://example.com/fortune?sign=aquarius")
print(parts.path, parts.query)
