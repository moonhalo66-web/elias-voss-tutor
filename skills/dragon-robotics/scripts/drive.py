"""One constant-speed differential drive segment from (0,0,0). SI units, +x forward, +y left."""
import argparse
import math
import json


def simulate(radius, track, left, right, seconds):
    if not all(map(math.isfinite, (radius, track, left, right, seconds))):
        raise ValueError("All inputs must be finite")
    if radius <= 0 or track <= 0 or seconds < 0:
        raise ValueError("Positive radius and track, non-negative time required")
    v = radius * (left + right) / 2
    omega = radius * (right - left) / track
    theta = omega * seconds
    half = theta / 2
    chord = v * seconds * (math.sin(half) / half if half else 1.0)
    return dict(v_mps=v, omega_rad_s=omega, x_m=chord * math.cos(half),
                y_m=chord * math.sin(half), yaw_rad=theta)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    for name in ("radius", "track", "left", "right", "seconds"):
        ap.add_argument(name, type=float)
    a = ap.parse_args()
    try:
        print(json.dumps(simulate(**vars(a)), allow_nan=False))
    except ValueError as error:
        ap.error(str(error))
