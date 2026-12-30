"""Two-link planar geometric kinematics, angles in radians."""
import math


def validate(l1, l2, *values):
    if not all(map(math.isfinite, (l1, l2, *values))) or l1 <= 0 or l2 <= 0:
        raise ValueError("finite coordinates/angles and positive link lengths required")


def forward(l1, l2, q1, q2):
    validate(l1, l2, q1, q2)
    return (l1*math.cos(q1) + l2*math.cos(q1+q2),
            l1*math.sin(q1) + l2*math.sin(q1+q2))


def inverse(l1, l2, x, y):
    validate(l1, l2, x, y)
    scale = max(l1, l2)
    a, b, dx, dy = l1/scale, l2/scale, x/scale, y/scale
    if min(a, b) < 1e-12:
        raise ValueError("link ratio outside supported numerical range")
    radius = math.hypot(dx, dy)
    tolerance = 1e-12
    if not math.isfinite(radius) or radius > a+b+tolerance or radius < abs(a-b)-tolerance:
        raise ValueError("unreachable target")
    if radius == 0 and a == b:
        return [(0.0, math.pi)]
    cosine = (radius**2-a*a-b*b)/(2*a*b)
    q2 = math.acos(max(-1, min(1, cosine)))
    branches = (q2,) if q2 in (0, math.pi) else (q2, -q2)
    return [(math.atan2(dy, dx)-math.atan2(b*math.sin(q), a+b*math.cos(q)), q)
            for q in branches]


if __name__ == "__main__":
    print("target_x_m,target_y_m,shoulder_rad,elbow_rad,actual_x_m,actual_y_m")
    for x, y in ((1, 1), (1.5, 0), (0, 1.5), (2, 0)):
        for q1, q2 in inverse(1, 1, x, y):
            print(x, y, q1, q2, *forward(1, 1, q1, q2), sep=",")
