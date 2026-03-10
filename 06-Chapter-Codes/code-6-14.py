# Required installation: pip install azure-cognitiveservices-speech

import os
import azure.cognitiveservices.speech as speechsdk

speech_key = os.getenv("SPEECH_KEY")
region = os.getenv("SPEECH_REGION")

speech_config = speechsdk.SpeechConfig(subscription=speech_key, region=region)
speech_config.speech_synthesis_voice_name = "es-ES-ElviraNeural"

audio_config = speechsdk.AudioConfig(filename="output.wav")

synth = speechsdk.SpeechSynthesizer(
    speech_config=speech_config,
    audio_config=audio_config
)

result = synth.speak_text_async(
    "Hola, este es un ejemplo de síntesis con Azure AI Speech."
).get()

print(result.reason)

# Note: This example demonstrates text-to-speech synthesis using Azure AI Speech SDK.
# The SpeechSynthesizer converts text to speech audio and saves it to a file.
# Required environment variables:
# - SPEECH_KEY: Your Azure Speech service API key
# - SPEECH_REGION: Your Azure Speech service region (e.g., "eastus", "westeurope")
# Configuration:
# - speech_synthesis_voice_name: Neural voice to use (e.g., "es-ES-ElviraNeural", "en-US-JennyNeural")
# - AudioConfig: Specifies output (filename="output.wav" or use_default_speaker=True for audio playback)
# Methods:
# - speak_text_async(): Synthesizes plain text
# - speak_ssml_async(): Synthesizes SSML for advanced control (prosody, emphasis, breaks, etc.)
# The result.reason indicates success (SynthesizingAudioCompleted) or failure status.
