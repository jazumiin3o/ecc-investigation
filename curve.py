'''

  This code generates points on an elliptic curve over a finite field of the form Z\\pZ, where p
  is prime.

  notes:
      - The code for generating all points on a curve is flawed, but mainly for myself to be able to plot
        visualisations of smaller curves later. For cryptographically secure curves, even a better generation
        algorithm would blow up my computer, lol
      - The algorithm has been tested on several small curves and all seems good, but some edge cases couldn't
        hurt...

'''
from algorithms import chinese_remainder, gcd, inverse, sqrt, miller_rabin, mod_sqrt, prime_factors
from collections import namedtuple
from typing import Literal

point_defined = namedtuple('Point', ['x','y'])
point = point_defined | Literal['inf'] # typing hints look good for readability but have no practical purpose

class Curve():
    def __init__(self, a, b, p):
        assert miller_rabin(p)
        assert (4 * a**3 + 27 * b**2) % p != 0
        assert p != 2
        self.a, self.b, self.p = a, b, p

    # pretty quick algo yay
    def generate_points(self) -> set:
        p, a, b = self.p, self.a, self.b

        E = {'inf'} # infinity point will be in all curves (to make it a group)

        for x in range(0,p):
            c = x**3 + a * x + b # rename this maybe
            try:
                y = mod_sqrt(c,p) # uses tonelli shanks which computes sqrt(c) mod p using residues (if it exists, only does for about half of values in F_p)
                E.add(point_defined(x, y % p))
                E.add(point_defined(x, (-y) % p))
            except AssertionError: # in algorithms.py, an AssertionError will be raised if the legendre symbol of c and p is not 1. we can safely ignore this since it just means that isnt a point.
                continue

        return E

      # simple point addition
    def add(self, P1: point, P2: point) -> point:
        p, a = self.p, self.a
        assert self.on_curve(P1) # just learnt assert was a thing lol
        assert self.on_curve(P2)

        # identity element of a group works as follows
        if P1 == 'inf':
            return P2
        if P2 == 'inf':
            return P1

      # point addition formulae
        if P1 != P2:
            if P1.x == P2.x: # same x coordinate => the line through P1P2 is vertical
                return 'inf'
            else:
                w = (P1.y - P2.y) * inverse(P1.x - P2.x, p) # distinct points general case

        elif P1 == P2:
            if P1.y == 0: # this is at the end of the loopy bit
                return 'inf'
            else: # same point general case
                w = (3 * (P1.x)**2 + a) * inverse(2 * P1.y, p) # slope obtained by taking derivative

        x = w**2 - P1.x - P2.x
        y = w * (P1.x - x) - P1.y

        return point_defined(x%p, y%p)

    def double_and_add(self, P: point, n: int) -> point: # O(log n) time. NOTE: might add montgomery ladder later, will compare if so
        Q = P
        R = 'inf'
      # no need to check the point is valid, since it will do that in addition.
        while n > 0:
            if n % 2  == 1: # then we have to add..
                R = self.add(R,Q)
            Q = self.add(Q,Q)
            n //= 2

        return R

    def neg(self, P: point) -> point:
        if P == 'inf':
            return P

        result = point_defined(P.x, -P.y % self.p)
        assert self.on_curve(result)

        return result

    def on_curve(self, P: point) -> bool: # just in case somebody tries to do something to a point not on the curve
        a, b, p = self.a, self.b, self.p
        if P == 'inf':
            return True
        elif (0 <= P.x < p) and (0 <= P.y < p) and (pow(P.y, 2, p) == (P.x**3 + a*P.x + b) % p):
            return True
        return False

    ''' DISCRETE LOGARITHM PROBLEM '''

    def point_order(self, P: point) -> int: # this uses Hasse interval as opposed to SEA, which is not practical for cryptographic curves, but easier for me to implement
        assert self.on_curve(P)
        if P == 'inf':
            return 1
        m0 = self.p + 1 - sqrt(4 * self.p) # ⌈(√p − 1)²⌉ = ⌈p + 1 − 2√p⌉ = p + 1 − ⌊√(4p)⌋. also, my sqrt() truncates down so this works great.
        a = self.double_and_add(P, m0)
        i = 0 # base value for i just in case a is already the infinity point somehow
        if a != 'inf':
            for i in range(1, 4 * (sqrt(self.p) + 1)): # upper bound is 4√p. since p is prime we have √p is irrational (so not a perfect square) so we get a good ceiling if we add 1 to algorithms.sqrt(p), which will always truncate
                a = self.add(a, P)
                if a == 'inf':
                    break

        m = m0 + i
        m_primes = prime_factors(m)

        for p in m_primes:
            while m % p == 0 and self.double_and_add(P, m // p) == 'inf':
                m = m // p
        return m

    def smoothness(self, P: point) -> int:
        if P == 'inf':
            return 1
        m = self.point_order(P)
        factors = prime_factors(m)
        return max(factors)

    def montgomery_ladder(self, P: point, n: int) -> point:
        pass

    def baby_giant(self, n: int, g: point, P: point) -> int: # find solution for g**d = P in {0,...,n-1}
        assert self.on_curve(P)
        assert self.on_curve(g)
        m = sqrt(n) + 1

        r = 'inf'
        precomputed = {'inf': 0}

        for j in range(1, m):
            r = self.add(g, r)
            precomputed[r] = j

        r = P
        s = self.double_and_add(self.neg(g), m)

        for i in range(m):
            try:
                a = precomputed[r]
            except KeyError:
                pass
            else:
                log = a + m * i
                return log
            r = self.add(r, s)

        raise AssertionError("log not found....")

    def __prime_power_pohlig_hellman(self, g: point, P: point, n: tuple) -> int: # help idk what to call this but its pohlig hellman when group order is a prime power.
        x = 0
        p, e = n[0], n[1]
        gamma = self.double_and_add(g, p**(e - 1))

        for k in range(e):
            P_k = self.double_and_add(
                self.add(P, self.neg(self.double_and_add(g, x))),
                p**(e - 1 - k))

            d = self.baby_giant(p, gamma, P_k)
            x = x + p**k * d

        return x

    def pohlig_hellman(self, g: point, P: point) -> int:
        n = self.point_order(g)
        congruences = []
        factors = prime_factors(n, order=True)

        for _, (p, e) in enumerate(factors.items()):
            g_i = self.double_and_add(g, n // p**e) # this element has order p^e by lagranges
            P_i = self.double_and_add(P, n // p**e)
            x_i = self.__prime_power_pohlig_hellman(g_i, P_i, (p, e))

            congruences.append([p**e, x_i])
        x = chinese_remainder(congruences)

        return x % n


if __name__ == "__main__":
    example = Curve(497, 1768, 9739)
    G = point_defined(1804, 5368)
    P = example.double_and_add(G, 8)
    order = example.point_order(G)
    print(order)
    print(example.pohlig_hellman(G, P))
    #fail = Curve(0,0,7)
