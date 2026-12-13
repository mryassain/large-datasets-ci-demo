"""Phase 2: price after a discount."""


def apply_discount(price: float, percent: float) -> float:
    """Return the price after taking off `percent` percent."""
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")
    return round(price * (1 - percent / 100), 2)
