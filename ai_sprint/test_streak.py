import pytest

def add_minutes(total: int, minutes: int) -> int:
    if minutes < 0:
        raise ValueError("Minutes cannot be negative!")
    return total + minutes

def test_add_minutes() -> None:
    assert add_minutes(30, 15) == 45

def test_negative_minutes() -> None:
    with pytest.raises(ValueError):
        add_minutes(30, -5)