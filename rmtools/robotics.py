"""Simple robotics tools: kinematics of a planar 2-link robot arm."""

from __future__ import annotations

import math
from typing import Tuple


def forward_kinematics_2link(
    theta1: float, theta2: float, l1: float, l2: float, degrees: bool = True
) -> Tuple[float, float]:
    """End-effector position (x, y) of a planar arm with two revolute joints.

    theta1: angle of joint 1 from the x axis.
    theta2: angle of joint 2 relative to link 1.
    l1, l2: link lengths.
    """
    if degrees:
        theta1, theta2 = math.radians(theta1), math.radians(theta2)
    x = l1 * math.cos(theta1) + l2 * math.cos(theta1 + theta2)
    y = l1 * math.sin(theta1) + l2 * math.sin(theta1 + theta2)
    return x, y


def inverse_kinematics_2link(
    x: float, y: float, l1: float, l2: float, elbow_up: bool = True, degrees: bool = True
) -> Tuple[float, float]:
    """Joint angles (theta1, theta2) that reach point (x, y).

    Raises ValueError if the point is outside the workspace.
    """
    d2 = x * x + y * y
    cos_t2 = (d2 - l1 * l1 - l2 * l2) / (2 * l1 * l2)
    if cos_t2 < -1.0 - 1e-12 or cos_t2 > 1.0 + 1e-12:
        raise ValueError("Point is outside the reachable workspace.")
    cos_t2 = max(-1.0, min(1.0, cos_t2))
    sin_t2 = math.sqrt(1.0 - cos_t2 * cos_t2)
    if not elbow_up:
        sin_t2 = -sin_t2
    theta2 = math.atan2(sin_t2, cos_t2)
    theta1 = math.atan2(y, x) - math.atan2(l2 * sin_t2, l1 + l2 * cos_t2)
    if degrees:
        return math.degrees(theta1), math.degrees(theta2)
    return theta1, theta2
