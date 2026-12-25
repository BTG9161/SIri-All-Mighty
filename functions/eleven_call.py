import os

from elevenlabs import save
from dotenv import load_dotenv
from elevenlabs.core import ApiError
from elevenlabs.client import ElevenLabs


# Load environment variables (API keys, etc.)
load_dotenv()

HACK_CLUB_API_KEY = os.getenv("HACK_CLUB_API_KEY")


# Initialize ElevenLabs TTS client
eleven_client = ElevenLabs(
    api_key=os.getenv("ELEVENLABS_API_KEY")
)

def eleven_call(reply):
    try:
        audio = eleven_client.text_to_speech.convert(
            text     = reply,
            voice_id = "pFZP5JQG7iQjIQuC4Bku",
            model_id = "eleven_multilingual_v2",
            )

            # Save audio file
        save(audio, "output.mp3")
    
    except Exception as e:
        if isinstance(e, ApiError):
            if HACK_CLUB_API_KEY:

                import requests

                def hackclub_TTS(reply):
                    API_URL = "https://ai.hackclub.com/proxy/v1/replicate/models/minimax/speech-02-turbo/predictions"
                    headers = {
                        "Authorization": f"Bearer {HACK_CLUB_API_KEY}",
                        "Content-Type": "application/json",
                        "Prefer": "wait"
                    }
                    payload = {
                        "input":{
                            "text": reply,
                            "emotion": "calm",
                            "voice_id": "English_Wiselady",
                            "language_boost": "English",
                            "english_normalization": True,
                            "speed": 1.5
                        }
                    }

                    try:
                        response = requests.post(
                            API_URL,
                            headers=headers,
                            json=payload,
                            timeout=120
                        )

                        result = response.json()
                        audio_url = result["output"]
                        audio_response = requests.get(audio_url, timeout=60)

                        save(audio_response.content, "output.mp3")

                    except Exception as e:
                        return f"Error: {e}"
                
                hackclub_TTS(reply)
        

if __name__ == "__main__":
    x = eleven_call("WOW, what a great day!")
    print (x)
    print ("this was done")

