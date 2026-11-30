def sqrt(s: int) -> int: # this works for perfect squares, or returns a truncated value for non squares. complexity O(1) space, idk about time
    x, y = s, 1
    while x > y:
        x = (x + y) // 2
        y = s // x
    return x


def gcd(n: int, p: int) -> int:
    if n==0:
        return p
    return gcd(p%n, n) # recursion hehehehehehe

# extended euclidean.. to be improved
def inverse(n: int, p: int) -> int:
    old_n, n = n, n%p # we perform n = n%p so that it ensures n is in Z/pZ, since it's possible that n is a multiple of p, and the gcd is not 1.
    if gcd(n,p) != 1: # if gcd(n%p, p) is not 1, then p is not prime, and Z/pZ is not a field. so point operations on the curve are not well-defined for every point. this is shown as the modular inverse does not exist for non-coprime numbers (i should include the proof in docs maybe)
        raise ValueError(f"Cannot perform modular inverse operation: {p} and {old_n} are not coprime.")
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
