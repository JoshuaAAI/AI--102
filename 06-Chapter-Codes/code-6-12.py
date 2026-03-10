# Required installation: pip install azure-cognitiveservices-speech

import os
import azure.cognitiveservices.speech as speechsdk

speech_key = os.getenv("SPEECH_KEY")
region = os.getenv("SPEECH_REGION")

tconfig = speechsdk.translation.SpeechTranslationConfig(
    subscription=speech_key,
    region=region
)
tconfig.speech_recognition_language = "es-ES"
tconfig.add_target_language("en")
tconfig.voice_name = "en-US-JennyNeural"   #optional TTS voice for translation
audio = speechsdk.AudioConfig(filename="meeting_es.wav")

translator = speechsdk.translation.TranslationRecognizer(
    translation_config=tconfig,
    audio_config=audio
)

res = translator.recognize_once()

print("Source (ES):", res.text)
print("Translation (EN):", res.translations.get("en"))

# Note: This example demonstrates real-time speech translation using Azure AI Speech SDK.
# The TranslationRecognizer performs speech-to-text in the source language and translates to target language(s).
# Required environment variables:
# - SPEECH_KEY: Your Azure Speech service API key
# - SPEECH_REGION: Your Azure Speech service region (e.g., "eastus", "westeurope")
# Required files:
# - meeting_es.wav: Audio file in Spanish (or use AudioConfig(use_default_microphone=True) for live input)
# Configuration:
# - speech_recognition_language: Source language to recognize (e.g., "es-ES" for Spanish-Spain)
# - add_target_language(): Add one or more target languages for translation (e.g., "en", "fr", "de")
# - voice_name (optional): Neural TTS voice for synthesizing the translation as speech
# For continuous translation, use start_continuous_recognition() instead of recognize_once().
