import azure.cognitiveservices.speech as speechsdk
from dotenv import load_dotenv
import os

load_dotenv()

endpoint_url = os.getenv("ENDPOINT_URL")
speech_key = os.getenv("SPEECH_KEY")

# Setting up the speech configuration
speech_config = speechsdk.SpeechConfig(subscription=speech_key, endpoint=endpoint_url)

# Create a speech recognizer using the default microphone as the audio input.
audio_config = speechsdk.audio.AudioConfig(use_default_microphone=True)
speech_recognizer = speechsdk.SpeechRecognizer(speech_config=speech_config, audio_config=audio_config)

#Event handler for recognizing speech
def recognized_handler(evt):
    print(f"Recognized: {evt.result.text}")

# Connect the event handler to the recognized event
speech_recognizer.recognized.connect(recognized_handler)

def canceled_handler(evt):
    print(f"Recognition canceled: {evt.reason}")
    if evt.reason == speechsdk.CancellationReason.Error:
        print(f"Error details: {evt.error_details}")

# Connect the event handler to the canceled event
speech_recognizer.canceled.connect(canceled_handler)


# Start continuous speech recognition
print("Say something...")
speech_recognizer.start_continuous_recognition()
