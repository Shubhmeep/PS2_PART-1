from deepgram import DeepgramClient
import os
from dotenv import load_dotenv
load_dotenv()

DEEPGRAM_API_KEY = os.getenv("DEEPGRAM_API")

TEXT_TO_SPEAK = "omg 😭 can’t believe i finally grad todayyyy!! 🎓🔥 big shoutout to my fam @aarav_kumar & bestie @sofia_łódź 💕 2 yrs of no sleep lol. #GradDay2025 #blessed 🥺 check vid 👉 https://t.co/abcd1234"
FILENAME = "tweet3_deepgram.wav"
MODEL = "aura-2-odysseus-en"

def main():
    try:
        deepgram = DeepgramClient(api_key=DEEPGRAM_API_KEY)
        
        print(f"Requesting speech for model '{MODEL}'")

        response = deepgram.speak.v1.audio.generate(
            text=TEXT_TO_SPEAK,
            model=MODEL,
            container="wav",
            encoding="linear16"
        )
        #audio_stream = response.stream.getvalue()

        with open(FILENAME, "wb") as audio_file:
            for chunk in response:
                if chunk:
                    audio_file.write(chunk)

        print(f"Successfully saved audio to {FILENAME}")

    except Exception as e:
        print(f"Exception: {e}")

if __name__ == "__main__":
    main()