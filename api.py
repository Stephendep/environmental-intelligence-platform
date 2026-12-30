from fastapi import FastAPI

app = FastAPI(title="Environmental Intelligence Platform")


@app.get("/health")
def health():
    # A simple check that the API is running
    return {"status": "ok"}