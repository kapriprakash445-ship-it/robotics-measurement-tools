import pytest
from rmtools import robotics as r


def test_forward_straight_arm():
    x, y = r.forward_kinematics_2link(0, 0, 1.0, 1.0)
    assert (x, y) == pytest.approx((2.0, 0.0))


def test_forward_right_angle():
    x, y = r.forward_kinematics_2link(90, 0, 1.0, 1.0)
    assert (x, y) == pytest.approx((0.0, 2.0), abs=1e-9)


@pytest.mark.parametrize("elbow_up", [True, False])
def test_inverse_then_forward(elbow_up):
    target = (1.2, 0.8)
    t1, t2 = r.inverse_kinematics_2link(*target, 1.0, 1.0, elbow_up=elbow_up)
    assert r.forward_kinematics_2link(t1, t2, 1.0, 1.0) == pytest.approx(target)


def test_unreachable_point():
    with pytest.raises(ValueError):
        r.inverse_kinematics_2link(5.0, 5.0, 1.0, 1.0)
