"""Simple movement-challenge liveness check.

This deliberately avoids claiming to be a robust anti-spoofing model.
"""

from dataclasses import dataclass


@dataclass
class MovementChallenge:
    """Accept a face only after its center moves enough in one direction."""

    threshold: float = 0.08
    start_x: float | None = None

    def __post_init__(self) -> None:
        if not 0 < self.threshold <= 1:
            raise ValueError("threshold must be greater than 0 and at most 1")

    def update(self, center_x: float, frame_width: int) -> bool:
        if frame_width <= 0:
            raise ValueError("frame_width must be positive")
        normalized_x = center_x / frame_width
        if self.start_x is None:
            self.start_x = normalized_x
            return False
        return abs(normalized_x - self.start_x) >= self.threshold
