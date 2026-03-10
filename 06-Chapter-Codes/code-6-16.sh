#!/bin/bash
# Azure AI Speech - Real-time Avatar ICE Token (REST API)
# Required environment variable:
# - SPEECH_KEY: Your Azure Speech service API key

REGION="westus2"
KEY="$SPEECH_KEY"

curl -s -X GET "https://${REGION}.tts.speech.microsoft.com/cognitiveservices/avatar/relay/token/v1" \
  -H "Ocp-Apim-Subscription-Key: ${KEY}"

# Note: This API endpoint retrieves an ICE (Interactive Connectivity Establishment) token for real-time avatar connections.
# The ICE token is used to establish WebRTC connections for real-time talking avatar sessions.
# Required setup:
# - Update REGION to match your Speech service region (real-time avatar may have limited regional availability, e.g., "westus2", "eastus")
# Use case:
# - This token is typically used in web applications with the Azure TTS Avatar SDK for JavaScript/TypeScript
# - The token enables real-time bidirectional communication between client and Azure avatar service
# The response includes the ICE server configuration and credentials needed for WebRTC peer connection setup.
# Token validity is limited (typically several hours), so refresh as needed for long-running sessions.
