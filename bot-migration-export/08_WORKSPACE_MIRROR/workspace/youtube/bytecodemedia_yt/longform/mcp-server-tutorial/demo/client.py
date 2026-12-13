# client.py - connect to the notes server over stdio (mcp 2.3.0)
import asyncio, json
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

params = StdioServerParameters(command="python", args=["server.py"])

async def main():
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            print("tools:", [t.name for t in tools.tools])
            print("schema:", json.dumps(tools.tools[0].input_schema["properties"]))
            r = await session.call_tool("add_note",
                {"title": "Redis TTL", "body": "set EX on cache keys, 300s"})
            print("add_note ->", r.content[0].text)
            r = await session.call_tool("search_notes", {"query": "redis"})
            print("search_notes ->", json.dumps(r.structured_content))
            c = await session.read_resource("notes://count")
            print("notes://count ->", c.contents[0].text)

asyncio.run(main())
