"""Coupon and CouponBook — complete."""

from dataclasses import dataclass
from typing import Dict, Optional
from enum import Enum


class CouponType(Enum):
    FLAT = "flat"           # $X off total
    PERCENT = "percent"     # X% off total
    FREE_SHIPPING = "free_shipping"


@dataclass
class Coupon:
    code: str
    coupon_type: CouponType
    value: float            # dollar amount or percentage (0-100)
    min_order: float = 0.0  # minimum order amount to use this coupon
    description: str = ""

    def discount_amount(self, subtotal: float) -> float:
        """Return dollar discount for the given subtotal."""
        if coupon_type := self.coupon_type:
            if coupon_type == CouponType.FLAT:
                return min(self.value, subtotal)
            elif coupon_type == CouponType.PERCENT:
                return subtotal * (self.value / 100)
            elif coupon_type == CouponType.FREE_SHIPPING:
                return 0.0  # handled separately
        return 0.0


class CouponBook:
    """Registry of available coupons."""

    _coupons: Dict[str, Coupon] = {
        "SAVE10": Coupon("SAVE10", CouponType.FLAT, 10.0, min_order=50.0,
                         description="$10 off orders over $50"),
        "HALF":   Coupon("HALF", CouponType.PERCENT, 50.0, min_order=0.0,
                         description="50% off everything"),
        "FREESHIP": Coupon("FREESHIP", CouponType.FREE_SHIPPING, 0.0, min_order=25.0,
                           description="Free shipping on orders over $25"),
        "BIG20":  Coupon("BIG20", CouponType.PERCENT, 20.0, min_order=100.0,
                         description="20% off orders over $100"),
    }

    @classmethod
    def get(cls, code: str) -> Optional[Coupon]:
        return cls._coupons.get(code.upper())
