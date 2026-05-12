from moviepy import VideoFileClip, AudioFileClip
import os

def render_video(state):
    video = VideoFileClip(state["video_path"])
    audio = AudioFileClip(state["audio_path"])

    final = video.with_audio(audio)

    random_id = os.urandom(4).hex()
    output = f"app/generated/final_video_{random_id}.mp4"

    final.write_videofile(output)

    state["final_video_path"] = output

    return state