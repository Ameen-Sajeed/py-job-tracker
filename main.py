from fastapi import FastAPI
from models import JobApplication
from database import get_connection, create_table

app = FastAPI(title="Job Application Tracker")


@app.on_event("startup")
def startup():
    create_table()


@app.get("/")
def home():
    return {"message": "Job Tracker API is running"}


@app.post("/applications")
def create_application(application: JobApplication):

    connection = get_connection()

    cursor = connection.execute("""
        INSERT INTO applications
        (company, position, location, salary, status)
        VALUES (?, ?, ?, ?, ?)
    """, (
        application.company,
        application.position,
        application.location,
        application.salary,
        application.status
    ))

    connection.commit()

    application_id = cursor.lastrowid

    connection.close()

    return {
        "message": "Application created",
        "id": application_id
    }


@app.get("/applications")
def get_applications():

    connection = get_connection()

    rows = connection.execute(
        "SELECT * FROM applications"
    ).fetchall()

    connection.close()

    return [dict(row) for row in rows]