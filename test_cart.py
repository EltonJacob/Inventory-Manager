"""Tests for Cart. Fix cart.py bugs, then implement coupon + summary."""

import unittest
from product import Product
from cart import Cart, BULK_DISCOUNT_THRESHOLD, BULK_DISCOUNT_RATE, FREE_SHIPPING_THRESHOLD


def p(name="Widget", price=10.0):
    return Product(name.lower(), name, price=price)


class CartDiscountBugTests(unittest.TestCase):
    """Part 1 — expose and verify fixes for the 2 discount bugs."""

    def test_bulk_discount_applied_correctly(self):
        """Bulk discount: 5% off when subtotal after flat discount > $100."""
        cart = Cart()
        cart.add(p("Expensive", 120.0), quantity=1)
        cart.add(p("Extra", 0.0), quantity=1)  # padding

        # No flat discount: raw=120, bulk applies → 120 * 0.95 = 114
        self.assertAlmostEqual(cart.subtotal(), 120.0 * (1 - BULK_DISCOUNT_RATE), places=2)

    def test_flat_discount_then_bulk_threshold(self):
        """If flat discount brings total below $100, bulk discount should NOT apply."""
        cart = Cart()
        cart.add(p("Item", 110.0))
        cart._flat_discount = 15.0  # brings it to $95, below $100 threshold
        # Should NOT apply bulk discount: subtotal = 110 - 15 = 95
        self.assertAlmostEqual(cart.subtotal(), 95.0, places=2)

    def test_empty_cart_total(self):
        cart = Cart()
        self.assertEqual(cart.total(), Cart().shipping())

    def test_shipping_free_over_threshold(self):
        cart = Cart()
        cart.add(p("Item", FREE_SHIPPING_THRESHOLD + 1))
        self.assertEqual(cart.shipping(), 0.0)


class CouponTests(unittest.TestCase):
    """Part 2 — implement apply_coupon(), then verify."""

    def test_apply_coupon_reduces_total(self):
        cart = Cart()
        cart.add(p("Item", 60.0))
        cart.apply_coupon("SAVE10")
        # subtotal ~= 60, minus 10 coupon + shipping
        self.assertLess(cart.total(), 60.0)

    def test_coupon_min_order_not_met(self):
        cart = Cart()
        cart.add(p("Cheap", 5.0))
        with self.assertRaises(ValueError):
            cart.apply_coupon("SAVE10")  # requires $50 min

    def test_unknown_coupon_raises(self):
        cart = Cart()
        cart.add(p("Item", 60.0))
        with self.assertRaises(ValueError):
            cart.apply_coupon("FAKECODE")

    def test_free_shipping_coupon(self):
        cart = Cart()
        cart.add(p("Item", 30.0))
        cart.apply_coupon("FREESHIP")
        self.assertEqual(cart.shipping(), 0.0)

    def test_coupon_replaced_on_reapply(self):
        cart = Cart()
        cart.add(p("Item", 200.0))
        cart.apply_coupon("SAVE10")
        total_with_save10 = cart.total()
        cart.apply_coupon("BIG20")
        total_with_big20 = cart.total()
        # BIG20 gives 20% off 200 = $40 vs SAVE10 gives $10 — BIG20 should be cheaper
        self.assertLess(total_with_big20, total_with_save10)


class SummaryTest(unittest.TestCase):
    """Part 3 — implement summary()."""

    def test_summary_returns_string(self):
        cart = Cart()
        cart.add(p("Widget", 10.0), quantity=2)
        result = cart.summary()
        self.assertIsInstance(result, str)

    def test_summary_contains_total(self):
        cart = Cart()
        cart.add(p("Widget", 10.0))
        result = cart.summary()
        if result:
            self.assertIn("TOTAL", result.upper())


if __name__ == "__main__":
    unittest.main()
