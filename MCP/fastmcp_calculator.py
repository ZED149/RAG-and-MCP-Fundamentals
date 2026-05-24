

# libraries
from fastmcp import FastMCP


# creating mcp object
mcp = FastMCP(name="Calculator")

# defining tool
# addition
@mcp.tool(
    name="addition",
    description="Adds two numbers",
    tags=["math", "arithmetic"]
)
def add(x: float, y: float) -> float:
    """Adds the two numbers

    Args:
        x (float): first number to be added
        y (float): second number to be added

    Returns:
        float: _description_
    """
    return x + y

# subtraction
@mcp.tool(
    name="subtraction",
    description="Subtract two numbers",
    tags=["math", "arithmetic"]
)
def add(x: float, y: float) -> float:
    """Subtract the two numbers

    Args:
        x (float): first number to be subtracted
        y (float): second number to be subtracted

    Returns:
        float: _description_
    """
    return x - y

# multiplay
@mcp.tool(
    name="multiply",
    description="Multiply two numbers",
    tags=["math", "arithmetic"]
)
def add(x: float, y: float) -> float:
    """Multiply the two numbers

    Args:
        x (float): first number to be multiplied
        y (float): second number to be multiplied

    Returns:
        float: _description_
    """
    return x * y

# divide
@mcp.tool(
    name="divide",
    description="Divides two numbers",
    tags=["math", "arithmetic"]
)
def add(x: float, y: float) -> float:
    """Divides the two numbers

    Args:
        x (float): first number to be divided
        y (float): second number to be divided

    Returns:
        float: _description_
    """
    return x / y


# calling/running the mcp
mcp.run()   # Run MCP, STDIO by default