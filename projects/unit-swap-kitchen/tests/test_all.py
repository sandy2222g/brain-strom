import math

import pytest
from unitswap.core import convert, format_amount, scale


def test_scale_up():
    assert scale(200, 2, 4) == pytest.approx(400)


def test_scale_down():
    assert scale(300, 6, 2) == pytest.approx(100)


def test_scale_rejects_bad_servings_and_amount():
    with pytest.raises(ValueError):
        scale(1, 0, 4)
    with pytest.raises(ValueError):
        scale(1, 2, 0.5)
    with pytest.raises(ValueError):
        scale(math.nan, 2, 4)
    with pytest.raises(ValueError):
        scale(math.inf, 2, 4)


def test_convert_g_to_oz():
    assert convert(28.3495, "g", "oz") == pytest.approx(1.0)
    assert convert(1, "lb", "g") == pytest.approx(453.592)


def test_convert_cup_to_ml():
    assert convert(1, "cup", "ml") == pytest.approx(240)
    assert convert(2, "tbsp", "tsp") == pytest.approx(6)


def test_convert_mass_volume_mix_raises():
    with pytest.raises(ValueError):
        convert(1, "g", "ml")
    with pytest.raises(ValueError):
        convert(1, "cup", "lb")


def test_convert_unknown_unit_raises():
    with pytest.raises(ValueError):
        convert(1, "pinch", "g")
    with pytest.raises(ValueError):
        convert(1, "g", "stone")


def test_format_amount():
    assert format_amount(1.5) == "1.5"
    assert format_amount(1.50) == "1.5"
    assert format_amount(2.0) == "2"
    assert format_amount(3.14159) == "3.14"
    assert format_amount(-0.001) == "0"


def test_non_numeric_servings_raises_type_error():
    with pytest.raises(TypeError):
        scale(1, True, 4)
    with pytest.raises(TypeError):
        scale(1, 2, "4")


def test_format_amount_rejects_non_finite():
    with pytest.raises(ValueError):
        format_amount(math.nan)
    with pytest.raises(ValueError):
        format_amount(math.inf)
