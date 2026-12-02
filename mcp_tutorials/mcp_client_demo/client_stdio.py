import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


### Server parameters

async def main():
    server_prams = StdioServerParameters(
    command="python", #  This is the command to run the server
    args=["server.py"] # Argument to the command
    )
    
    # connect to the server
    async with stdio_client(server_prams) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()

            # List available tools

            tools_result = await session.list_tools()
            print("Available tools:")
            for tool in tools_result.tools:
                print(f"- {tool.name}: {tool.description}")
            
            # call our calculator tool

            result = await session.call_tool("calculate", arguments={"expression": "2 + 2"})
            print(f"2 + 2= {result.content[0].text}")


if __name__ == "__main__":
    asyncio.run(main())
    






