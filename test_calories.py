from calories import resting_energy


def test_normal_weight():
    assert round(resting_energy(10)) == 394
