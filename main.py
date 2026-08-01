from __future__ import annotations

from mcp.server.fastmcp import FastMCP


# Create MCP server
mcp = FastMCP("Math MCP Server")


# Helper function for input validation
def _as_number(x) -> float:
    """
    Convert input into a number.
    Raises error if input is invalid.
    """
    try:
        return float(x)
    except (ValueError, TypeError):
        raise ValueError(f"Invalid number: {x}")


@mcp.tool()
def add(a, b) -> float:
    """
    Add two numbers.
    """
    return _as_number(a) + _as_number(b)


@mcp.tool()
def subtract(a, b) -> float:
    """
    Subtract second number from first number.
    """
    return _as_number(a) - _as_number(b)


@mcp.tool()
def multiply(a, b) -> float:
    """
    Multiply two numbers.
    """
    return _as_number(a) * _as_number(b)


@mcp.tool()
def divide(a, b) -> float:
    """
    Divide first number by second number.
    """
    num1 = _as_number(a)
    num2 = _as_number(b)

    if num2 == 0:
        raise ValueError("Cannot divide by zero")

    return num1 / num2


@mcp.tool()
def mod(a, b) -> float:
    """
    Return remainder after division.
    """
    num1 = _as_number(a)
    num2 = _as_number(b)

    if num2 == 0:
        raise ValueError("Cannot calculate modulus with zero")

    return num1 % num2


@mcp.tool()
def power(a, b) -> float:
    """
    Calculate a raised to the power b.
    Example: power(2,3) = 8
    """
    return _as_number(a) ** _as_number(b)


def main():
    """
    Start MCP server.
    """
    mcp.run()


if __name__ == "__main__":
    main()