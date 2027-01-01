# Week 3 trainer files

Run the files in this order, all in one week03 folder.

- cities.csv: Lab 1 Part 1. Four cities with state, region, latitude and longitude.
- make_raw.py: Lab 1 Part 2. Makes sales_raw.csv, messy on purpose.
- extract.py: Lab 2. Calls the Open-Meteo API and saves weather.json. Needs internet.
- profile.py: Lab 3. Writes profile.txt.
- transform.py: Labs 4 and 5 together. Cleans, joins, runs three quality checks, prints the region table and saves sales_clean.csv.
- requirements.txt: pandas and requests.

Nothing to rename in these files.

Expected results:
- profile.txt: 1,020 rows and 3 columns, 10 missing amounts, 20 duplicates, " chennai " 21 times.
- transform.py: 981 clean rows. Orders by region: East 241, North 252, South 259, West 229.

The Lab 5 slide asks learners to change 100000 to 1000 once, to hear a check fail. This file has the correct value, 100000.
