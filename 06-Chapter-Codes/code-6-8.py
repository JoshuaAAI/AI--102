# Required installation: pip install azure-cognitiveservices-speech

import os
import azure.cognitiveservices.speech as speechsdk

speech_key = os.getenv("SPEECH_KEY")
service_region = os.getenv("SPEECH_REGION")

speech_config = speechsdk.SpeechConfig(subscription=speech_key, region=service_region)
speech_config.speech_recognition_language = "es-ES"

audio_config = speechsdk.AudioConfig(filename="sample.wav")

recognizer = speechsdk.SpeechRecognizer(
    speech_config=speech_config,
    audio_config=audio_config
)

result = recognizer.recognize_once()

if result.reason == speechsdk.ResultReason.RecognizedSpeech:
    print("Text:", result.text)
else:
    print("Error:", result.reason)

# Note: This example demonstrates speech-to-text conversion using Azure AI Speech SDK.
# The recognize_once method performs one-shot recognition from an audio file.
# Required environment variables:
# - SPEECH_KEY: Your Azure Speech service API key
# - SPEECH_REGION: Your Azure Speech service region (e.g., "eastus", "westeurope")
# Required files:
# - sample.wav: Audio file in WAV format (or use AudioConfig(use_default_microphone=True) for live input)
# The speech_recognition_language parameter specifies the language to recognize (e.g., "es-ES" for Spanish-Spain).
# For continuous recognition, use start_continuous_recognition() instead of recognize_once().
