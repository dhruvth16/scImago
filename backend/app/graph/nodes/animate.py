import os
import time
from app.api import client, types


def animate_image(state):
    random_id = os.urandom(4).hex()
    output_video = f"app/generated/video_{random_id}.mp4"

    with open(state["image_path"], "rb") as f:
        image_bytes = f.read()

    image_reference = types.VideoGenerationReferenceImage(
        image=types.Image(
            image_bytes=image_bytes,
            mime_type=["image/jpeg", "image/png"],
        ),
        reference_type="asset"
    )

    prompt = f"""
        Create a realistic talking-head video using the provided reference image. Preserve the person's identity, facial features, hairstyle, clothing, and skin tone. Synchronize accurate lip movements with the dialogue and maintain natural blinking, eye movement, and subtle head motion. Keep the character centered with a stable background. Match expressions with the script tone and generate a cinematic, human-like video for a {state["age"]}-year-old {state["gender"]}. Dialogue: {state["script"]}
    """

    operation = client.models.generate_videos(
            model="veo-3.1-generate-preview",
            prompt=prompt,
            config=types.GenerateVideosConfig(
                reference_images=[image_reference],
            ),
        )
    
    while not operation.done:
        print("Waiting for video generation to complete...")
        time.sleep(10)
        operation = client.operations.get(operation)
    
    client.files.download(file=video.video)

    video = operation.response.generated_videos[0]

    video.video.save(output_video)

    state["video_path"] = output_video

    return state