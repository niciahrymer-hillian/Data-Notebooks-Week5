# Data-Notebooks-Week5 — Kanban Cards (Condensed)

Six cards, in order. Each one = a card title + a checklist. Paste into Trello, GitHub Projects, Jira, etc.

---

### Card 1 — Newark DE Tree Survey

- [ ] Import `pandas` and `numpy`
- [ ] Read `data/newark_tree_data.csv` into a DataFrame
- [ ] Show first few rows with `head()`
- [ ] Print number of columns and column names
- [ ] Re-read CSV with `index_col='ID'` and `usecols=['ID','UNIQUEID','COMMON','BOTANICAL','COND','RISK','HEIGHT']`
- [ ] Confirm shape is 4,193 rows
- [ ] Find min and max of HEIGHT
- [ ] Run `describe()` on HEIGHT
- [ ] Turn on `%matplotlib inline`
- [ ] Plot histogram of HEIGHT
- [ ] Count stumps (expect 100) and vacant sites (expect 6)
- [ ] Get COND `value_counts()`, reorder, plot bar graph
- [ ] Count missing COND values, explain why
- [ ] Get RISK `value_counts()`, plot pie chart with green/yellow/orange (Low/Mod/High)
- [ ] Count missing RISK values, explain why
- [ ] Show row by position with `iloc[1]`
- [ ] Show row by label with `loc[1]`

---

### Card 2 — NOAA Daily Summaries

- [ ] Get a NOAA API token; confirm GHCND dataset in Postman
- [ ] Read GHCN-Daily README (TMAX/TMIN are tenths of °C)
- [ ] GET Jan 2018 New Castle County data (datasetid=GHCND, locationid=FIPS:10003, limit=1000, offset=1)
- [ ] GET second page (offset=1001)
- [ ] Save responses to `data/daily_summaries/daily_summaries_FIPS10003_jan_2018_0.json` and `_1.json`
- [ ] Build `json_helper.py` with `read_json` and `read_all_json_files`
- [ ] In notebook: `import json_helper`, load all JSON into `df_daily_summaries`
- [ ] Display summary; count distinct stations
- [ ] Build `temps_max` (datatype == TMAX, only `date` and `value`)
- [ ] Report count, mean, min, max for `temps_max`
- [ ] Plot Max Temps Jan 2018 line graph
- [ ] Build `temps_min` (datatype == TMIN, only `date` and `value`)
- [ ] Report count, mean, min, max for `temps_min`
- [ ] Plot Min Temps line graph
- [ ] Plot TMAX (red) and TMIN (blue) on the same axes

---

### Card 3 — NOAA Locations

- [ ] Copy `locations_*.json` from Data Acquisition Lab into `data/locations/`
- [ ] Implement `read_json(file_path)` function
- [ ] Use it to load `data/locations/locations_4.json` into `json_contents`
- [ ] Build a DataFrame from `json_contents['results']`
- [ ] Filter rows where `name` contains "Durham"
- [ ] Implement `read_all_json_files(JSON_ROOT)` (combines all files, adds `source` column)
- [ ] Load all locations into one DataFrame
- [ ] Confirm shape; show `head()` and `tail()`
- [ ] Show two different ways to confirm `id` is unique
- [ ] Look up row with id `CITY:TU000041` (note source file)
- [ ] Look up row with id `CLIM:0405` (note source file)
- [ ] Count unique values in `source` column
- [ ] Count records from `locations_38.json`
- [ ] Pickle the DataFrame to `data/locations_data_frame.pickle`
- [ ] In Part 2 notebook: load the pickle and display the DataFrame

---

### Card 4 — NOAA Monthly Summaries

- [ ] Pull GSOM TAVG data for FIPS:10003 in 10-year windows starting 1938-01-01
- [ ] Save each chunk to `data/monthly_summaries/FIPS10003_avg_<startYear>_to_<endYear>.json`
- [ ] Verify ~8 files cover 1938 → 2018+
- [ ] Make `json_helper` importable in this notebook
- [ ] Load all monthly JSON into one DataFrame
- [ ] Show summary; count stations and rows per station
- [ ] Build `df_wilm_readings` for station `GHCND:USW00013781` (Wilmington Airport)
- [ ] Build `jan_readings` (January only, sorted by date)
- [ ] Print shape of `jan_readings`
- [ ] Plot line graph: year (x) vs avg Jan temp °C (y), 1938–2017+, labeled axes, readable ticks

---

### Card 5 — Wilmington DE Registered Voters

- [ ] Import `pandas` and `numpy`
- [ ] List `data/` files with `!ls data` (bash magic)
- [ ] Load `ActiveFile-Wilm1thru8-20191015.csv` into a DataFrame
- [ ] Print column names and shape
- [ ] Build `grouped_zc = df.groupby('HOME-ZIPCODE')`
- [ ] Print type of `grouped_zc`; show `grouped_zc.groups`
- [ ] Run `grouped_zc.size()` and plot pie chart of voters per zip
- [ ] Build `grouped_yob = df.groupby('YEAR-OF-BIRTH')`
- [ ] Show `grouped_yob.groups`; pull voters born in 1900
- [ ] Plot histogram of YEAR-OF-BIRTH (try different `bins`)
- [ ] Build `grouped_p = df.groupby('PARTY')`
- [ ] Show `grouped_p.groups`; run `grouped_p.size()`
- [ ] Plot bar chart of voters per party
- [ ] Build `df_legal_names` from the documentation PDF (party code → legal name)
- [ ] Build `df_party_counts` from `grouped_p.size().reset_index(name='count')`
- [ ] Merge `df_party_counts` and `df_legal_names` on `PARTY`
- [ ] Plot bar chart again with legal names on x-axis

---

### Card 6 — Data Acquisition Lab

- [ ] Install Postman; request a NOAA API token
- [ ] Confirm `/locations` returns `count: 38859`
- [ ] Verify `?limit=1000&offset=1` returns 1,000 results
- [ ] Create `make_requests.py` at repo root
- [ ] Read token from environment variable (don't hard-code)
- [ ] Build URL with `urllib.parse.urlencode` (`limit`, `offset`)
- [ ] Send request with `urllib.request` + `token` header
- [ ] Save first response as `locations_0.json`
- [ ] Loop with `range(3)` to test 3 calls (offsets 1, 1001, 2001)
- [ ] Expand loop to `range(39)` → produce `locations_0.json` through `locations_38.json`
- [ ] Confirm 39 files exist (`ls locations_*.json | wc -l`)
- [ ] Move/copy files into `NOAALocations/data/locations/` for Card 3

---

### Repo Setup (one-time)

- [ ] `.gitignore` covers `data/`, `*.pickle`, token files
- [ ] Top-level README links to all 6 notebooks
- [ ] `requirements.txt`: `pandas`, `numpy`, `matplotlib`, `jupyterlab`
- [ ] `NOAA_TOKEN` set in shell (needed for Cards 2, 4, 6)
