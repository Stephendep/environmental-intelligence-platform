-- Places we collect data for
CREATE TABLE locations (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    latitude NUMERIC(8, 5) NOT NULL,
    longitude NUMERIC(8, 5) NOT NULL
);

-- One row per location per day
CREATE TABLE daily_weather (
    location_id INTEGER NOT NULL REFERENCES locations (id),
    date DATE NOT NULL,
    rainfall_mm NUMERIC(6, 2),
    temperature_c NUMERIC(4, 1),
    PRIMARY KEY (location_id, date)  -- Stops the same day being saved twice
);

INSERT INTO locations (name, latitude, longitude)
VALUES ('Lagos Island', 6.45407, 3.39467);