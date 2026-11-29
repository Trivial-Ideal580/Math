from fractions import Fraction as Q
from decimal import Decimal, localcontext
from itertools import product

class I:
    def __init__(self, l, r=None):
        self.l = Q(l)
        self.r = Q(l if r is None else r)
    def __add__(x,y):
        y = box(y)
        return I(x.l+y.l, x.r+y.r)
    __radd__ = __add__
    def __neg__(x): return I(-x.r,-x.l)
    def __sub__(x,y): return x+(-box(y))
    def __rsub__(x,y): return box(y)+(-x)
    def __mul__(x,y):
        y = box(y)
        a = [i*j for i,j in product((x.l,x.r),(y.l,y.r))]
        return I(min(a),max(a))
    __rmul__ = __mul__
    def inv(x):
        assert x.l*x.r>0
        return I(1/x.r,1/x.l)
    def __truediv__(x,y): return x*box(y).inv()
    def __rtruediv__(x,y): return box(y)*x.inv()
    def sq(x):
        if x.l*x.r<=0: return I(0,max(x.l*x.l,x.r*x.r))
        return x*x

def box(x): return x if isinstance(x,I) else I(x)

def fn(x, name):
    def endpoint(q, lower):
        with localcontext() as ctx:
            ctx.prec = 48
            z = Decimal(q.numerator)/Decimal(q.denominator)
            z = z.next_minus() if lower else z.next_plus()
            v = getattr(z,name)()
            return Q(v.next_minus() if lower else v.next_plus())
    return I(endpoint(x.l,True), endpoint(x.r,False))

def evaluate(h,t,mode):
    a,b = fn(1-t,'ln'),fn(2+t,'ln')
    e,f = fn(h*a,'exp'),fn(h*b,'exp')
    u,v = -1/(1-t),1/(2+t)
    H,D = e*u+f*v,3*e-2
    if mode=='sign': return e+f-2
    if mode=='scale': return t*fn(fn(3/D,'ln')/h,'exp')
    if mode=='J':
        T = -(a*e+b*f)/(h*H)
        return h.sq()*T/t-fn(3/D,'ln')-h*3*e*(a+h*u*T)/D
    U,V = I(e.l,1),I(1,f.r)
    T = -(a.sq()*U+b.sq()*V)/(2*H)
    K = (a.sq()*a*U+b.sq()*b*V)/3
    A = 2*(e*a*u+f*b*v)*T
    B = (h-1)*(e*u.sq()+f*v.sq())*T.sq()
    T2 = -(K+A+B)/H
    d1 = 3*e*(a+h*u*T)
    d2 = 3*e*((a+h*u*T).sq()+2*u*T+h*(-u.sq()*T.sq()+u*T2))
    return D.sq()*(2*t*T+h*(t*T2-T.sq()))+t.sq()*(d1.sq()-D*d2)

for i,j in product(range(29),range(60,78)):
    P = evaluate(I(i,i+1)/100,I(j,j+1)/100,'P')
    assert P.l>Q('3.33')
rows = [('0.1963801590',711032862314907,711032862314909),
        ('0.1963801592',711032862423017,711032862423019)]
for k,(x,l,r) in enumerate(rows):
    h,t = I(x),I(l,r)/10**15
    assert evaluate(h,I(t.l),'sign').l>Q('4e-16')
    assert evaluate(h,I(t.r),'sign').r<-Q('4e-16')
    J = evaluate(h,t,'J')*10**9
    lo,hi = [('-2.04','-2.03'),('3.21','3.22')][k]
    assert Q(lo)<J.l and J.r<Q(hi)
h = I(rows[0][0],rows[1][0])
t = I(rows[0][1],rows[1][2])/10**15
M = evaluate(h,t,'scale')
assert Q('39553.2944')<M.l and M.r<Q('39553.2955')
print("verified")
