from fastapi import FastAPI


app = FastAPI(
    description="this is the fastapi secure llm"
)

@app.get("/")
def get_root():
    return "This is an fastapi application"
