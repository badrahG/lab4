import pytest
from sum import sum_numbers

def test_sum_positive():
    assert sum_numbers(1, 2) == 3

def test_sum_negative():
    assert sum_numbers(-1, -2) == -3

def test_sum_invalid():
    with pytest.raises(ValueError, match="Тоог оруулах шаардлагатай!"):
        sum_numbers("a", 2)


        
