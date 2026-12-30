"""Ideal storage energy accounting: synthetic educational model."""
import csv
import math
import sys

def transfer(stored,capacity,request,eta_c,eta_d):
    if not all(map(math.isfinite,(stored,capacity,request,eta_c,eta_d))) or capacity <= 0 or not 0 <= stored <= capacity or not 0 < eta_c <= 1 or not 0 < eta_d <= 1:
        raise ValueError("invalid energy ledger")
    if request >= 0:
        accepted=min(request,(capacity-stored)/eta_c)
        new=min(capacity,stored+accepted*eta_c)
        return new,accepted,0,accepted-(new-stored)
    delivered=min(-request,stored*eta_d)
    new=max(0,stored-delivered/eta_d)
    return new,0,delivered,(stored-new)-delivered

def rows():
    stored=0
    for i,request in enumerate((.5,.5,.5,-.3,-1)):
        stored,accepted,delivered,loss=transfer(stored,1,request,.8,.9)
        yield i,request,stored,accepted,delivered,loss


if __name__ == "__main__":
    writer = csv.writer(sys.stdout)
    writer.writerow(['step', 'request', 'stored', 'accepted', 'delivered', 'loss'])
    writer.writerows(rows())
