import asyncio

class MockProvider:
    name = "mock"
    async def generate(self, message: str) -> str:
        await asyncio.sleep(0.1)
        return f"Mock response to: {message}"