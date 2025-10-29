# tts_batch.py
# pip install google-cloud-texttospeech python-dotenv

import os
from pathlib import Path
from dotenv import load_dotenv
from google.cloud import texttospeech

OUTPUT_DIR = Path("googleTTSOutput")
OUTPUT_DIR.mkdir(exist_ok=True)

NRM_OUTPUT_DIR = Path("Normalized_googleTTSOutput")
NRM_OUTPUT_DIR.mkdir(exist_ok=True)

# tweets (UNNORMALIZED)
TWEETS = {
    "post1_real": (
        "did i fr get so hungover that i had to go get a hydration drip iv? yes i did. "
        "do i feel a lot better now? yes i do. will i end up doing this again, not learning my lesson? "
        "yes i will. probably. maybe not for a minute bro bc that was CRAZY."
    ),
    "post2_real": (
        "Alright @netflix and @NetflixFilm\n"
        "what I gotta do to get these #DulquerSalmaan movies added to the streaming service ASAP\n"
        "I mean...I'd be willing to pay y'all the whole $20 💸 IJS\n"
        "First up: Ustad Hotel\n"
        "Faizi learns some value life lessons from his beloved grandfather in Kerala, India"
    ),
    "post3_ai": (
        "omg 😭 can’t believe i finally grad todayyyy!! 🎓🔥 big shoutout to my fam @aarav_kumar & "
        "bestie @sofia_łódź 💕 2 yrs of no sleep lol. #GradDay2025 #blessed 🥹 check vid 👉 https://t.co/abcd1234"
    ),
}

# tweets (NORMALIZED) 
normalized_tweets = {
    "tweet1": (
        "Did I really get so hung over that I had to go get a hydration drip "
        "through an intravenous line? Yes, I did. "
        "Do I feel a lot better now? Yes, I do. "
        "Will I end up doing this again, not learning my lesson? Yes, I will, probably. "
        "Maybe not for a minute though, because that was very intense."
    ),

    "tweet2": (
        "Alright, Netflix and Netflix Film: "
        "What do I need to do to get these Dulquer Salmaan movies added to the streaming service "
        "as soon as possible? "
        "I would be willing to pay you all the full twenty dollars. "
        "First up is the film Ustad Hotel. "
        "Faizi learns some valuable life lessons from his beloved grandfather in Kerala, India."
    ),

    "tweet3_ai": (
        "Oh my God, I cannot believe that I finally graduate today. "
        "Big shoutout to my family member Aarav Kumar and my best friend Sofia Lodz. "
        "I have had two years of almost no sleep. "
        "Hashtag Graduate Day twenty twenty-five. Hashtag blessed. "
        "Please check the video linked here: t dot c o slash A B C D one two three four."
    )
}

def build_client() -> texttospeech.TextToSpeechClient:

    # Load GOOGLE_APPLICATION_CREDENTIALS from .env 
    load_dotenv()
    creds_path = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")

    # raise error if env var is missing
    if not creds_path or not os.path.exists(creds_path):
        raise RuntimeError(
            "Google credentials not found.\n"
            "Set GOOGLE_APPLICATION_CREDENTIALS in a .env file or your shell, e.g.\n"
            "GOOGLE_APPLICATION_CREDENTIALS=path/to/gcp_key.json"
        )
    return texttospeech.TextToSpeechClient()

def synthesize(text: str, out_path: Path) -> None:
    client = build_client()

    synthesis_input = texttospeech.SynthesisInput(text=text)

    voice = texttospeech.VoiceSelectionParams(
        language_code="en-US",
        ssml_gender=texttospeech.SsmlVoiceGender.NEUTRAL,
    )

    audio_config = texttospeech.AudioConfig(
        audio_encoding=texttospeech.AudioEncoding.MP3
    )

    response = client.synthesize_speech(
        input=synthesis_input, voice=voice, audio_config=audio_config
    )

    with open(out_path, "wb") as f:
        f.write(response.audio_content)

    print(f"Saved: {out_path}")

if __name__ == "__main__":
    for key, text in normalized_tweets.items():
        out_file = NRM_OUTPUT_DIR / f"{key}_googleTTS.mp3"
        synthesize(text, out_file)
    print("\nAll done! Files are in ./googleTTSOutput/")
