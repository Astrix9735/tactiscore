from fastapi import FastAPI

app = FastAPI(
    title="TactiScore API",
    version="0.1.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to TactiScore"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "tactiscore-api"
    }