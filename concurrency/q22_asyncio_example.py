# Q22: Asyncio outperforming threading
import asyncio, time

async def coro(n):
    await asyncio.sleep(n)
    return n

async def main():
    start = time.time()
    results = await asyncio.gather(*(coro(i) for i in range(5)))
    print("Results:", results, "Time:", time.time()-start)

asyncio.run(main())