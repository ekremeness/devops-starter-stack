import os
import psycopg2
from fastapi import FastAPI, HTTPException

app = FastAPI(title="DevOps Starter API")


def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "db"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("POSTGRES_DB", "devopsdb"),
        user=os.getenv("POSTGRES_USER", "devops"),
        password=os.getenv("POSTGRES_PASSWORD", "devops123"),
    )


@app.on_event("startup")
def init_db():
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS visits (
                    id SERIAL PRIMARY KEY,
                    visited_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
                """
            )
            conn.commit()
    finally:
        conn.close()


@app.get("/")
def root():
    return {
        "message": "DevOps Starter Stack calisiyor!",
        "endpoints": ["/health", "/visits"],
    }


@app.get("/health")
def health():
    try:
        conn = get_db_connection()
        with conn.cursor() as cur:
            cur.execute("SELECT 1;")
        conn.close()
        return {"status": "healthy", "database": "connected"}
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Database error: {exc}")


@app.get("/visits")
def record_visit():
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("INSERT INTO visits DEFAULT VALUES RETURNING id;")
            cur.execute("SELECT COUNT(*) FROM visits;")
            total = cur.fetchone()[0]
            conn.commit()
        return {"total_visits": total}
    finally:
        conn.close()
