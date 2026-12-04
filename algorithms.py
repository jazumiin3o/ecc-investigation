import numpy as np

def sqrt(s: int) -> int: # babylonian, this works for perfect squares, or returns a truncated value for non squares. complexity O(1) space, idk about time
    x, y = s, 1
    while x > y:
        x = (x + y) // 2
        y = s // x
    return x


def gcd(n: int, p: int) -> int:
    while p != 0:
        n, p = p, n%p
    return n

# extended euclidean.. to be improved
def inverse(n: int, p: int) -> int:
    old_n, n = n, n%p # we perform n = n%p so that it ensures n is in Z/pZ, since it's possible that n is a multiple of p, and the gcd is not 1.
    assert gcd(n,p) == 1 # if gcd(n%p, p) is not 1, then p is not prime, and Z/pZ is not a field. so point operations on the curve are not well-defined for every point. this is shown as the modular inverse does not exist for non-coprime numbers (i should include the proof in docs maybe)
    p0 = p # saving original p for later in case result is negative
    x,y = 1,0
    if p == 1:
        return 0 # all numbers mod 1 are 0 so their inverses are too.
    while n > 1:
        q = n//p
        t = p
        p = n%p
        n = t
        t = y

        y = x - q*y
        x = t

    if x < 0:
        x = x + p0
    return x

def legendre(a: int, p: int) -> int:
    return pow(a, (p - 1) // 2, p)

def mod_sqrt(n: int, p: int) -> int: # tonelli-shanks algorithm, will use for efficiently finding curve points
    if n % p == 0:
        return 0
    assert legendre(n,p) == 1 # checks Euler criterion
    Q = (p-1)//2 # see if this works for p=2 later
    S= 1
    while Q%2 == 0: # Q collects coefficient, S is the power of 2
        Q = Q//2
        S += 1
    for z in range(0,min(p, int(2*(np.log(p))**2)+1)): # we can do this because GRH is now officially true, yayyyyyy
        if legendre(z,p) == p-1:
            break # might add a hard check but every prime group should have atleast one nonresidue i think
    M = S
    c = pow(z, Q, p)
    t = pow(n, Q, p)
    t2 = 0
    R = pow(n, (Q+1)//2, p)
    while (t - 1) % p != 0:
        t2 = (t * t) % p
        for i in range(1, M):
            if (t2 - 1) % p == 0:
                break
            t2 = (t2 * t2) % p
        b = pow(c, 1 << (M - i - 1), p) # shift is a fancy way to do a power of 2 lol
        R = (R*b)%p
        c = (b*b)%p
        t = (t*c)%p
        M = i
    return R


def g(x: int, n: int) -> int:
    return (x**2 + 1) % n

def pollard_rho_factor(n: int, r=0) -> int:
    if n % 2 == 0:
        return 2

    x = 2 + r
    y = x
    d = 1

    while d == 1:
        x = g(x,n)
        y = g(g(y,n), n)
        d = gcd(abs(x - y), n)

    return d if d != n else pollard_rho_factor(n, r+1)

def miller_rabin(n: int) -> bool: # probabilistic prime checker thing
    from random import randint

    if n < 2:
        return False
    if n in (2, 3): # definitely prime lol
        return True
    if n % 2 == 0:
        return False

    d = n - 1
    s = 0

    while d % 2 == 0:
        d //= 2
        s += 1

    for _ in range(64):
        a = randint(2, n - 1) # goes up to n-2 but python indexing is weird
        x = pow(a, d, n)

        if x == 1 or x == n - 1:
            continue

        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False

    return True

def prime_factors(n: int) -> set:
    if n < 2:
        return set()

    if miller_rabin(n):
        return {n}

    d = pollard_rho_factor(n)

    return prime_factors(d) | prime_factors(n // d)


