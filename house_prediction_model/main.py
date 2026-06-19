from fastapi import FastAPI
from sqlalchemy import create_engine, text

app = FastAPI()

engine = create_engine("sqlite:///student.db")

@app.get("/")
def home():
    return {"message": "FastAPI Connected to Database"}

@app.get("/students")
def students():
    with engine.connect() as conn:
        conn.execute(
            text("CREATE TABLE IF NOT EXISTS student(id INTEGER, name TEXT)")
        )

        conn.execute(
            text("INSERT INTO student VALUES(1,'Premeka')")
        )

        conn.commit()

        result = conn.execute(text("SELECT * FROM student"))

        return result.fetchall()