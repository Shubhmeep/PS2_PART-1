import os
from pathlib import Path
from dotenv import load_dotenv
import azure.cognitiveservices.speech as speechsdk
load_dotenv()

AZURE_KEY = os.getenv("AZURE_TTS_KEY")
AZURE_REGION = os.getenv("AZURE_TTS_REGION")

if not AZURE_KEY or not AZURE_REGION:
    raise RuntimeError("Missing AZURE_TTS_KEY or AZURE_TTS_REGION in .env file.")

OUTPUT_DIR = Path("azureTTSOutput")
OUTPUT_DIR.mkdir(exist_ok=True)

NRM_OUTPUT_DIR = Path("Normalized_azureTTSOutput")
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


def synthesize_azure(text, output_path):
    """Synthesize text to speech using Azure Cognitive Services."""
    # Configure speech service
    speech_config = speechsdk.SpeechConfig(subscription=AZURE_KEY, region=AZURE_REGION)
    speech_config.speech_synthesis_voice_name = "en-US-AriaNeural"  # pleasant, neutral female voice

    audio_config = speechsdk.audio.AudioOutputConfig(filename=str(output_path))

    # Create synthesizer
    synthesizer = speechsdk.SpeechSynthesizer(speech_config=speech_config, audio_config=audio_config)

    # Synthesize speech
    result = synthesizer.speak_text_async(text).get()

    if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
        print(f"✅ Saved: {output_path}")
    elif result.reason == speechsdk.ResultReason.Canceled:
        cancellation = result.cancellation_details
        print(f"❌ Canceled: {cancellation.reason}")
        if cancellation.error_details:
            print(f"Error details: {cancellation.error_details}")

if __name__ == "__main__":
    for key, text in normalized_tweets.items():
        out_file = NRM_OUTPUT_DIR / f"{key}_azureTTS (Normalised).mp3"
        synthesize_azure(text, out_file)

    print("\nAll done! Files saved in ./azureTTSOutput/")
