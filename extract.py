# Week 3, Lab 2: extract the current temperature for each city.
# Calls the free Open-Meteo API. No key is needed.
# Needs cities.csv in the same folder and internet access.
# Run it with: python extract.py
import pandas as pd
import requests
import json
URL = "https://api.open-meteo.com/v1/forecast"
cities = pd.read_csv("cities.csv")
rows = []
for c in cities.itertuples():
    p = {"latitude": c.lat, "longitude": c.lon,
         "current": "temperature_2m"}
    r = requests.get(URL, params=p, timeout=30)
    r.raise_for_status()
    temp = r.json()["current"]["temperature_2m"]
    rows.append({"city": c.city, "temp_c": temp})
with open("weather.json", "w") as f:
    json.dump(rows, f, indent=2)
print(pd.read_json("weather.json"))
