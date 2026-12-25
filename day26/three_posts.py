import asyncio
import time
import httpx

async def get_id(client, number):
    url = f"https://jsonplaceholder.typicode.com/posts/{number}"
    response = await client.get(url)
    response.raise_for_status()
    return response.json()["id"]

async def main():
    start = time.perf_counter()
    async with httpx.AsyncClient(timeout=10) as client:
        ids = await asyncio.gather(get_id(client, 1), get_id(client, 2), get_id(client, 3))
    print("받은 글 번호:", ids)
    print(f"걸린 시간: {time.perf_counter() - start:.1f}초")

asyncio.run(main())
