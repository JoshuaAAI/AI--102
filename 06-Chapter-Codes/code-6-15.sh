#!/bin/bash
# Azure AI Speech - Text-to-Speech Avatars (Create Batch Avatar Job - REST API)
# Required environment variable:
# - SPEECH_KEY: Your Azure Speech service API key

REGION="eastus"
KEY="$SPEECH_KEY"
API="2024-08-01"
JOB_ID="demo-avatar-job-001"

curl -s -X PUT "https://${REGION}.api.cognitive.microsoft.com/avatar/batchsyntheses/${JOB_ID}?api-version=${API}" \
  -H "Ocp-Apim-Subscription-Key: ${KEY}" \
  -H "Content-Type: application/json" \
  -d '{
        "inputKind": "PlainText",
        "synthesisConfig": { "voice": "es-ES-ElviraNeural" },
        "inputs": [ { "content": "Hola, soy tu avatar de Azure." } ],
        "avatarConfig": {
          "talkingAvatarCharacter": "lisa",
          "talkingAvatarStyle": "casual-sitting",
          "videoFormat": "webm",
          "videoCodec": "vp9",
          "subtitleType": "soft_embedded",
          "backgroundColor": "transparent"
        }
      }'

# Note: This API creates a batch job to generate a video with an AI talking avatar.
# Required setup:
# - Update REGION to match your Speech service region (avatar feature may have limited regional availability)
# - Update JOB_ID to a unique identifier for your batch synthesis job
#
# Configuration parameters:
# - inputKind: "PlainText" or "SSML" for more control
# - synthesisConfig.voice: Neural voice for the avatar (e.g., "es-ES-ElviraNeural")
# - inputs: Array of text content to synthesize
# - avatarConfig:
#   - talkingAvatarCharacter: Avatar character (e.g., "lisa", "casual-male", etc.)
#   - talkingAvatarStyle: Avatar pose/style (e.g., "casual-sitting", "technical-standing")
#   - videoFormat: Output format ("webm", "mp4")
#   - videoCodec: Codec to use ("vp9", "h264")
#   - subtitleType: Subtitle embedding ("soft_embedded", "hard_embedded", or "none")
#   - backgroundColor: Background color ("transparent", "#FFFFFF", etc.)
#
# The job is asynchronous. Use GET request with the same JOB_ID to check status and retrieve the video URL when completed.
