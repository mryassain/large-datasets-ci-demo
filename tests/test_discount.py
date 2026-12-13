import pytest

from scoring.discount import apply_discount


def test_twenty_percent_off():
    assert apply_discount(50.0, 20) == 40.0


def test_percent_must_be_valid():
    with pytest.raises(ValueError):
        apply_discount(50.0, 120)
