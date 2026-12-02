import asyncio
from mcp import ClientSession
from mcp.client.sse import sse_client

async def main():
    async with sse_client("http://127.0.0.1:8000/sse") as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:

            # Initilize the connection

            await session.initialize()

            # List of available tools

            tools_result = await session.list_tools()
            print("Available tools:")
            for tool in tools_result.tools:
                print(f"- {tool.name}: {tool.description}")

            
            # calling one of the tools name calculator

            result = await session.call_tool("calculate", arguments={"expression": "2 + 2"})
            print(f"2 + 2= {result.content[0].text}")

            # calling one of the tools name get_weather

            result = await session.call_tool("get_weather", arguments={"location": "New York"})
            print(f"Weather in New York: {result.content[0].text}")

            # calling one of the tools name convert_currency

            result = await session.call_tool("convert_currency", arguments={"amount": 100, "from_currency": "USD", "to_currency": "EUR"})
            print(f"100 USD = {result.content[0].text}")


if __name__ == "__main__":
    asyncio.run(main())