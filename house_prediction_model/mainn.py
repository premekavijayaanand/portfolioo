from fastapi import FastAPI
from sqlalchemy import create_engine, text

app = FastAPI()

# database connection (SQLite file will auto-create)
engine = create_engine("sqlite:///students.db")
with engine.connect() as conn:
    conn.execute(text("""
        CREATE TABLE IF NOT EXISTS student (
            id INTEGER PRIMARY KEY,
            name TEXT
        )
    """))
    conn.commit()
    @app.get("/")
def home():
    return {"message": "DB Connected"}