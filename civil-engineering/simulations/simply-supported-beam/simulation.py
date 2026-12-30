"""Ideal simply supported beam, central point load; educational statics."""
import math


def section(span,load,x):
    if not all(map(math.isfinite,(span,load,x))) or span<=0 or load<0 or not 0<=x<=span:
        raise ValueError("positive span, nonnegative load, section within span required")
    reaction=load/2
    shear=reaction if x<span/2 else -reaction
    moment=reaction*min(x,span-x)
    return reaction,reaction,shear,moment


if __name__=="__main__":
    print("x_m,left_N,right_N,shear_N,moment_Nm")
    for i in range(21):
        x=i/10
        print(x,*section(2,100,x),sep=",")
