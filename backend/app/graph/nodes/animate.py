# import subprocess
# import os
# from google import genai
# from google.genai import types
# import time

# client = genai.Client(api_key="AIzaSyBOwGTDMxo4lB2wjUTZ9UPZxz651GgSh6A")


# def animate_image(state):
#     random_id = os.urandom(4).hex()
#     output_video = f"app/generated/video_{random_id}.mp4"

#     with open(state["image_path"], "rb") as f:
#         image_bytes = f.read()

#     image_reference = types.VideoGenerationReferenceImage(
#         image=types.Image(
#             image_bytes=image_bytes,
#             mime_type=["image/jpeg", "image/png"],
#         ),
#         reference_type="asset"
#     )

#     prompt = f"""
#         Create a realistic talking-head video using the provided reference image. Preserve the person's identity, facial features, hairstyle, clothing, and skin tone. Synchronize accurate lip movements with the dialogue and maintain natural blinking, eye movement, and subtle head motion. Keep the character centered with a stable background. Match expressions with the script tone and generate a cinematic, human-like video for a {state["age"]}-year-old {state["gender"]}. Dialogue: {state["script"]}
#     """

#     operation = client.models.generate_videos(
#             model="veo-3.1-generate-preview",
#             prompt=prompt,
#             config=types.GenerateVideosConfig(
#                 reference_images=[image_reference],
#             ),
#         )
    
#     while not operation.done:
#         print("Waiting for video generation to complete...")
#         time.sleep(10)
#         operation = client.operations.get(operation)
    
#     client.files.download(file=video.video)

#     video = operation.response.generated_videos[0]

#     video.video.save(output_video)

#     state["video_path"] = output_video

#     return state


import requests
import time
import os


KLING_API_KEY = "ATQ8YKJY9HEbKPQMNt38yNt9R4YNyYmf"


def animate_image(state):
    random_id = os.urandom(4).hex()

    output_video = f"app/generated/video_{random_id}.mp4"

    # ----------------------------
    # 1. Upload / Host your image
    # ----------------------------
    # Kling requires a PUBLIC IMAGE URL
    # Example:
    image_url = "https://avatars.githubusercontent.com/u/159543434?v=4"

    # ----------------------------
    # 2. Prepare request
    # ----------------------------
    url = "https://api-singapore.klingai.com/v1/videos/image2video"

    headers = {
        "Authorization": f"Bearer {KLING_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model_name": "kling-v2-6",
        "image": image_url,

        "prompt": f"""
            Ask the person in the image to naturally say:
            "{state['script']}"

            Create a realistic talking-head video.
            Preserve identity, hairstyle, clothing, facial structure, and skin tone.
            Maintain natural lip sync, blinking, subtle head motion, and realistic facial expressions.
            Keep the background stable and cinematic.
            The character is a {state['age']}-year-old {state['gender']}.
        """,

        "duration": "5",

        # "std" or "pro"
        "mode": "pro",

        # turn audio ON
        "sound": "on",

        # optional
        "external_task_id": random_id
    }

    # ----------------------------
    # 3. Start generation
    # ----------------------------
    response = requests.post(
        url,
        headers=headers,
        json=payload
    )

    response.raise_for_status()

    data = response.json()

    print("Generation Started:")
    print(data)

    # ----------------------------
    # 4. Get task ID
    # ----------------------------
    task_id = data["data"]["task_id"]

    # ----------------------------
    # 5. Poll generation status
    # ----------------------------
    status_url = f"https://api-singapore.klingai.com/v1/videos/image2video/{task_id}"

    while True:

        status_response = requests.get(
            status_url,
            headers=headers
        )

        status_response.raise_for_status()

        status_data = status_response.json()

        task_status = status_data["data"]["task_status"]

        print("Current Status:", task_status)

        if task_status == "succeed":
            video_url = status_data["data"]["video_url"]
            break

        elif task_status == "failed":
            raise Exception("Video generation failed")

        time.sleep(10)

    # ----------------------------
    # 6. Download final video
    # ----------------------------
    video_response = requests.get(video_url)

    with open(output_video, "wb") as f:
        f.write(video_response.content)

    state["video_path"] = output_video

    print("Video saved at:", output_video)

    return state