#!/usr/bin/env python3
"""Hook-length and hook-content checks across all small shapes."""
from math import comb, factorial, prod

def shapes(n, cap):
    if not n:
        yield ()
    for j in range(min(n,cap),0,-1):
        for rest in shapes(n-j,j):
            yield (j,)+rest

def dims(s,d):
    cells=[(i,j) for i,w in enumerate(s) for j in range(w)]
    hooks=prod(s[i]-j+sum(r>j for r in s[i+1:]) for i,j in cells)
    return prod(d+j-i for i,j in cells)//hooks,factorial(sum(s))//hooks

for n in [4,8,12,20]:
    pairs = [dims(s,n) for s in shapes(n,n)]
    assert sum(u*f for u,f in pairs)==n**n
    assert sum(f*f for u,f in pairs)==factorial(n)
    assert sum(u*u for u,f in pairs)==comb(n*n+n-1,n)
    print(n,max(u for u,f in pairs),dims((n,),n)[0])
