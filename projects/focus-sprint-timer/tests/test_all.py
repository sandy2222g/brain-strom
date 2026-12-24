import itertools

import pytest
from focussprint import build_schedule, total_work


def test_default_60_min_schedule():
    sched = build_schedule(60)
    assert [(b["kind"], b["minutes"], b["start"]) for b in sched] == [
        ("work", 25, 0),
        ("short", 5, 25),
        ("work", 25, 30),
    ]


def test_long_break_after_every_nth_sprint():
    sched = build_schedule(200, work_min=25, short_min=5, long_min=15, sprints_per_long=4)
    kinds = [b["kind"] for b in sched]
    # Four sprints, with the long break after the 4th one.
    assert kinds[:8] == ["work", "short", "work", "short", "work", "short", "work", "long"]
    long_block = sched[7]
    # 3 sprints (75) + 3 shorts (15) = 90, then the 4th sprint runs 90-115.
    assert long_block == {"kind": "long", "minutes": 15, "start": 115}


def test_stops_before_overrun():
    sched = build_schedule(60)
    end = max(b["start"] + b["minutes"] for b in sched)
    assert end <= 60
    # The next work block (would start at 55) would end at 80, so it is not added.
    assert sum(1 for b in sched if b["kind"] == "work") == 2


def test_total_work_sums_only_work_blocks():
    sched = build_schedule(200)
    expected = sum(b["minutes"] for b in sched if b["kind"] == "work")
    assert total_work(sched) == expected
    assert total_work(sched) == 25 * sum(1 for b in sched if b["kind"] == "work")


def test_total_work_empty_schedule():
    assert total_work([]) == 0


@pytest.mark.parametrize(
    "kwargs",
    [
        {"total_min": 0},
        {"total_min": -5},
        {"total_min": 60, "work_min": 0},
        {"total_min": 60, "short_min": 0},
        {"total_min": 60, "long_min": 0},
        {"total_min": 60, "sprints_per_long": 0},
    ],
)
def test_invalid_input_raises(kwargs):
    with pytest.raises(ValueError):
        build_schedule(**kwargs)


def test_no_trailing_break():
    for total in range(1, 300):
        sched = build_schedule(total)
        if sched:
            assert sched[-1]["kind"] == "work"


def test_blocks_are_contiguous():
    sched = build_schedule(180)
    for prev, nxt in itertools.pairwise(sched):
        assert nxt["start"] == prev["start"] + prev["minutes"]


def test_bool_rejected():
    with pytest.raises(ValueError):
        build_schedule(True)
    with pytest.raises(ValueError):
        build_schedule(60, work_min=True)
