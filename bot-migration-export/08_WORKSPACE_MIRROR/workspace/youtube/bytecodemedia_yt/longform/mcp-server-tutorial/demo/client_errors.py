# client_errors.py - what the model sees when a call is wrong (mcp 2.3.0)
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

params = StdioServerParameters(command="python", args=["server.py"])

async def main():
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            r = await session.call_tool("search_notes", {"limit": 2})
            print("is_error:", r.is_error)
            print(r.content[0].text[:120])
            r = await session.call_tool("search_notes", {"query": "kafka"})
            print("no match ->", r.structured_content)

asyncio.run(main())
