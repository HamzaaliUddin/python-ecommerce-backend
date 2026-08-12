from fastapi import FastAPI

from app.db.health import check_database_connection

app = FastAPI()


@app.get("/health")
def health_check():
    database_connected = check_database_connection()

    return {
        "status": "ok",
        "database": "connected" if database_connected else "disconnected",
    }