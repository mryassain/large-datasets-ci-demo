from scoring.cars import clean_entry, low_med_hi, profit_margin

BREAKS = (18, 35)


def test_below_first_break_is_low():
    assert low_med_hi({"mpg": 12}, "mpg", BREAKS) == "low"


def test_value_on_the_break_is_medium():
    assert low_med_hi({"mpg": 18}, "mpg", BREAKS) == "medium"


def test_above_second_break_is_high():
    assert low_med_hi({"mpg": 40}, "mpg", BREAKS) == "high"


def test_clean_entry_computes_profit_and_groups():
    car = {"price-buy": 9000, "price-sell": 11500, "mpg": 30, "odo": 120000}
    assert clean_entry(car) == {"profit": 2500.0, "mpg": "medium", "odo": "high"}


def test_profit_margin_is_a_percentage_of_the_selling_price():
    assert profit_margin({"price-buy": 9000, "price-sell": 12000}) == 25.0


def test_profit_margin_of_a_car_with_no_price_is_zero():
    assert profit_margin({}) == 0.0


def test_profit_margin_is_rounded_to_two_decimals():
    assert profit_margin({"price-buy": 2, "price-sell": 3}) == 33.33
