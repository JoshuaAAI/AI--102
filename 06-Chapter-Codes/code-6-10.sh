#!/bin/bash
# Azure AI Speech - Fast Transcription API (Synchronous REST)
# Required environment variable:
# - SPEECH_KEY: Your Azure Speech service API key

REGION="eastus"
KEY="$SPEECH_KEY"
API="2024-11-15"

curl -s -X POST "https://${REGION}.api.cognitive.microsoft.com/speechtotext/transcriptions:transcribe?api-version=${API}" \
  -H "Ocp-Apim-Subscription-Key: ${KEY}" \
  -H "Content-Type: multipart/form-data" \
  -F 'definition={"locales":["es-ES"],"profanityFilterMode":"Masked"};type=application/json' \
  -F audio=@sample.wav;type=audio/wav

# Note: This API provides fast, synchronous transcription for audio files.
# Unlike the short audio REST API, this endpoint supports longer audio files and returns results immediately.
# Required setup:
# - Update REGION to match your Speech service region (e.g., "eastus", "westeurope")
# - Prepare an audio file: sample.wav (supports various formats and sample rates)
# The definition parameter includes:
# - locales: Array of languages to recognize (e.g., ["es-ES"] for Spanish-Spain)
# - profanityFilterMode: Options are "None", "Masked", "Removed", or "Tags"
# The response is a synchronous JSON object containing the transcription results with timestamps.
# For very long audio files requiring asynchronous processing, use the Batch Transcription API instead.
