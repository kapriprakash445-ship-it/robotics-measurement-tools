# robotics-measurement-tools

Small, dependency-free Python tools for **measurement technology** and **robotics** students and hobbyists.

## What is inside

**Measurement (`rmtools/measurement.py`)**
- mean, sample standard deviation
- Type A standard uncertainty and expanded uncertainty (k = 2)
- relative error in percent
- linear sensor calibration (least squares, with R²)
- moving average filter for noisy data

**Robotics (`rmtools/robotics.py`)**
- forward kinematics of a planar 2-link robot arm
- inverse kinematics (elbow up / elbow down) with workspace check

## Quick start

```bash
git clone https://github.com/kapriprakash445-ship-it/robotics-measurement-tools.git
cd robotics-measurement-tools
python examples/demo.py
```

## Example

```python
from rmtools import mean, expanded_uncertainty, linear_calibration, apply_calibration

lengths = [100.2, 100.4, 100.1, 100.3, 100.2]
print(mean(lengths), expanded_uncertainty(lengths))

slope, intercept, r2 = linear_calibration([100, 200, 300], [10.1, 19.8, 30.2])
print(apply_calibration(250, slope, intercept))
```

## Run the tests

```bash
pip install -r requirements.txt
python -m pytest
```

## Roadmap

- [ ] 3-link arm kinematics
- [ ] Trajectory planning (trapezoidal velocity profile)
- [ ] Unit conversion helpers
- [ ] CSV import for sensor data
- [ ] Plots with matplotlib (optional)

## Contributing

Issues and pull requests are welcome. Please add a test for every new function.

## License

MIT, see [LICENSE](LICENSE).
