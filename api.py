from fastapi import FastAPI, HTTPException

from load_to_database import LOCATION_NAME, connect, get_location_id

app = FastAPI(title="Environmental Intelligence Platform")


@app.get("/health")
def health():
    # A simple check that the API is running
    return {"status": "ok"}


@app.get("/rainfall/{year}")
def rainfall(year: int):
    # Monthly rainfall for one year, compared with the 25-year normal
    conn = connect()
    try:
        location_id = get_location_id(conn, LOCATION_NAME)
        rows = conn.run(
            """
            SELECT month, total_rain_mm, normal_rain_mm, percent_of_normal, rainfall_status
            FROM rainfall_vs_normal
            WHERE location_id = :location_id
              AND EXTRACT(YEAR FROM month) = :year
            ORDER BY month
            """,
            location_id=location_id,
            year=year,
        )
    finally:
        conn.close()  # Always close the connection, even if something goes wrong

    if not rows:
        raise HTTPException(status_code=404, detail=f"No rainfall data for {year}")

    return [
        {
            "month": row[0],
            "total_rain_mm": row[1],
            "normal_rain_mm": row[2],
            "percent_of_normal": row[3],
            "rainfall_status": row[4],
        }
        for row in rows
    ]