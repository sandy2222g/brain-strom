import pytest
from tipsplit.core import split_bill


def test_zero_tip_even_split():
    assert split_bill(3000, 3, 0) == [1000, 1000, 1000]


def test_three_way_split_remainder_goes_to_first():
    # 1000 cents over 3 people: 334, 333, 333
    assert split_bill(1000, 3, 0) == [334, 333, 333]


def test_one_person_pays_everything_with_tip():
    # 20% of 2500 = 500 tip; total 3000
    assert split_bill(2500, 1, 20) == [3000]


def test_tip_rounds_half_up():
    # 5 cents * 10% = 0.5 cent -> rounds up to 1 cent tip
    assert split_bill(5, 1, 10) == [6]
    # 4 cents * 10% = 0.4 cent -> rounds down to 0
    assert split_bill(4, 1, 10) == [4]


def test_fractional_tip_percentage_is_exact():
    # 18.5% of 1000 = 185 cents exactly
    assert split_bill(1000, 1, 18.5) == [1185]


@pytest.mark.parametrize("people", [0, -1])
def test_invalid_people_rejected(people):
    with pytest.raises(ValueError):
        split_bill(1000, people, 10)


def test_non_integer_people_rejected():
    with pytest.raises(ValueError):
        split_bill(1000, 2.0, 10)


def test_negative_total_rejected():
    with pytest.raises(ValueError):
        split_bill(-1, 2, 10)


@pytest.mark.parametrize("tip", [-5, float("nan"), float("inf"), float("-inf")])
def test_invalid_tip_rejected(tip):
    with pytest.raises(ValueError):
        split_bill(1000, 2, tip)


def test_non_numeric_tip_raises_type_error():
    with pytest.raises(TypeError):
        split_bill(1000, 2, "10")
    with pytest.raises(TypeError):
        split_bill(1000, 2, True)


@pytest.mark.parametrize(
    "total, people, tip",
    [
        (1, 7, 0),
        (9999, 6, 15),
        (12345, 4, 17.5),
        (100, 3, 33.33),
        (0, 5, 20),
    ],
)
def test_shares_sum_to_total_plus_tip(total, people, tip):
    shares = split_bill(total, people, tip)
    expected_tip = int((total * tip / 100) + 0.5) if tip else 0
    assert len(shares) == people
    assert sum(shares) == total + expected_tip
    # Everyone except the first payer pays the same base share.
    assert len(set(shares[1:])) <= 1
    assert all(s >= 0 for s in shares)
