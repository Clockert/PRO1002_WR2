"""
Calculator module for Exercise 8: Simple Calculator Module
Contains basic mathematical operations
"""

def add(x, y):
    """Add two numbers"""
    return x + y

def subtract(x, y):
    """Subtract y from x"""
    return x - y

def multiply(x, y):
    """Multiply two numbers"""
    return x * y

def divide(x, y):
    """Divide x by y, raises ZeroDivisionError if y is 0"""
    if y == 0:
        raise ZeroDivisionError("Cannot divide by zero!")
    return x / y
