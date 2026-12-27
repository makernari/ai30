from gemini import wait_seconds
import httpx

print(wait_seconds(httpx.Response(429, headers={"Retry-After": "60"}), 0))
