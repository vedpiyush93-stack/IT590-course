"""Course datasets, loaded and tidied. Provenance and licences: data/README.md."""

import io
import urllib.request
import zipfile
from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
BIKESHARE_ZIP = "https://archive.ics.uci.edu/static/public/275/bike+sharing+dataset.zip"


def bikeshare() -> pd.DataFrame:
    """Daily Capital Bikeshare rentals, Washington D.C., 2011-2012 (731 days).

    Source: UCI Machine Learning Repository, dataset 275 (Fanaee-T 2013), licence CC BY 4.0,
    https://doi.org/10.24432/C5W894. Uses the course copy if present, else downloads from UCI.
    """
    local = DATA_DIR / "bikeshare_day.csv"
    if local.exists():
        raw = pd.read_csv(local)
    else:
        with urllib.request.urlopen(BIKESHARE_ZIP) as resp:
            raw = pd.read_csv(zipfile.ZipFile(io.BytesIO(resp.read())).open("day.csv"))
    # Natural units: the dataset's Readme says temp was divided by 41, atemp (feels-like) by 50,
    # humidity by 100 and wind speed by 67. Season code 1 covers 21 Dec - 20 Mar, so it is winter.
    seasons = {1: "winter", 2: "spring", 3: "summer", 4: "fall"}
    weather = {1: "clear", 2: "mist", 3: "rain_snow"}
    return pd.DataFrame({
        "date": pd.to_datetime(raw["dteday"]),
        "is_2012": raw["yr"],
        "season": pd.Categorical(raw["season"].map(seasons), categories=list(seasons.values())),
        "weather": pd.Categorical(raw["weathersit"].map(weather), categories=list(weather.values())),
        "workingday": raw["workingday"],
        "temp_c": (raw["temp"] * 41).round(1),
        "feels_c": (raw["atemp"] * 50).round(1),
        "humidity": (raw["hum"] * 100).round(0),
        "wind": (raw["windspeed"] * 67).round(1),
        "rentals": raw["cnt"],
    })
