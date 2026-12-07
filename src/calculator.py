"""Simple calculator operations."""
import pytest


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
def percentage(value, percent):
    """Calculate a percentage of a value."""
    if percent < 0:
        raise ValueError("Percentage cannot be negative")
    return value * percent / 100
def test_percentage():
    assert percentage(200, 10) == 20


def test_percentage_zero():
    assert percentage(200, 0) == 0


def test_negative_percentage():
    with pytest.raises(ValueError):
        percentage(200, -10)
