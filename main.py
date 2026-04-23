"""Demo runner for the shopping cart."""

from product import Product
from cart import Cart


def main():
    print("=== Shopping Cart Demo ===\n")

    widget = Product("w1", "Widget", price=9.99, category="electronics")
    gadget = Product("g1", "Gadget", price=29.99, category="electronics")
    shirt  = Product("s1", "T-Shirt", price=19.99, category="clothing")

    cart = Cart()
    cart.add(widget, quantity=2)
    cart.add(gadget, quantity=1)
    cart.add(shirt,  quantity=1, discount_pct=10)  # 10% off shirt

    print(f"Item subtotal:     ${cart.item_subtotal():.2f}")
    print(f"Subtotal:          ${cart.subtotal():.2f}")
    print(f"Shipping:          ${cart.shipping():.2f}")
    print(f"Total (no coupon): ${cart.total():.2f}")

    print("\nApplying coupon SAVE10...")
    try:
        cart.apply_coupon("SAVE10")
        print(f"Total (with coupon): ${cart.total():.2f}")
    except Exception as e:
        print(f"Coupon error: {e}")

    print("\nSummary:")
    summary = cart.summary()
    print(summary if summary else "(summary() not implemented yet)")


if __name__ == "__main__":
    main()
