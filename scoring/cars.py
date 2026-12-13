"""Car functions from Ch05/car_profit.py."""

from collections.abc import Mapping


def low_med_hi(d: Mapping[str, object], k: str, breaks: tuple[float, float]) -> str:
    """Put the value d[k] in one of three groups.

    A value equal to a break belongs to the group above it:
    with breaks (18, 35), 18 is "medium" and 35 is "high".
    """
    value = float(d[k])  # type: ignore[arg-type]
    if value < breaks[0]:
        return "low"
    elif value < breaks[1]:
        return "medium"
    else:
        return "high"


def clean_entry(d: Mapping[str, object]) -> dict[str, object]:
    """Reduce one car record to its profit, fuel group and mileage group."""
    profit = float(d.get("price-sell", 0)) - float(d.get("price-buy", 0))  # type: ignore[arg-type]
    return {
        "profit": profit,
        "mpg": low_med_hi(d, "mpg", (18, 35)),
        "odo": low_med_hi(d, "odo", (60000, 105000)),
    }
