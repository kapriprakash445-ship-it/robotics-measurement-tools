"""Small demo of robotics-measurement-tools. Run from the project folder:

    python examples/demo.py
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from rmtools import (  # noqa: E402
    mean, sample_std, expanded_uncertainty, linear_calibration,
    apply_calibration, moving_average,
    forward_kinematics_2link, inverse_kinematics_2link,
)

# 1. Repeated measurements of a length in mm
lengths = [100.2, 100.4, 100.1, 100.3, 100.2]
print(f"Mean: {mean(lengths):.3f} mm")
print(f"Std:  {sample_std(lengths):.3f} mm")
print(f"U (k=2): {expanded_uncertainty(lengths):.3f} mm")

# 2. Calibrate a sensor (raw ADC value -> temperature in C)
raw = [100, 200, 300, 400, 500]
ref = [10.1, 19.8, 30.2, 40.1, 49.9]
slope, intercept, r2 = linear_calibration(raw, ref)
print(f"\nCalibration: T = {slope:.4f} * raw + {intercept:.3f}  (R^2 = {r2:.5f})")
print(f"Raw 350 -> {apply_calibration(350, slope, intercept):.2f} C")

# 3. Smooth noisy data
noisy = [1.0, 1.4, 0.9, 1.3, 1.1, 1.5, 1.0]
print("\nSmoothed:", [round(v, 3) for v in moving_average(noisy, 3)])

# 4. Robot arm kinematics
x, y = forward_kinematics_2link(30, 45, 0.5, 0.4)
print(f"\nArm tip at joints (30, 45) deg: x={x:.3f} m, y={y:.3f} m")
t1, t2 = inverse_kinematics_2link(x, y, 0.5, 0.4)
print(f"Inverse kinematics back: theta1={t1:.1f}, theta2={t2:.1f} deg")
