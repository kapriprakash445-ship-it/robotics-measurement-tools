import math
import pytest
from rmtools import measurement as m


def test_mean_and_std():
    data = [10.0, 12.0, 14.0]
    assert m.mean(data) == 12.0
    assert m.sample_std(data) == pytest.approx(2.0)


def test_uncertainty():
    data = [10.0, 12.0, 14.0]
    assert m.standard_uncertainty(data) == pytest.approx(2.0 / math.sqrt(3))
    assert m.expanded_uncertainty(data) == pytest.approx(4.0 / math.sqrt(3))


def test_relative_error():
    assert m.relative_error(101.0, 100.0) == pytest.approx(1.0)
    with pytest.raises(ValueError):
        m.relative_error(1.0, 0.0)


def test_linear_calibration_perfect_line():
    raw = [0, 1, 2, 3, 4]
    ref = [1, 3, 5, 7, 9]  # ref = 2 * raw + 1
    slope, intercept, r2 = m.linear_calibration(raw, ref)
    assert slope == pytest.approx(2.0)
    assert intercept == pytest.approx(1.0)
    assert r2 == pytest.approx(1.0)
    assert m.apply_calibration(10, slope, intercept) == pytest.approx(21.0)


def test_moving_average():
    assert m.moving_average([1, 2, 3, 4, 5], 3) == [2.0, 3.0, 4.0]
    with pytest.raises(ValueError):
        m.moving_average([1, 2], 5)


def test_errors():
    with pytest.raises(ValueError):
        m.mean([])
    with pytest.raises(ValueError):
        m.sample_std([1.0])
