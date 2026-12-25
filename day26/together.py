import asyncio
import time

async def draw(sign):
    await asyncio.sleep(1)
    return f"{sign} 운세 완성"

async def main():
    start = time.perf_counter()
    results = await asyncio.gather(draw("양자리"), draw("게자리"), draw("물병자리"))
    for result in results:
        print(result)
    print(f"걸린 시간: {time.perf_counter() - start:.1f}초")

asyncio.run(main())
