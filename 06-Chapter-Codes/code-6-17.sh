#!/bin/bash
# Azure AI Language - Conversational Language Understanding (CLU) API
# Replace the following placeholders:
# - <your-endpoint>: Your Azure AI Language resource endpoint (e.g., https://your-resource.cognitiveservices.azure.com)
# - <your-api-version>: API version (e.g., "2023-04-01")
# - <your-key>: Your Azure AI Language API key

ENDPOINT="https://<your-endpoint>"
API_VERSION="<your-api-version>"
KEY="<your-key>"

curl -sS -X POST "$ENDPOINT/language/:analyze-conversations?api-version=$API_VERSION" \
  -H "Content-Type: application/json" \
  -H "Ocp-Apim-Subscription-Key: $KEY" \
  -d '{
    "kind": "Conversation",
    "analysisInput": {
      "conversationItem": {
        "id": "1",
        "participantId": "user1",
        "modality": "text",
        "language": "en",
        "text": "Book a table for two tomorrow at 8 pm"
      }
    },
    "parameters": {
      "projectName": "restaurant-bot",
      "deploymentName": "production",
      "verbose": true,
      "stringIndexType": "TextElement_V8"
    }
  }'

# Note: This API analyzes conversational input to extract intent and entities using CLU (Conversational Language Understanding).
# Required setup:
# - Create and train a CLU project in Azure AI Language Studio
# - Deploy the trained model to a deployment (e.g., "production")
# - Replace placeholders with your actual endpoint, API version, and key
# 
# Request parameters:
# - conversationItem: The user input to analyze (text, voice transcription, etc.)
# - projectName: Your CLU project name (created in Language Studio)
# - deploymentName: The deployed model name
# - verbose: Returns additional details like confidence scores
# 
# The response includes:
# - Top intent with confidence score
# - Extracted entities with types and positions
# This is useful for building chatbots, virtual assistants, and conversational AI applications.
