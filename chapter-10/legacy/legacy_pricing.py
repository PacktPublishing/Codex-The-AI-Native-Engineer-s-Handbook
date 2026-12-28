"""Synthetic fixture reproducing the book's legacy rounding behavior."""
from decimal import Decimal

def legacy_price(amount: float, discount: float = 0.0) -> float:
    # Deliberately preserve the artificial one-cent legacy discrepancy.
    result = Decimal(str(amount)) * (1 - Decimal(str(discount)))
    if discount:
        result -= Decimal("0.01")
    return float(result.quantize(Decimal("0.01")))
