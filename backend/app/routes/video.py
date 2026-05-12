from fastapi import APIRouter, UploadFile, File, Form
from app.graph.workflow import app_graph
import shutil
import os

router = APIRouter()

UPLOAD_DIR = "app/uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/generate-video")
async def generate_video(
    script: str = Form(...),
    image: UploadFile = File(...)
):
    image_path = f"{UPLOAD_DIR}/{image.filename}"

    with open(image_path, "wb") as buffer:
        shutil.copyfileobj(image.file, buffer)

    state = {
        "script": script,
        "image_path": image_path
    }

    result = app_graph.invoke(state)

    return {
        "video": result["final_video_path"]
    }