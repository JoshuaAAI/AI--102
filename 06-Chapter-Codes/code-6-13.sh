#!/bin/bash
# Azure AI Speech - Text-to-Speech REST API (Token, List Voices, Synthesize)
# Required environment variable:
# - SPEECH_KEY: Your Azure Speech service API key

REGION="eastus"
KEY="$SPEECH_KEY"

# 1) Obtain access token (~10 minutes validity)
TOKEN=$(curl -s -X POST "https://${REGION}.api.cognitive.microsoft.com/sts/v1.0/issueToken" \
  -H "Ocp-Apim-Subscription-Key: ${KEY}" -d "")

# 2) List voices
curl -s -X GET "https://${REGION}.tts.speech.microsoft.com/cognitiveservices/voices/list" \
  -H "Authorization: Bearer ${TOKEN}" > voices.json

# 3) Synthesize to WAV using SSML
curl -s -X POST "https://${REGION}.tts.speech.microsoft.com/cognitiveservices/v1" \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/ssml+xml" \
  -H "X-Microsoft-OutputFormat: riff-24khz-16bit-mono-pcm" \
  --data '<speak version="1.0" xml:lang="es-ES">
            <voice name="es-ES-ElviraNeural">Hola, este es un ejemplo de síntesis.</voice>
         </speak>' \
  --output tts.wav

# Note: This script demonstrates three Text-to-Speech operations using REST API:
# 1. Obtain Access Token: Gets a bearer token valid for ~10 minutes using your subscription key
# 2. List Available Voices: Retrieves all neural and standard voices available for your region (saved to voices.json)
# 3. Synthesize Speech: Converts text to audio using SSML (Speech Synthesis Markup Language)
# 
# Required setup:
# - Update REGION to match your Speech service region (e.g., "eastus", "westeurope")
#
# SSML configuration:
# - xml:lang: Document language (e.g., "es-ES" for Spanish-Spain)
# - voice name: Specific neural voice (e.g., "es-ES-ElviraNeural", "en-US-JennyNeural")
# - X-Microsoft-OutputFormat: Audio format (riff-24khz-16bit-mono-pcm, audio-24khz-48kbitrate-mono-mp3, etc.)
#
# The synthesized audio is saved to tts.wav in the specified format.
