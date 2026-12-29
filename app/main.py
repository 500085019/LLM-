from fastapi import FastAPI
from app.router.router import router as ai_route
app = FastAPI(
    description="this is the fastapi secure llm"
)

app.include_router(ai_route)

@app.get("/")
def get_root():
    return "This is an fastapi application"



@app.get("/health")
def health_Check():
    return {
        "status" : "healthy",
        "message" : "Secure LLM API is running"
    }