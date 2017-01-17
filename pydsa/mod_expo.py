# Modular Exponentiation
# https://en.wikipedia.org/wiki/Modular_exponentiation
# Complexity: O(log(exponent))

def mod_expo(base, exponent, modulus):
    """
    Calculates (base**exponent) % modulus using Modular Exponentiation
    
    >>> from pydsa import mod_expo
    >>> mod_expo(3, 23, 5)
    2
    >>> mod_expo(45, 223, 11)
    1
    >>> mod_expo(78, 21, 14)
    8

    """
    result = 1
    while exponent > 0:
        if exponent % 2 == 1:
            result = (result * base) % modulus
        exponent = exponent >> 1
        base = (base * base) % modulus

    return result % modulus
