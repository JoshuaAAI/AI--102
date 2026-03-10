#!/bin/bash
# Azure AI Speech - Speech-to-Text REST API for Short Audio (≤60 seconds)
# Required environment variable:
# - SPEECH_KEY: Your Azure Speech service API key

REGION="eastus"
KEY="$SPEECH_KEY"

curl -s -X POST "https://${REGION}.stt.speech.microsoft.com/speech/recognition/conversation/cognitiveservices/v1?language=es-ES&format=detailed" \
  -H "Ocp-Apim-Subscription-Key: ${KEY}" \
  -H "Content-Type: audio/wav; codecs=audio/pcm; samplerate=16000" \
  --data-binary "@sample_16k_mono.wav"

# Note: This REST API endpoint is designed for short audio files (≤60 seconds).
# Required setup:
# - Update REGION to match your Speech service region (e.g., "eastus", "westeurope")
# - Prepare an audio file: sample_16k_mono.wav (16kHz sample rate, mono channel, PCM format)
# The language parameter specifies the recognition language (e.g., "es-ES" for Spanish-Spain).
# The format=detailed parameter returns additional metadata (confidence scores, word-level timing, etc.).
# For audio files >60 seconds, use the Batch Transcription API instead.
# The response is a JSON object containing the recognized text and optional detailed results.
