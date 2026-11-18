from fastmcp import FastMCP

mcp = FastMCP("First Project")

### Defining my tools
@mcp.tool()
def get_weather(location: str) -> str:
    """Get the weather for a given location"""
    return f"The weather in {location} is sunny"

@mcp.tool()
def calculate(expression: str) -> float:
    """Calculate the result of a mathematical expression"""
    try:
        return eval(expression)
    except Exception as e:
        return f"Error: {e}"

@mcp.tool()
def convert_currency(amount: float, from_currency: str, to_currency: str) -> str:
    """Convert a currency to another currency"""
    try:
        return f"The conversion of {amount} {from_currency} to {to_currency} is {amount * 1.2}"
    except Exception as e:
        return f"Error: {e}"


### Run the server
if __name__ == "__main__":
    mcp.run() # this is the way where MCp server is running in stdion mode

    # mcp.run(transport="sse", host="0.0.0.0", port=8000) # This is http or SSE protocol


