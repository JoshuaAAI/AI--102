#!/bin/bash
# Azure AI Speech - Batch Transcription API (Asynchronous REST)
# Required environment variable:
# - SPEECH_KEY: Your Azure Speech service API key

REGION="westeurope"
KEY="$SPEECH_KEY"
API="2024-11-15"

curl -s -X POST "https://${REGION}.api.cognitive.microsoft.com/speechtotext/transcriptions:submit?api-version=${API}" \
  -H "Ocp-Apim-Subscription-Key: ${KEY}" \
  -H "Content-Type: application/json" \
  -d '{
        "displayName": "batch-es",
        "locale": "es-ES",
        "contentContainerUrl": "https://<storage>.blob.core.windows.net/input?sv=...&sp=rl&se=...",
        "properties": {
          "wordLevelTimestampsEnabled": true,
          "diarization": { "enabled": true, "maxSpeakers": 4 },
          "timeToLiveHours": 48
        }
      }'

# Note: This API provides asynchronous batch transcription for long audio files or multiple files.
# Required setup:
# - Update REGION to match your Speech service region
# - Replace contentContainerUrl with your Azure Storage container URL containing audio files
# - The container URL must include a SAS token with Read and List permissions
# The request includes:
# - displayName: A friendly name for the transcription job
# - locale: The language to recognize (e.g., "es-ES" for Spanish-Spain)
# - wordLevelTimestampsEnabled: Returns timing for each word
# - diarization: Identifies and separates different speakers (maxSpeakers: max number of speakers expected)
# - timeToLiveHours: How long results are kept before automatic deletion
# The response includes a transcription ID. Use it to poll the status and retrieve results when processing completes.
# To check status: GET https://{REGION}.api.cognitive.microsoft.com/speechtotext/transcriptions/{transcriptionId}?api-version={API}
