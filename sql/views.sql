-- Total rainfall and average temperature for each location and month
CREATE OR REPLACE VIEW monthly_weather AS
SELECT
    location_id,
    DATE_TRUNC('month', date)::date AS month,
    ROUND(SUM(rainfall_mm), 1) AS total_rain_mm,
    ROUND(AVG(temperature_c), 1) AS avg_temp_c,
    COUNT(*) - COUNT(rainfall_mm) AS missing_days
FROM daily_weather
GROUP BY location_id, DATE_TRUNC('month', date);

-- Compare each month's rainfall with the average for that calendar month
CREATE OR REPLACE VIEW rainfall_vs_normal AS
WITH with_normal AS (
    SELECT
        location_id,
        month,
        total_rain_mm,
        AVG(total_rain_mm) OVER (
            PARTITION BY location_id, EXTRACT(MONTH FROM month)
        ) AS normal_rain_mm
    FROM monthly_weather
)
SELECT
    location_id,
    month,
    total_rain_mm,
    ROUND(normal_rain_mm, 1) AS normal_rain_mm,
    ROUND(100 * total_rain_mm / NULLIF(normal_rain_mm, 0)) AS percent_of_normal,
    CASE
        WHEN total_rain_mm < 0.5 * normal_rain_mm THEN 'Much drier than normal'
        WHEN total_rain_mm < 0.8 * normal_rain_mm THEN 'Drier than normal'
        WHEN total_rain_mm <= 1.2 * normal_rain_mm THEN 'Near normal'
        ELSE 'Wetter than normal'
    END AS rainfall_status
FROM with_normal;