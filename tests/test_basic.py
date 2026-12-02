def add(a, b):
    return a + b


def test_add():
    result = add(2, 3)
    assert result == 5


def test_add_zero():
    result = add(5, 0)
    assert result == 5


def test_add_negative():
    result = add(-2, -3)
    assert result == -5

import pytest


def divide(a, b):
    if b == 0:
        raise ValueError("除数不能为 0")

    return a / b


def test_divide():
    assert divide(10, 2) == 5


def test_divide_zero():
    with pytest.raises(ValueError):
        divide(10, 0)\

import pytest


@pytest.fixture
def test_data():
    data = [80, 90, 100]
    return data


def test_average(test_data):
    assert sum(test_data) / len(test_data) == 90