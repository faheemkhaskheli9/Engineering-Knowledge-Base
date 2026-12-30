"""Standalone analytic planar 2R Jacobian."""
import math


def jacobian(l1,l2,q1,q2):
    if not all(map(math.isfinite,(l1,l2,q1,q2))) or min(l1,l2)<=0:
        raise ValueError("finite angles and positive link lengths required")
    s,c = math.sin(q1+q2),math.cos(q1+q2)
    return ((-l1*math.sin(q1)-l2*s,-l2*s),(l1*math.cos(q1)+l2*c,l2*c))


def velocity(l1,l2,q1,q2,w1,w2):
    if not all(map(math.isfinite,(w1,w2))):
        raise ValueError("finite joint rates required")
    return tuple(a*w1+b*w2 for a,b in jacobian(l1,l2,q1,q2))


if __name__ == "__main__":
    print("q2_rad,vx_m_s,vy_m_s,determinant")
    for i in range(21):
        q = i*math.pi/20
        print(q,*velocity(1,1,0,q,1,0),math.sin(q),sep=",")
