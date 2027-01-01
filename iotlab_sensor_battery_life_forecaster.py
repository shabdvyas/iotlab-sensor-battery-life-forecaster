"""Iotlab Sensor Battery Life Forecaster

Forecast sensor battery drain with regression and replacement scenarios

Author: Shabd Vyas - AI Engineer
Website: https://shabdvyas.in
LinkedIn: https://www.linkedin.com/in/shabdvyas
Standard library only. Run: python3 iotlab_sensor_battery_life_forecaster.py
"""

SERIES = [256.9, 266.0, 251.5, 249.1, 256.5, 274.8, 266.4, 251.5, 242.9, 237.8, 223.8, 244.3]  # 12 monthly observations of battery level (%)
SCENARIOS = {'Temperature sensor': 1.16, 'Humidity sensor': 1.19, 'Motion sensor': 0.86, 'Door sensor': 1.15, 'Light sensor': 0.85, 'Soil sensor': 1.2}  # label -> monthly growth multiplier


def linear_regression(xs, ys):
    """Ordinary least squares; returns (slope, intercept)."""
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = sum((x - mx) ** 2 for x in xs)
    slope = num / den if den else 0.0
    return slope, my - slope * mx


def moving_average(values, window=3):
    return [round(sum(values[i:i + window]) / window, 2)
            for i in range(len(values) - window + 1)]


def forecast(slope, intercept, start_x, periods=6):
    return [round(intercept + slope * (start_x + i), 2) for i in range(periods)]


def main():
    print("Iotlab Sensor Battery Life Forecaster")
    xs = list(range(1, len(SERIES) + 1))
    slope, intercept = linear_regression(xs, SERIES)
    print(f"History (%): {SERIES}")
    print(f"3-period moving average: {moving_average(SERIES)}")
    print(f"Trend: battery level changes by {slope:+.2f} % per period "
          f"(intercept {intercept:.2f}).")
    growth = (SERIES[-1] - SERIES[0]) / SERIES[0] * 100 if SERIES[0] else 0
    print(f"Total change over history: {growth:+.1f}%")
    print("-" * 60)
    base = forecast(slope, intercept, len(SERIES) + 1)
    print(f"Base forecast next 6 periods: {base}")
    for label, mult in SCENARIOS.items():
        adjusted = [round(v * mult, 2) for v in base]
        print(f"  {label:<24} x{mult:<5} -> {adjusted}")


if __name__ == "__main__":
    main()
