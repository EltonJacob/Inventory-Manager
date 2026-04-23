"""Product class — complete."""

from dataclasses import dataclass


@dataclass
class Product:
    product_id: str
    name: str
    price: float        # base price in dollars
    category: str = "general"
    weight_kg: float = 0.0

    def __repr__(self) -> str:
        return f"Product({self.product_id!r}, {self.name!r}, ${self.price:.2f})"
