"""Local checks in Chi v0.8, Lemma 2.5 and Propositions 3.2-3.3 and 4.5.
These calculations do not check a Brauer index or a statement about all fields.
"""
from collections import Counter
from itertools import product
from math import factorial, gcd

def require(t, msg):
    if not t:
        raise ValueError(msg)

def multinomial(v):
    n = factorial(sum(v))
    for i in v:
        n //= factorial(i)
    return n

def visible(v,p):
    # Coefficient of X^v in (u.X)^i (w.X)^(b-i) over the infinite field.
    # Parameter monomials are distinct. Some i and a nonzero coefficient
    # suffice by interpolation. The test includes i=0 and i=b.
    for u in product(*(range(1+x) for x in v)):
        w = [x-y for x,y in zip(v,u)]
        if (multinomial(u)*multinomial(w)) % p:
            return True
    return False

def small_char(b,q,p):
    # A term is represented by a list of variable subscripts, with repeats.
    # Equal length and equal sum give the same image in the q-Veronese map.
    def pair(x,y):
        require(len(x)==len(y)==b and sum(x)==sum(y),(b,q,p,x,y))
        for term in [x,y]:
            require(min(term)>=0 and max(term)<=q and
                    visible([term.count(j) for j in range(q+1)],p),term)
    # Neither endpoint nonzero. Use the minimal nonzero interior coordinate.
    for j in range(1,q):
        if p==2:
            triple = [j-1,j-1,j+2] if j<=q-2 else [q,q,q-3]
            pair([j]*b,[j]*(b-3)+triple)
        else:
            pair([j]*b,[j]*(b-2)+[j-1,j+1])
    # Endpoint 0 normalized to 1. The other endpoint is symmetric.
    pair([0]*(b-1)+[2],[0]*(b-2)+[1,1])
    for j in range(3,q+1):
        right = ([0]*(b-3)+[1,1,j-2] if p==2 else [0]*(b-2)+[1,j-1])
        pair([0]*(b-1)+[j],right)

def cover(b):
    a = int(b%2==0)
    base = [i+t for i in range(b) for t in range(a+1)]
    n, sigma = len(base), sum(base)
    require(n==2**a*b and sigma==n*(b-1+a)//2 and gcd(n-sigma,-sigma)==n,b)
    # After normalizing h_1=1, h_b is the inverse product of the middle
    # coordinates. Work in the character group, even when p divides b.
    weights = Counter()
    for v in product(range(b),repeat=b):
        if sum(v)%b: continue
        character = tuple((x-v[-1])%b for x in v[1:-1])
        for eps in range(1+a):
            weights[character] += 1
    require(len(weights)==b**(b-2) and set(weights.values())=={n},weights)
    e = sum(weights.values())
    require(e==2**a*b**(b-1),b)
    print('b, degree, slope sum, character count, total rank:',b,n,sigma,len(weights),e)

if __name__=='__main__':
    for b in [3,4]:
        for q in [3,4]:
            for p in [2,3]:
                small_char(b,q,p)
    # Control q=2: in total degree 3 only x_1^3 and x_0*x_1*x_2
    # have index sum 3. The latter is invisible in characteristic 2.
    require(visible([0,3,0],2) and not visible([1,1,1],2),'negative control')
    print('Veronese binomials passed for b,q in {3,4}, p in {2,3}.')
    print('Recovered the q=2, b=3, p=2 obstruction.')
    for b in (2,3,4):
        cover(b)
