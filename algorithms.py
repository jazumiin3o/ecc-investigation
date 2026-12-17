'''this file basically exists to put some number theory algorithms that we can call later. the comments are also kind of rambly.. but it will help me write the docs later'''

import numpy as np
from random import randint

def sqrt(s: int) -> int: # babylonian, this works for perfect squares, or returns a truncated value for non squares. complexity O(1) space, idk about time
    x, y = s, 1
    while x > y:
        x = (x + y) // 2
        y = s // x
    return x


def gcd(n: int, p: int) -> int: # do i really need to explain this
    while p != 0:
        n, p = p, n%p
    return n

def chinese_remainder(congruences):
    prod = 1
    for i in range(0, len(congruences)):
        prod *= congruences[i][0]

    result = 0

    for i in range(0, len(congruences)):
        p = prod // congruences[i][0]
        result += congruences[i][1] * inverse(p, congruences[i][0]) * p

    return result % prod


# extended euclidean
def inverse(n: int, p: int) -> int:
    old_n, n = n, n%p # we perform n = n%p so that it ensures n is in Z/pZ, since it's possible that n is a multiple of p, and the gcd is not 1.
    assert gcd(n,p) == 1 # if gcd(n%p, p) is not 1, then p is not prime, and Z/pZ is not a field (may add a proof in docs). so point operations on the curve are not well-defined for every point. this is shown as the modular inverse does not exist for non-coprime numbers (i should include the proof in docs maybe)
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
    S = 1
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


def g(x: int, n: int) -> int: # this should be more descriptive but is basically only there to be called by pollard_rho_factor i have no clue what else to call it
    return (x**2 + 1 + r) % n

def pollard_rho_factor(n: int, r=0) -> int: # finds one factor only
    if miller_rabin(n): # my code without this caused infinite recursion error if n was prime, whoops
        return n

    if n % 2 == 0:
        return 2 # self explanatory i think

    x = 2 + r
    y = x
    d = 1

    while d == 1:
        x = g(x,n)
        y = g(g(y,n), n)
        d = gcd(abs(x - y), n)

    return d if d != n else pollard_rho_factor(n, r+1)

def miller_rabin(n: int) -> bool: # probabilistic prime checker thing
    if n < 2:
        return False
    if n in (2, 3): # definitely prime
        return True
    if n % 2 == 0: # even numbers that arent 2 are obviously not prime
        return False

    d = n - 1
    s = 0

    while d % 2 == 0: # retrieving n-1 as an odd number times a power of 2, where s is that power. since n is prime greater than 2 (so, odd) then n-1 definitely has at least one power of 2 as a factor
        d //= 2
        s += 1

    for _ in range(64): # maybe 64 is overkill lol
        a = randint(2, n - 2) # randint is inclusive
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

def prime_factors(n: int, order: bool = False) -> set | dict:
    if n < 2:
        return {} if order else set()

    if miller_rabin(n):
        return {n: 1} if order else {n}

    d = pollard_rho_factor(n)

    left = prime_factors(d, order)
    right = prime_factors(n // d, order)

    if not order:
        return left | right

    # add exponents, as the same prime can appear in both branches
    for p, e in right.items():
        left[p] = left.get(p, 0) + e
    return left
