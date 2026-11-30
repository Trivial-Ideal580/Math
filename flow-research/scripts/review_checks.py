"""Independent finite checks using triangular matrices and signed moments.
Does not import the BCH generation module. Checks are exact, using SymPy.
"""
from fractions import Fraction
from itertools import product
from pathlib import Path
from functools import lru_cache
from math import factorial
import csv
import sympy as s

root=Path(__file__).resolve().parents[1]

def check_bch():
    rows=list(csv.DictReader((root/'data/bch.csv').open()))
    coords={r['Lyndon_word']:Fraction(int(r['numerator']),int(r['denominator'])) for r in rows}
    # For every length-n word w, letter matrices are weighted shifts on a chain
    # with edge colors w. The (0,n) entry of any homogeneous word recognizes w.
    for n in range(1,7):
        for letters in product('AB',repeat=n):
            a,b=(s.zeros(n+1) for _ in range(2))
            for i,letter in enumerate(letters):
                (a if letter=='A' else b)[i,i+1]=1
            eye=s.eye(n+1)
            def exp_nil(m):
                return sum((m**i/s.factorial(i) for i in range(1,n+1)),eye)
            nil=exp_nil(a)*exp_nil(b)-eye
            target=sum(((-1)**(i+1)*nil**i/i for i in range(1,n+1)),s.zeros(n+1))
            @lru_cache(None)
            def eval_word(w):
                if len(w)==1:return a if w=='A' else b
                for i in range(1,len(w)):
                    v=w[i:]
                    if all(v<v[j:] for j in range(1,len(v))):break
                x,y=eval_word(w[:i]),eval_word(v)
                return x*y-y*x
            value=sum(c*eval_word(w)[0,n] for w,c in coords.items() if len(w)==n)
            assert value==target[0,n], (letters,value,target[0,n])
    print('126 independent rational chain-matrix coefficients matched.')

def check_moments():
    x=s.symbols('x', real=True)
    for k in range(1,15):
        t=s.chebyshevt(k,x)
        assert s.LC(s.Poly(t,x))==2**(k-1)
        p=s.expand((x**2-1)*s.diff(t,x))
        # Interior derivative has values k² T_k at roots of T'_k.
        assert s.rem(s.diff(p,x)-k*k*t,s.diff(t,x),x)==0
        for endpoint in (-1,1):
            assert abs(s.diff(p,x).subs(x,endpoint))==2*k*k
    h=s.symbols('h', real=True)
    nodes=[-1,-s.sqrt(2)/2,h,s.sqrt(2)/2,1]
    bary=[1/s.prod(v-u for i,u in enumerate(nodes) if i!=j) for j,v in enumerate(nodes)]
    # At small h the weights have alternating signs, starting positive.
    total=s.factor(sum((-1)**i*w for i,w in enumerate(bary)))
    mu=[s.factor(w/total) for w in bary]
    for j in range(4):
        assert s.simplify(sum(w*v**j for w,v in zip(mu,nodes)))==0
    defect=s.factor(1-8*sum(w*v**4 for w,v in zip(mu,nodes)))
    assert s.simplify(defect-2*h*h)==0
    assert s.simplify(mu[2]-1/(4*(1-h*h)))==0
    print('Chebyshev endpoint identities k=1..14; k=4 deficit 2*h^2 exactly.')

def check_cubic():
    # Multiply the elementary truncated exponentials without area formulas.
    a,b,t=s.symbols("a b t")
    def signature(stages):
        terms={"":s.Integer(1)}
        for letter,duration in stages:
            next_terms={}
            for prefix, coeff in terms.items():
                for j in range(4-len(prefix)):
                    word=prefix+letter*j
                    next_terms[word]=next_terms.get(word,0)+coeff*duration**j/s.factorial(j)
            terms=next_terms
        return {word:s.factor(value) for word,value in terms.items() if word}
    six=signature([("B",t*(b-a)),("A",a),("B",-t*b),("A",b-a),("B",t*a),("A",-b)])
    eight=signature(list(zip("ABABABAB",(1,1,-1,-1,-1,1,1,-1))))
    for result in (six,eight):
        assert all(value==0 for word,value in result.items() if len(word)<3)
    for result,m,n in [(six,t*a*b*(b-a)/2,t**2*a*b*(b-a)/2),(eight,1,0)]:
        expected={"AAB":m,"ABA":-2*m,"BAA":m,"BBA":n,"BAB":-2*n,"ABB":n}
        assert all(s.expand(value-expected.get(word,0))==0 for word,value in result.items())
    print("Six-stage symbolic cubic law and eight-stage pure word verified.")

if __name__=='__main__':
    check_bch()
    check_moments()
    check_cubic()
