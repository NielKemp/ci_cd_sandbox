"""Core arithmetic functions."""

from __future__ import annotations

import numbers
from collections.abc import Iterable


def _check_number(value: object, name: str) -> None:
    if isinstance(value, bool) or not isinstance(value, numbers.Real):
        raise TypeError(f"{name} must be a number, got {type(value).__name__} : {value!r}")


def add(a: float, b: float) -> float:
    _check_number(a, "a")
    _check_number(b, "b")
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b


def mean(values: Iterable[float]) -> float:
    items = list(values)
    if not items:
        raise ValueError("mean() requires at least one value")
    return sum(items) / len(items)
