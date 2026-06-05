from fastapi import FastAPI
from app.routers import health

app = FastAPI(title="mediscan-ai-service")
app.include_router(health.router)

@app.get("/")
def root():
    return {"message": "Mediscan AI service is running"}
