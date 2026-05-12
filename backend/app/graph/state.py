from typing import TypedDict

class VideoState(TypedDict):
    script: str
    gender: str
    age: int
    image_path: str
    audio_path: str
    video_path: str
    final_video_path: str