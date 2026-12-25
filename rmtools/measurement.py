"""Basic measurement technology tools: statistics, uncertainty, calibration, filtering."""

from __future__ import annotations

import math
from typing import Sequence, Tuple


def _check(values: Sequence[float], minimum: int = 1) -> None:
    if len(values) < minimum:
        raise ValueError(f"Need at least {minimum} value(s), got {len(values)}.")


def mean(values: Sequence[float]) -> float:
    """Arithmetic mean of the measurements."""
    _check(values)
    return sum(values) / len(values)


def sample_std(values: Sequence[float]) -> float:
    """Sample standard deviation (n - 1 in the denominator)."""
    _check(values, 2)
    m = mean(values)
    return math.sqrt(sum((v - m) ** 2 for v in values) / (len(values) - 1))


def standard_uncertainty(values: Sequence[float]) -> float:
    """Type A standard uncertainty of the mean: s / sqrt(n)."""
    return sample_std(values) / math.sqrt(len(values))


def expanded_uncertainty(values: Sequence[float], k: float = 2.0) -> float:
    """Expanded uncertainty U = k * u. k = 2 gives about 95 % coverage."""
    return k * standard_uncertainty(values)


def relative_error(measured: float, true_value: float) -> float:
    """Relative error in percent: (measured - true) / true * 100."""
    if true_value == 0:
        raise ValueError("true_value must not be zero.")
    return (measured - true_value) / true_value * 100.0


def linear_calibration(
    raw: Sequence[float], reference: Sequence[float]
) -> Tuple[float, float, float]:
    """Least-squares line: reference = slope * raw + intercept.

    Returns (slope, intercept, r_squared).
    """
    if len(raw) != len(reference):
        raise ValueError("raw and reference must have the same length.")
    _check(raw, 2)
    mx, my = mean(raw), mean(reference)
    sxx = sum((x - mx) ** 2 for x in raw)
    if sxx == 0:
        raise ValueError("raw values must not all be identical.")
    sxy = sum((x - mx) * (y - my) for x, y in zip(raw, reference))
    slope = sxy / sxx
    intercept = my - slope * mx
    ss_tot = sum((y - my) ** 2 for y in reference)
    ss_res = sum((y - (slope * x + intercept)) ** 2 for x, y in zip(raw, reference))
    r2 = 1.0 if ss_tot == 0 else 1.0 - ss_res / ss_tot
    return slope, intercept, r2


def apply_calibration(raw_value: float, slope: float, intercept: float) -> float:
    """Convert a raw sensor reading to a calibrated value."""
    return slope * raw_value + intercept


def moving_average(values: Sequence[float], window: int) -> list:
    """Simple moving average used to smooth noisy sensor data.

    The result has len(values) - window + 1 points.
    """
    if window < 1:
        raise ValueError("window must be at least 1.")
    if window > len(values):
        raise ValueError("window must not be larger than the data length.")
    return [
        sum(values[i : i + window]) / window for i in range(len(values) - window + 1)
    ]
