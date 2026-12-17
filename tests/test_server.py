from fastmcp import Client
from trip_splitter.server import mcp

async def test_hello_is_listed() -> None:
    async with Client(mcp) as client:
        tools = await client.list_tools()

    assert [tool.name for tool in tools] == ["hello"]

async def test_hello_greets_by_name() -> None:
    async with Client(mcp) as client:
        result  = await client.call_tool("hello", {"name":"Alice"})

    assert result.data == "Hello Alice from Trip Splitter Service!"