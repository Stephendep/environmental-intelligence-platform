import pandas as pd

from monthly_rainfall import build_daily_table, monthly_rainfall


def make_nasa_data(rainfall, temperature):
    """Build fake data shaped like NASA's, so tests don't need the internet."""
    return {"properties": {"parameter": {"PRECTOTCORR": rainfall, "T2M": temperature}}}


def test_missing_value_becomes_blank():
    data = make_nasa_data(
        rainfall={"20250101": -999, "20250102": 5.0},
        temperature={"20250101": 27.0, "20250102": 28.0},
    )
    daily = build_daily_table(data)

    assert pd.isna(daily.loc[pd.Timestamp("2025-01-01"), "rainfall_mm"])
    assert daily.loc[pd.Timestamp("2025-01-02"), "rainfall_mm"] == 5.0


def test_monthly_total_adds_up_rain():
    data = make_nasa_data(
        rainfall={"20250101": 2.0, "20250102": 3.0, "20250201": 10.0},
        temperature={"20250101": 26.0, "20250102": 28.0, "20250201": 30.0},
    )
    result = monthly_rainfall(build_daily_table(data))

    assert result.loc["2025-01", "total_mm"] == 5.0
    assert result.loc["2025-02", "total_mm"] == 10.0
    assert result.loc["2025-01", "avg_temp_c"] == 27.0


def test_missing_days_are_counted():
    data = make_nasa_data(
        rainfall={"20250101": -999, "20250102": 4.0},
        temperature={"20250101": 27.0, "20250102": 27.0},
    )
    result = monthly_rainfall(build_daily_table(data))

    assert result.loc["2025-01", "missing_days"] == 1
    assert result.loc["2025-01", "total_mm"] == 4.0