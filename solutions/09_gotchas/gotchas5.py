from decimal import ROUND_HALF_UP, Decimal


def total(prices):
    exact = sum(map(Decimal, prices), Decimal())
    return exact.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
