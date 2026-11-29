'''

This code generates points on an elliptic curve over a finite field of the form Z\\pZ, where p
is prime.

notes:
    - The code for generating all points on a curve is flawed, but mainly for myself to be able to plot
      visualisations of smaller curves later. For cryptographically secure curves, even a better generation algorithm would blow up my computer, lol
    - The algorithm has been tested on several small curves and all seems good, but some edge cases couldn't
      hurt...

'''
from collections import namedtuple

Point = namedtuple('Point', ['x','y'])

class Curve():
  def __init__(self, a, b, p):
    self.a, self.b, self.p = a, b, p
    self.points = None

  # very computationally heavy...
  def generate_points(self):
    from algorithms import inverse, gcd, sqrt
    import gc

    # lets define our finite field. i use integers mod p. we will call this F_p for clarity.
    F_p = {i for i in range(0,self.p)}# this only goes up to p-1

    keys = [i**2 for i in range(0,self.p)]
    vals = [k%self.p for k in keys]
    p_quadratic_residues = dict(zip(keys, vals))

    E = {'inf'} # infinity point will be in all curves

    for x in F_p:
        c = x**3 + self.a*x + self.b # rename this maybe
        match = next((key for key, val in p_quadratic_residues.items() if val == c%self.p), None)
        if match is not None:
            y = sqrt(match)
            E.add(Point(x,y%self.p))
            E.add(Point(x,(-y)%self.p))

    self.points = E

    # simple point addition
  def add(self, P1: tuple, P2: tuple):
    from algorithms import inverse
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
            w = (P1.y-P2.y)*inverse(P1.x-P2.x, self.p) # distinct points general case

    elif P1 == P2:
        if P1.y == 0: # this is at the end of the loopy bit
            return 'inf'
        else: # same point general case
            w = (3*(P1.x)**2 + self.a)*inverse(2 * P1.y, self.p) # slope obtained by taking derivative

    x = w**2 - P1.x - P2.x
    y = w*(P1.x - x) - P1.y

    return Point(x%self.p, y%self.p)

  def double_and_add(self, P: tuple, n: int):
    Q = P
    R = 'inf'

    while n > 0:
        if n%2 == 1: # then we have to add..
            R = self.add(R,Q)
        Q = self.add(Q,Q)
        n = n//2

    return R

example = Curve(497, 1768, 9739)
P = Point(5323, 5438)
res = example.double_and_add(P, 1337)
print(res)

