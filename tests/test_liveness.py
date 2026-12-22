import pytest

from liveness import MovementChallenge


def test_movement_challenge_requires_displacement():
    challenge = MovementChallenge(threshold=0.1)
    assert not challenge.update(100, 1000)
    assert not challenge.update(190, 1000)
    assert challenge.update(201, 1000)


def test_movement_challenge_rejects_invalid_width():
    with pytest.raises(ValueError):
        MovementChallenge().update(1, 0)
