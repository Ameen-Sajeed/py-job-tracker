from fastapi import FastAPI
from models import JobApplication

app = FastAPI(
    title="Job Application Tracker",
    description="My first Python backend application"
)

applications = []
    
@app.post("/applications")
def create_applications(application: JobApplication):
    new_application = application.model_dump()

    applications.append(new_application)

    return {
        "message": "Application created successfully",
        "data": new_application
    }
    
@app.get("/applications")
def get_applications():
    return applications