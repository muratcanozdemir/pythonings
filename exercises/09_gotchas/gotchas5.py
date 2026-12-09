"""Money and binary floating point do not mix.

0.1 + 0.2 is not 0.3. `total` receives prices as strings and must return their
exact sum as a Decimal, rounded to cents with halves rounded up.
https://docs.python.org/3/library/decimal.html
"""


def total(prices):
    return round(sum(float(price) for price in prices), 2)
