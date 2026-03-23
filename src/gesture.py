from dataclasses import dataclass
import math


@dataclass
class HandState:
    found: bool = False
    thumb_tip: tuple[float, float] | None = None
    index_tip: tuple[float, float] | None = None
    pinch_point: tuple[float, float] | None = None
    pinch_distance: float | None = None
    pinching: bool = False


def distance(a: tuple[float, float], b: tuple[float, float]) -> float:
    return math.hypot(a[0] - b[0], a[1] - b[1])


def detect_pinch(
    thumb_tip: tuple[float, float] | None,
    index_tip: tuple[float, float] | None,
    threshold: float,
) -> HandState:
    state = HandState()

    if thumb_tip is None or index_tip is None:
        return state

    d = distance(thumb_tip, index_tip)
    pinch_point = ((thumb_tip[0] + index_tip[0]) * 0.5,
                   (thumb_tip[1] + index_tip[1]) * 0.5)

    state.found = True
    state.thumb_tip = thumb_tip
    state.index_tip = index_tip
    state.pinch_point = pinch_point
    state.pinch_distance = d
    state.pinching = d < threshold
    return state