"""Tests for Product and Coupon (should pass as-is)."""

import unittest
from product import Product
from coupon import Coupon, CouponBook, CouponType


class ProductTest(unittest.TestCase):

    def test_product_fields(self):
        p = Product("p1", "Widget", price=9.99, category="electronics")
        self.assertEqual(p.product_id, "p1")
        self.assertEqual(p.price, 9.99)

    def test_repr(self):
        p = Product("p1", "Widget", price=9.99)
        self.assertIn("Widget", repr(p))


class CouponTest(unittest.TestCase):

    def test_flat_coupon(self):
        c = CouponBook.get("SAVE10")
        self.assertIsNotNone(c)
        self.assertEqual(c.discount_amount(100.0), 10.0)

    def test_flat_coupon_caps_at_subtotal(self):
        c = CouponBook.get("SAVE10")
        # If subtotal < coupon value, discount = subtotal
        self.assertEqual(c.discount_amount(5.0), 5.0)

    def test_percent_coupon(self):
        c = CouponBook.get("HALF")
        self.assertAlmostEqual(c.discount_amount(80.0), 40.0)

    def test_unknown_coupon(self):
        self.assertIsNone(CouponBook.get("FAKECODE"))


if __name__ == "__main__":
    unittest.main()
