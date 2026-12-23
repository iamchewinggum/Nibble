from fastapi import FastAPI, HTTPException

from db.connection import connect

app = FastAPI(title="Nibble")


@app.get("/health")
def health():
    try:
        with connect() as conn:
            conn.execute("SELECT 1")
    except Exception:
        raise HTTPException(status_code=503, detail="database unavailable")
    return {"status": "ok"}