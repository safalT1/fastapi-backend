# Async 

async def get_data():
    await asyncio.sleep(5)
    return "Data received"