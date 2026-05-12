from fastapi import FastAPI
from app.routes.video import router
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

app.include_router(router)

@app.get("/")
def root():
    return {"message": "AI Video Agent Running"}