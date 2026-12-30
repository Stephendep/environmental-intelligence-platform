from pathlib import Path
import pandas as pd
import requests

# Daily rainfall and temperature for one point in Lagos, 2025
URL = "https://power.larc.nasa.gov/api/temporal/daily/point"
PARAMS = {
    "parameters": "PRECTOTCORR,T2M", # Daily rainfall (mm) and temperature at 2 m (°C)
    "community": "AG",
    "longitude": 3.394670,
    "latitude": 6.454070,
    "format": "JSON",
}
MISSING_VALUE = -999  # NASA uses -999 for days with no data
DATA_FILE = Path("data/lagos_daily_2025.csv")


def download_weather(year=2025):
    # Ask NASA for one full year, from 1 January to 31 December
    params = {**PARAMS, "start": f"{year}0101", "end": f"{year}1231"}
    response = requests.get(URL, params=params, timeout=60)
    response.raise_for_status()  # Stop with an error if the download fails
    return response.json()

def build_daily_table(data):
    values = data["properties"]["parameter"]
    daily = pd.DataFrame(
        {
            "rainfall_mm": values["PRECTOTCORR"],
            "temperature_c": values["T2M"],
        }
    )
    daily.index = pd.to_datetime(daily.index, format="%Y%m%d")
    # Blank out missing days so they don't distort the totals
    return daily.replace(MISSING_VALUE, float("nan"))

def save_daily_table(daily):
    DATA_FILE.parent.mkdir(exist_ok=True)  # Create the data folder if it doesn't exist
    daily.to_csv(DATA_FILE, index_label="date")


def monthly_rainfall(daily):
    months = daily.index.strftime("%Y-%m")
    rain_by_month = daily["rainfall_mm"].groupby(months)
    temp_by_month = daily["temperature_c"].groupby(months)
    return pd.DataFrame(
        {
            "total_mm": rain_by_month.sum().round(1),
            "avg_temp_c": temp_by_month.mean().round(1),
            # Count missing days, so we know which totals to trust
            "missing_days": rain_by_month.apply(lambda days: days.isna().sum()),
        }
    )


if __name__ == "__main__":
    weather = download_weather()
    daily_table = build_daily_table(weather)
    save_daily_table(daily_table)
    print(f"Saved {len(daily_table)} days to {DATA_FILE}")
    print(monthly_rainfall(daily_table))