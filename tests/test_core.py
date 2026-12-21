import pytest

from tinycalc import add, divide, mean, multiply, subtract


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(5, 3) == 2


def test_multiply():
    assert multiply(4, 2.5) == 10


def test_divide():
    assert divide(9, 3) == 3




def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)


@pytest.mark.parametrize(("values", "expected"), [([1, 2, 3], 2), ([5], 5), ((2.5, 3.5), 3)])
def test_mean(values, expected):
    assert mean(values) == expected

@pytest.mark.parametrize("bad", ["2", None, [1], True])    
def test_add_rejects_non_numbers(bad):
    with pytest.raises(TypeError, match = "Must be a number"):
        add(bad, 3)
    with pytest.raises(TypeError, match = "Must be a number"):
        add(3, bad)


def test_mean_empty():
    with pytest.raises(ValueError):
        mean([])
