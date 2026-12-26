"""Lesson 1: a parameterized family of prediction functions.

Run with Python 3. No third-party dependencies. No training takes place here.
"""

OBSERVATIONS = [(1000, 200000), (1200, 240000), (1500, 300000),
                (1800, 360000), (2000, 400000)]


def calculate_salary(hours: float, hourly_rate: float) -> float:
    return hours * hourly_rate


def predict_house_price(area: float, price_per_sqft: float) -> float:
    return area * price_per_sqft


def mean_absolute_error(price_per_sqft: float) -> float:
    """Evaluate a manually chosen parameter against the fixed observations."""
    return sum(abs(predict_house_price(area, price_per_sqft) - price)
               for area, price in OBSERVATIONS) / len(OBSERVATIONS)


if __name__ == "__main__":
    print(f"Weekly salary: ${calculate_salary(40, 25):,.0f}")
    for w in (100, 150, 200, 300):
        prediction = predict_house_price(1500, w)
        error = mean_absolute_error(w)
        print(f"w={w:3}: prediction=${prediction:,.0f}, MAE=${error:,.0f}")
    assert calculate_salary(40, 25) == 1000
    assert predict_house_price(1500, 200) == 300000
    assert mean_absolute_error(150) == 75000
    assert mean_absolute_error(200) == 0
