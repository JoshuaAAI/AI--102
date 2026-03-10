#!/bin/bash

# Azure AI Language - Conversational Language Understanding (CLU) with Orchestration
# This script demonstrates how to analyze conversations using a CLU orchestration project
# Orchestration allows routing user queries to different specialized services (CLU, QnA, LUIS)

# Placeholder values - replace with your actual values:
# - ENDPOINT: Your Azure AI Language resource endpoint (e.g., https://your-resource.cognitiveservices.azure.com)
# - API_VERSION: Runtime API version (e.g., 2022-05-01)
# - KEY: Your Azure AI Language subscription key

ENDPOINT="https://<your-endpoint>"
API_VERSION="<your-api-version>"
KEY="<your-key>"

# Analyze a conversation using CLU orchestration
# The :analyze-conversations endpoint routes the query to the appropriate service
# Request parameters:
# - kind: "Conversation" for CLU analysis
# - conversationItem: Details about the user's input
#   - id: Unique identifier for the conversation item
#   - participantId: User identifier for tracking
#   - language: Language code (e.g., "en", "es")
#   - modality: Input type ("text" or "speech")
#   - text: The actual user query
# - parameters:
#   - projectName: Name of the orchestration project
#   - deploymentName: Deployment to use (e.g., "production")
#   - verbose: Include detailed prediction information
curl -sS -X POST "$ENDPOINT/language/:analyze-conversations?api-version=$API_VERSION" \
  -H "Content-Type: application/json" \
  -H "Ocp-Apim-Subscription-Key: $KEY" \
  -d '{
    "kind": "Conversation",
    "analysisInput": {
      "conversationItem": {
        "id": "1",
        "participantId": "user1",
        "language": "en",
        "modality": "text",
        "text": "How do I request a refund?"
      }
    },
    "parameters": {
      "projectName": "orchestrator",
      "deploymentName": "production",
      "verbose": true
    }
  }'

# Response includes:
# - prediction: The routing decision and intent/entity recognition
# - topIntent: The most likely intent detected
# - entities: Extracted entities from the user's query
# - targetProjectKind: Which service the query was routed to ("QuestionAnswering", "Conversation", "Luis")
# - result: The actual response from the target service
