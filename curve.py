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
from algorithms import *
from collections import namedtuple
from typing import Literal
import math

point_defined = namedtuple('Point', ['x','y'])
point = point_defined | Literal['inf'] # typing hints look good for readability but have no practical purpose

class Curve():
  def __init__(self, a, b, p):
    assert miller_rabin(p), f"Failed to initialise curve: {p} is not prime."
    assert (4 * a**3 + 27 * b**2) % p != 0, "Failed to initialise curve: ensure that it is not singular!"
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
        except AssertionError: # in algorithms.py, an AssertionError will be raised if the legendre symbol of c and p is not 1.
            continue

    return E

    # simple point addition
  def add(self, P1: point, P2: point) -> point:
    p, a = self.p, self.a
    assert self.check(P1) # just learnt assert was a thing lol
    assert self.check(P2)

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

  def check(self, P: point) -> bool: # just in case somebody tries to do something to a point not on the curve
    a, b, p = self.a, self.b, self.p

    if P == 'inf':
      return True
    elif (0 <= P.x < p) and (0 <= P.y < p) and (pow(P.y,2,p) == (P.x**3 + a*P.x + b) % p):
      return True
    return False

  def point_order(self, P: point) -> int: # this uses Hasse interval as opposed to SEA, which is not practical for cryptographic curves, but easier for me to implement
    assert self.check(P), f"{P} not in curve"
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
    m = self.point_order(P)
    factors = prime_factors(m)
    return max(factors)

  def montgomery_ladder(self, P: point, n: int) -> point:
    pass


example = Curve(497, 1768, 9739)
G = point_defined(1804, 5368)
print(example.double_and_add(G, example.point_order(G)))
#fail = Curve(0,0,7)

