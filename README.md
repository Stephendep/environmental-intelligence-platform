# environmental-intelligence-platform

See how rainfall, temperature and vegetation have changed over time in Lagos State, Nigeria.

> **Status: in development (started December 2026).** Nothing is deployed yet. The roadmap below shows what is finished.

## The problem

Climate and satellite data for Lagos is freely available, but it is spread across several sources with different formats, grid sizes and update schedules. Students, planners and small organisations need technical skills to answer simple questions such as "Was this month drier than normal?" This project brings the data together in one map-based web app.

## Version 1

A user will be able to:

- choose a location in Lagos State on a map
- see its rainfall and temperature history
- see how its vegetation has changed, using the satellite measure NDVI
- see whether a month was drier or wetter than its long-term average
- see a flag when vegetation is well below its normal level for that month

Not included: flood risk scores, crop yield predictions or coverage outside Lagos State.

## Planned architecture

```text
Climate and satellite data
          |
Scheduled Python pipeline: download, check, clean
          |
PostgreSQL + PostGIS
          |
FastAPI backend
          |
React + MapLibre web app
```

## Data sources

| Data | Source | Status |
| --- | --- | --- |
| First rainfall and temperature data | [NASA POWER](https://power.larc.nasa.gov/) | In use first |
| Detailed rainfall | CHIRPS | To be confirmed |
| Detailed temperature | ERA5-Land | To be confirmed |
| Vegetation | Sentinel-2 | To be confirmed |

Each source's licence and citation terms will be recorded here before its data is used in the live app.

## How to run it

1. Install Python and PostgreSQL.
2. Create a database called `environment`, then run `sql/schema.sql` in it.
3. Create a `.env` file containing `DB_PASSWORD=your-postgres-password`.
4. Install the packages and run the pipeline:

```
pip install -r requirements.txt
python load_to_database.py
```

5. Run the tests:

```
pytest
```


## Roadmap

- [x] Download one year of daily data for one Lagos location
- [x] Calculate monthly rainfall totals
- [x] Load the data into PostgreSQL without creating duplicates
- [x] Add automated tests that run on every push
- [ ] Build and deploy the API
- [ ] Build the map and charts
- [ ] Add vegetation data
- [ ] Release version 1

## Limitations

Climate datasets describe areas several kilometres wide or more. Results describe an area, not a single street or property.

## Author

Stephen Nwankpa

