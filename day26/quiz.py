import asyncio
import time

async def wait(seconds):
    await asyncio.sleep(seconds)
    return seconds

async def main():
    start = time.perf_counter()
    await asyncio.gather(wait(1), wait(1), wait(2))
    print(f"걸린 시간: {time.perf_counter() - start:.1f}초")

asyncio.run(main())
