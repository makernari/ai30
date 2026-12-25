import asyncio

async def draw(sign):
    await asyncio.sleep(1)
    return f"{sign} 운세 완성"

async def main():
    result = draw("양자리")
    print(result)

asyncio.run(main())
