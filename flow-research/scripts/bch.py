"""Exact tensor logarithm and an independent differential BCH recurrence.
Run from any directory. No external Python packages required.
"""
from fractions import Fraction as Q
from itertools import product
from functools import lru_cache
from pathlib import Path
from math import factorial
import csv

ROOT = Path(__file__).resolve().parents[1]
N = 6

def add(a, b):
    c = a.copy()
    for w, v in b.items():
        c[w] = c.get(w, 0) + v
    return {w: v for w, v in c.items() if v}

def scale(a, k):
    return {w: v*k for w, v in a.items() if v*k}

def mul(a, b):
    c = {}
    for u, v in a.items():
        for w, z in b.items():
            if len(u+w) <= N:
                c[u+w] = c.get(u+w, 0) + v*z
    return {w:v for w,v in c.items() if v}

def bracket(a, b):
    return add(mul(a, b), scale(mul(b, a), -1))

def direct():
    g = {'A'*i+'B'*j: Q(1, factorial(i)*factorial(j))
         for i in range(N+1) for j in range(N+1-i) if i+j}
    power, out = {'': Q(1)}, {}
    for k in range(1,N+1):
        power = mul(power, g)
        out = add(out, scale(power, Q((-1)**(k+1), k)))
    return out

def differential():
    # g=exp(tA)exp(tB), g'g^{-1}=A+exp(t ad A)B.
    a, b = {'A': Q(1)}, {'B': Q(1)}
    v, term = add(a,b), b
    for j in range(1,N):
        term = bracket(a, term)
        v = add(v, scale(term, Q(1,factorial(j))))
    z = {}
    coefficients = [Q(1), Q(-1,2), Q(1,12), Q(0), Q(-1,720), Q(0)]
    for degree in range(1,N+1):
        term, rhs = v, {}
        for coeff in coefficients:
            rhs = add(rhs, scale(term, coeff))
            term = bracket(z, term)
        z.update({w: c/degree for w,c in rhs.items() if len(w)==degree})
    return z

def lyndon(w):
    return all(w < w[i:] for i in range(1,len(w)))

@lru_cache(None)
def standard(w):
    if len(w)==1:
        return {w: Q(1)}
    split = next(i for i in range(1,len(w)) if lyndon(w[i:]))
    return bracket(standard(w[:split]), standard(w[split:]))

def main():
    first, second = direct(), differential()
    assert first == second
    residual = first.copy()
    rows = []
    for degree in range(1,N+1):
        for letters in product('AB',repeat=degree):
            w = ''.join(letters)
            if lyndon(w):
                base = standard(w)
                assert min(base)==w and base[w]==1
                coeff = residual.get(w,Q(0))
                rows.append((degree,w,coeff.numerator,coeff.denominator))
                residual = add(residual,scale(base,-coeff))
    assert residual == {}
    target = ROOT/'data'/'bch.csv'
    with target.open('w',newline='') as stream:
        writer=csv.writer(stream)
        writer.writerow(('degree','Lyndon_word','numerator','denominator'))
        writer.writerows(rows)
    print(f'{len(rows)} Lyndon coordinates; all {sum(2**j for j in range(1,N+1))} word slots agree.')
if __name__ == '__main__':
    main()
