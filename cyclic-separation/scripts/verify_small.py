import itertools
import numpy as np
from scipy.optimize import linprog, minimize

def brute_int(n,s,p):
    best=float('inf')
    D=n-1
    for tail in itertools.product(range(-D,D+1),repeat=n-1):
        u=(0,)+tail
        if max(u)-min(u)>D or any(u[i]==u[(i+s)%n] for i in range(n)):
            continue
        best=min(best,sum(abs(u[(i+1)%n]-u[i])**p for i in range(n)))
    return best

def brute_real(n,s,p,active=False):
    W=np.zeros((n,n))
    for i in range(n):
        for j in range(s):
            W[i,(i+j)%n]=1
    rows=W-W.mean(axis=1,keepdims=True)
    out=float('inf')
    for sign in itertools.product([-1,1],repeat=n):
        if sign[0]<0:
            continue
        r=rows*np.array(sign)[:,None]
        lp=linprog(np.zeros(n),A_ub=-r,b_ub=-np.ones(n),A_eq=np.ones((1,n)),b_eq=[0],bounds=(None,None),method='highs')
        if not lp.success:
            continue
        if not active:
            sol=minimize(lambda x: np.sum(np.abs(x)**p),lp.x,
                         jac=lambda x:p*np.sign(x)*np.abs(x)**(p-1),
                         constraints=[{'type':'eq','fun':lambda x:np.sum(x), 'jac':lambda x:np.ones(n)},
                                      {'type':'ineq','fun':lambda x:r@x-1,'jac':lambda x:r}],
                         method='SLSQP',options={'ftol':1e-11,'maxiter':150})
            assert sol.success or min(r@sol.x)>1-1e-8, (n,s,p,sol.message)
            out=min(out,sol.fun)
        else:
            for k in range(1,n):
                for I in itertools.combinations(range(n),k):
                    A=r[list(I)]
                    if np.linalg.matrix_rank(A)<k:
                        continue
                    lam=np.linalg.solve(A@A.T,np.ones(k))
                    x=A.T@lam
                    if min(lam)>=-1e-8 and min(r@x)>=1-1e-8:
                        out=min(out,np.dot(x,x))
    return out

for n in range(2,7):
    for s in range(1,n//2+1):
        vals=[brute_int(n,s,p) for p in (.5,1)]
        if 2*s==n:
            assert np.allclose(vals,[2,2])
        elif 3*s>=n:
            assert np.allclose(vals,[2+2**.5,4])
        elif s==1:
            assert np.allclose(vals,[n-1+2**.5,n+1]) if n%2 else np.allclose(vals,[n,n])
        p2=brute_real(n,s,2)
        assert abs(p2-brute_real(n,s,2,active=True))<1e-6
        if 2*s==n:
            assert abs(p2-2)<1e-7
        if (n,s)==(6,2):
            for p in (1.1,1.2,1.9,3.5):
                assert abs(brute_real(n,s,p)-4)<1e-7
        print(n,s,vals,round(p2,8),flush=True)
