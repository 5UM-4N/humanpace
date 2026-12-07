import math
import random
import statistics

import pytest

from humanpace import click_point, mouse_path, replay, typing_plan
from humanpace.plan import smootherstep


def test_path_ends_exactly_on_target():
    for seed in range(20):
        path = mouse_path((10, 10), (700, 400), random.Random(seed))
        assert (path[-1].x, path[-1].y) == (700, 400)


def test_path_is_not_a_straight_line():
    path = mouse_path((0, 0), (800, 0), random.Random(3), overshoot=False)
    assert max(abs(s.y) for s in path) > 3


def test_ease_in_out_starts_and_ends_slowly():
    path = mouse_path((0, 0), (600, 0), random.Random(1), overshoot=False, curviness=0)
    xs = [0.0] + [s.x for s in path]
    gaps = [b - a for a, b in zip(xs, xs[1:])]
    mid = gaps[len(gaps) // 2]
    assert gaps[0] < mid / 3 and gaps[-1] < mid / 3


def test_smootherstep_bounds():
    assert smootherstep(0) == 0 and smootherstep(1) == 1 and smootherstep(0.5) == 0.5


def test_same_point_does_not_crash():
    path = mouse_path((5, 5), (5, 5), random.Random(0))
    assert len(path) == 1


def test_overshoot_goes_past_then_returns():
    seen = False
    for seed in range(30):
        path = mouse_path((0, 0), (1000, 0), random.Random(seed))
        if max(s.x for s in path) > 1000.5:
            seen = True
            assert path[-1].x == 1000
    assert seen


def test_speed_makes_moves_faster():
    slow = sum(s.delay for s in mouse_path((0, 0), (800, 300), random.Random(1), speed=0.5))
    fast = sum(s.delay for s in mouse_path((0, 0), (800, 300), random.Random(1), speed=2))
    assert fast < slow / 2


def test_seed_is_reproducible():
    a = mouse_path((0, 0), (500, 500), random.Random(42))
    b = mouse_path((0, 0), (500, 500), random.Random(42))
    assert a == b
    assert typing_plan("hello world", random.Random(7)) == typing_plan(
        "hello world", random.Random(7)
    )


def test_click_point_stays_inside_box():
    box = {"x": 100, "y": 50, "width": 80, "height": 30}
    rng = random.Random(5)
    pts = [click_point(box, rng) for _ in range(500)]
    assert all(100 <= x <= 180 and 50 <= y <= 80 for x, y in pts)
    assert len({p for p in pts}) > 400  # actually random, not always the centre


def test_keystroke_delays_are_human_shaped():
    text = "the quick brown fox jumps over the lazy dog " * 20
    delays = [s.delay for s in typing_plan(text, random.Random(1), wpm=60)]
    mean = statistics.mean(delays)
    assert 0.12 < mean < 0.22  # 60 wpm is about 0.2 s per key, plus pauses
    assert statistics.pstdev(delays) > 0.04  # not metronome-regular
    assert min(delays) >= 0.02


def test_pauses_after_sentence_end():
    plan = typing_plan("Hi. Yo", random.Random(2))
    after_dot = plan[3].delay  # the space after "."
    base = statistics.mean(s.delay for s in typing_plan("abababababab", random.Random(2)))
    assert after_dot > base


def test_speed_scales_typing():
    slow = sum(s.delay for s in typing_plan("hello there friend", random.Random(1), speed=0.5))
    fast = sum(s.delay for s in typing_plan("hello there friend", random.Random(1), speed=2))
    assert fast < slow / 2


@pytest.mark.parametrize("seed", range(40))
def test_typos_are_always_corrected(seed):
    text = "Hello, World! Typos get fixed: 42 times; Ünïcode too.\nSecond line."
    plan = typing_plan(text, random.Random(seed), typo_rate=0.3)
    assert replay(plan) == text


def test_typos_actually_happen():
    plan = typing_plan(
        "a long sentence with many letters in it " * 3, random.Random(0), typo_rate=0.2
    )
    assert any(s.kind == "backspace" for s in plan)


def test_no_typos_by_default():
    plan = typing_plan("no mistakes here", random.Random(0))
    assert all(s.kind == "key" for s in plan)
    assert "".join(s.text for s in plan) == "no mistakes here"


def test_path_is_smooth_not_jumpy():
    path = mouse_path((0, 0), (900, 600), random.Random(9), overshoot=False)
    step = max(math.hypot(b.x - a.x, b.y - a.y) for a, b in zip(path, path[1:]))
    assert step < 60
