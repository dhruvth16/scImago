from google import genai
from google.genai import types
import wave
import os

client = genai.Client(api_key="AIzaSyBOwGTDMxo4lB2wjUTZ9UPZxz651GgSh6A")

os.makedirs("app/generated", exist_ok=True)

def save_wave_file(filename, pcm_data, channels=1, rate=24000, sample_width=2):
    with wave.open(filename, "wb") as wf:
        wf.setnchannels(channels)
        wf.setsampwidth(sample_width)
        wf.setframerate(rate)
        wf.writeframes(pcm_data)


def generate_voice(state):
    random_id = os.urandom(4).hex()
    output_file = f"app/generated/audio_{random_id}.wav"

    if state["gender"].lower() == "male":
        voice = "Fenrir"
    else:
        voice = "Kore"

    response = client.models.generate_content(
        model="gemini-3.1-flash-tts-preview",
        contents=state["script"],
        config=types.GenerateContentConfig(
            response_modalities=["AUDIO"],
            speech_config=types.SpeechConfig(
                voice_config=types.VoiceConfig(
                    prebuilt_voice_config=types.PrebuiltVoiceConfig(
                        voice_name=voice
                    )
                )
            ),
        )
    )

    # Extract PCM audio bytes
    audio_data = response.candidates[0].content.parts[0].inline_data.data

    # Save as WAV
    save_wave_file(output_file, audio_data)

    state["audio_path"] = output_file

    return state