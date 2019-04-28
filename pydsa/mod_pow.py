"""
Modular Exponentiation

Complexity: O(log(b))

Reference Used:
https://en.wikipedia.org/wiki/Modular_arithmetic
"""

def _mod_mul(a, b, m):
    """
    Utility method for mod_pow.
    Computes (a*b) mod m.

    Parameters
    ==========

    a : A positive integer
    b : A non-negative integer
    m : A positive integer

    Returns
    =======

    r : (a**b) mod m
    """

    if a >= m:
        a %= m
    if b >= m:
        b %= m
    x = a
    c = x * b // m
    r = (a * b - c * m) % m
    if r < 0:
        r += m
    return r

def mod_pow(a, b, m):
    """
    Computes (a**b) mod m in an alorithmic way.

    Parameters
    ==========

    a : A positive integer
    b : A non-negative integer
    m : A positive integer

    Returns
    =======

    r : (a**b) mod m

    >>> from pydsa import mod_inverse
    >>> mod_pow(3, 2, 2)
    1
    >>> mod_pow(4, 3, 7)
    1
    """
    if not isinstance(a, int) or a <= 0:
        raise ValueError("a must be a positive integer.")
    if not isinstance(b, int) or b < 0:
        raise ValueError("b must be a non-negative integer.")
    if not isinstance(m, int) or m <= 0:
        raise ValueError("m must be a positive integer.")
    
    r = 0 if m == 1 else 1
    while b > 0:
        if b & 1:
            r = _mod_mul(r, a, m)
        b = b >> 1
        a = _mod_mul(a, a, m)
    return r
