from google import genai
from google.genai import types
from pydantic import BaseModel
import json

client = genai.Client(api_key="AIzaSyBOwGTDMxo4lB2wjUTZ9UPZxz651GgSh6A")

class ReturnType(BaseModel):
    gender: str
    age: int

def evaluate_image(state):
    img_path = state["image_path"]

    with open(img_path, "rb") as f:
        image_bytes = f.read()

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[
            types.Part.from_bytes(
                data=image_bytes,
                mime_type="image/jpeg",
            ),
            "Describe the gender and age of the person in the image."
        ],
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=ReturnType,
        ),
    )

    # Parsed JSON string
    result = json.loads(response.text)

    state["gender"] = result["gender"]
    state["age"] = result["age"]

    return state