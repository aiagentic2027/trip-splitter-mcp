import asyncio
from fastmcp import FastMCP

mcp = FastMCP("Trip Splitter Service", version="0.1.0")


@mcp.tool
async def hello(name:str) ->str:
    """Use this when you want to check that the Trip Splitter Server is running."""
    return f"Hello {name} from Trip Splitter Service!"

async def amain():
    await mcp.run_async()

def main():
    asyncio.run(amain())

if __name__ == "__main__":
    main()