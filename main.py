from fastapi import FastAPI

app = FastAPI(
    title="Job Application Tracker",
    description="My first Python backend application"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Job Tracker API",
        "status": "running"
    }


@app.get("/about")
def about():
    return {
        "developer": "Python Learner",
        "version": "1.0"
    }