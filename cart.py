"""
Cart — has 2 bugs in discount logic. Find and fix them.

Bug 1: Percentage discount is applied to post-flat-discount price,
       causing double-discounting. It should apply to the original item price.
Bug 2: The $100 threshold bulk discount checks pre-discount subtotal
       but should check post-item-discount subtotal.
"""

from typing import Dict, List, Optional, Tuple
from product import Product
from coupon import Coupon, CouponBook, CouponType

SHIPPING_RATE = 5.99
FREE_SHIPPING_THRESHOLD = 75.0
BULK_DISCOUNT_THRESHOLD = 100.0
BULK_DISCOUNT_RATE = 0.05   # 5% off when subtotal > $100


class CartItem:
    def __init__(self, product: Product, quantity: int, discount_pct: float = 0.0):
        self.product = product
        self.quantity = quantity
        self.discount_pct = discount_pct   # e.g. 10.0 = 10% off this item

    def line_total(self) -> float:
        """
        BUG 1: This applies discount_pct to original price correctly,
        but Cart.subtotal() applies a flat discount first, then calls
        line_total() which re-applies percentage on the already-reduced price.

        Actually the bug is in how Cart stacks discounts — see Cart.subtotal().
        """
        discounted = self.product.price * (1 - self.discount_pct / 100)
        return discounted * self.quantity


class Cart:
    """Shopping cart with discount and coupon support."""

    def __init__(self):
        self._items: List[CartItem] = []
        self._flat_discount: float = 0.0    # flat $ off subtotal (before bulk)
        self._coupon: Optional[Coupon] = None
        self.free_shipping: bool = False

    def add(self, product: Product, quantity: int = 1, discount_pct: float = 0.0) -> None:
        """Add a product to the cart."""
        for item in self._items:
            if item.product.product_id == product.product_id:
                item.quantity += quantity
                return
        self._items.append(CartItem(product, quantity, discount_pct))

    def remove(self, product_id: str) -> bool:
        for i, item in enumerate(self._items):
            if item.product.product_id == product_id:
                self._items.pop(i)
                return True
        return False

    def item_subtotal(self) -> float:
        """Sum of all line totals before any cart-level discounts."""
        return sum(item.line_total() for item in self._items)

    def subtotal(self) -> float:
        """
        Subtotal after item discounts and flat discount, before shipping and coupon.

        BUG 1: flat discount is subtracted first, then bulk discount checks
               the original subtotal (before flat discount) — should check after.
        BUG 2: bulk discount threshold should be checked against item_subtotal
               AFTER flat discount, not before.
        """
        raw = self.item_subtotal()
        after_flat = raw - self._flat_discount

        # BUG 2: This checks raw instead of after_flat
        if after_flat > BULK_DISCOUNT_THRESHOLD:
            after_flat -= after_flat * BULK_DISCOUNT_RATE

        return max(0.0, after_flat)

    def shipping(self) -> float:
        if self.free_shipping:
            return 0.0
        if self.subtotal() >= FREE_SHIPPING_THRESHOLD:
            return 0.0
        return SHIPPING_RATE

    def apply_coupon(self, code: str) -> None:
        """
        Apply a coupon by code.

        Raises ValueError if coupon not found or min_order not met.

        TODO: implement this method.
        Steps:
          1. Look up coupon in CouponBook
          2. Check coupon minimum order against subtotal()
          3. Set self._coupon
          4. If FREE_SHIPPING, also set self.free_shipping = True
        """
        coupon = CouponBook.get(code)
        if coupon and coupon.min_order<=self.subtotal():
            self._coupon = coupon
            self.free_shipping = True if coupon.coupon_type == CouponType.FREE_SHIPPING else False
        else:
            raise ValueError

        

    def total(self) -> float:
        """Final total = subtotal + shipping - coupon discount."""
        sub = self.subtotal()
        ship = self.shipping()
        coupon_discount = 0.0
        if self._coupon:
            coupon_discount = self._coupon.discount_amount(sub)
        return max(0.0, sub + ship - coupon_discount)

    def summary(self) -> str:
        """
        Return a human-readable cart summary.
        

        TODO: implement (Part 3).

        Example output:
          Cart Summary
          ─────────────
          2x Widget        $19.98
          1x Gadget        $29.99
          ─────────────
          Subtotal:        $49.97
          Shipping:         $5.99
          Coupon SAVE10:  -$10.00
          ─────────────
          TOTAL:           $45.96
        """
        lines = []
        lines.append("Cart Summary")
        lines.append("─────────────")
        for item in self._items:
            line = f"{item.quantity}x {item.product.name}        ${item.line_total():.2f}"
            lines.append(line)
        lines.append("─────────────")
        lines.append(f"Subtotal:    ${self.subtotal():.2f}")
        lines.append(f"Shipping:    ${self.shipping():.2f}")
        if self._coupon:
            lines.append(f"Coupon {self._coupon.code}:  -${self._coupon.discount_amount(self.subtotal()):.2f}")
        lines.append("─────────────")
        lines.append(f"TOTAL:       ${self.total():.2f}")
        return "\n".join(lines)


    def item_count(self) -> int:
        return sum(i.quantity for i in self._items)

    def is_empty(self) -> bool:
        return len(self._items) == 0
