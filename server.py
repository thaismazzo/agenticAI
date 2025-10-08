from mcp.server.fastmcp import FastMCP

mcp = FastMCP("langgraph")


@mcp.tool()
def sum(a: float, b: float) -> float:
    """Args: receives numbers a and b
    Returns: sum of a and b."""
    return a+b


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Args: receives numbers a and b
    Returns: multiplication of a and b."""
    return a*b


def main():

    mcp.run()

main()