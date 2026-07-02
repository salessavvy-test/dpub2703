#!/usr/bin/env python3
"""
Simple module to add two numbers.
"""

def add_two_numbers(a, b):
    """
    Add two numbers together and return the result.

    Args:
        a: First number (int or float)
        b: Second number (int or float)

    Returns:
        The sum of a and b
    """
    return a + b


def main():
    """
    Main function to demonstrate adding two numbers.
    """
    num1 = 5
    num2 = 7
    result = add_two_numbers(num1, num2)
    print(f"Adding {num1} + {num2} = {result}")

    # Example with different numbers
    x = 10.5
    y = 3.2
    result2 = add_two_numbers(x, y)
    print(f"Adding {x} + {y} = {result2}")


if __name__ == "__main__":
    main()
