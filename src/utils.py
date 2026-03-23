def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def smooth_point(old_pt, new_pt, t: float):
    if old_pt is None:
        return new_pt
    return (
        lerp(old_pt[0], new_pt[0], t),
        lerp(old_pt[1], new_pt[1], t),
    )