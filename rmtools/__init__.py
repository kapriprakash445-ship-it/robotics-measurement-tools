"""robotics-measurement-tools: small helpers for measurement technology and robotics."""

from .measurement import (
    mean,
    sample_std,
    standard_uncertainty,
    expanded_uncertainty,
    relative_error,
    linear_calibration,
    apply_calibration,
    moving_average,
)
from .robotics import forward_kinematics_2link, inverse_kinematics_2link

__version__ = "0.1.0"

__all__ = [
    "mean",
    "sample_std",
    "standard_uncertainty",
    "expanded_uncertainty",
    "relative_error",
    "linear_calibration",
    "apply_calibration",
    "moving_average",
    "forward_kinematics_2link",
    "inverse_kinematics_2link",
]
