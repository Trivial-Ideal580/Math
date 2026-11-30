"""Reproducible experiments for the sharp pulse bound and randomized splitting."""
from pathlib import Path
from math import factorial, exp
import csv
import numpy as np
from scipy.linalg import expm, norm
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
def write(name, header, rows):
    with (ROOT/'data'/name).open('w', newline='') as f:
        w=csv.writer(f)
        w.writerow(header)
        w.writerows(rows)

def barycentric(nodes):
    d=nodes[:,None]-nodes[None,:]
    np.fill_diagonal(d,1)
    weights=1/np.prod(d,axis=1)
    return weights/np.sum(np.abs(weights))

def main():
    rng=np.random.default_rng(314159)
    k=4
    c=np.cos(np.arange(k+1)*np.pi/k)
    a=barycentric(c)
    rows=[]
    for delta in 2.**(-np.arange(3,13)):
        p=c.copy()
        p[2]+=delta
        w=barycentric(p)
        defect=1-2**(k-1)*np.dot(w,p**k)
        assert np.max(np.abs([np.dot(w,p**j) for j in range(k)]))<1e-12
        rows.append((delta,defect,abs(w[2])*delta))
    write('stability.csv',['node_shift','deficit','BL_test'],rows)
    orders=[]
    for n in [8,16,32,64,128,256,512]:
        h=1/n
        x=np.arange(n)*h
        jump=h*np.exp(x)*np.expm1(h)/2
        bias=h*np.sum((np.exp(x)+np.exp(x+h))/2)-(exp(1)-1)
        variance=np.dot(jump,jump)
        errors=[]
        for _ in range(40):
            signs=rng.choice([-1,1],size=(500,n))
            errors.extend(bias+signs@jump)
        orders.append((n,h,bias,variance,(bias*bias+variance)**.5,
                       np.sqrt(np.mean(np.square(errors)))))
    write('random_order.csv',['N','h','bias','variance','rms_exact','rms_MC'],orders)
    A=np.array([[0.,1.],[0.,0.]])
    B=np.array([[0.,0.],[1.,0.]])
    matrix=[]
    for h in 2.**(-np.arange(1,10)):
        exact=expm(h*(A+B))
        lie=expm(h*A)@expm(h*B)
        strang=expm(h*A/2)@expm(h*B)@expm(h*A/2)
        matrix.append((h,norm(lie-exact,2)/h**2,norm(strang-exact,2)/h**3))
    write('matrices.csv',['h','Lie_scaled','Strang_scaled'],matrix)
    fig,axes=plt.subplots(1,3,figsize=(11.4,3.5),layout='constrained')
    ax=axes[0]
    path=[(float(c[-1]),0.)]
    y=0
    for p,w in zip(c[::-1],a[::-1]):
        path.append((p,y))
        y+=w
        path.append((p,y))
    path.append((c[-1],y))
    ax.plot(*zip(*path),'-o',ms=3)
    ax.set(xlabel='Normalized level',ylabel='Integrated vertical control',title='Optimal pulse loop, k = 4')
    ax=axes[1]
    r=np.asarray(rows)
    ax.loglog(r[:,0],r[:,1],'o-',label='Deficit')
    ax.loglog(r[:,0],r[:,2],'s-',label='BL test')
    ax.set(xlabel='Node displacement',title='Perturbing an interior node')
    ax.legend()
    ax=axes[2]
    r=np.asarray(orders)
    for i,label,marker in [(2,'Weak bias','o'),(4,'Exact RMS','-'),(5,'MC RMS','x')]:
        ax.loglog(r[:,1],r[:,i],marker,label=label)
    ax.set(xlabel='Step size',title='Random order, exponential shear')
    ax.legend()
    fig.savefig(ROOT/'figures'/'experiments.pdf')
    fig.savefig(ROOT/'figures'/'experiments.png',dpi=175)
    print('20,000 paths per step size; seed 314159. All moment tests passed.')
if __name__=='__main__':
    main()
