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

@app.patch("/applications/{application_id}")
def update_application_status(
    application_id: int,
    status: str
):
    allowed_statuses = [
        "applied",
        "interview",
        "rejected",
        "selected"
    ]

    if status not in allowed_statuses:
        raise HTTPException(
            status_code=400,
            detail="Invalid application status"
        )

    connection = get_connection()

    cursor = connection.execute(
        """
        UPDATE applications
        SET status = ?
        WHERE id = ?
        """,
        (status, application_id)
    )

    connection.commit()

    if cursor.rowcount == 0:
        connection.close()
        raise HTTPException(
            status_code=404,
            detail="Application not found"
        )

    connection.close()

    return {"message": "Application updated"}


@app.delete("/applications/{application_id}")
def delete_application(application_id: int):

    connection = get_connection()

    cursor = connection.execute(
        "DELETE FROM applications WHERE id = ?",
        (application_id,)
    )

    connection.commit()

    if cursor.rowcount == 0:
        connection.close()
        raise HTTPException(
            status_code=404,
            detail="Application not found"
        )

    connection.close()

    return {"message": "Application deleted"}


@app.get("/stats")
def get_statistics():

    connection = get_connection()

    total = connection.execute(
        "SELECT COUNT(*) FROM applications"
    ).fetchone()[0]

    results = connection.execute("""
        SELECT status, COUNT(*) as count
        FROM applications
        GROUP BY status
    """).fetchall()

    connection.close()

    return {
        "total_applications": total,
        "breakdown": {
            row["status"]: row["count"]
            for row in results
        }
    }