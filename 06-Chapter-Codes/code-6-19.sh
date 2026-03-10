#!/bin/bash
# Azure AI Language - Deploy CLU Model (Authoring API)
# Replace the following placeholders:
# - <your-endpoint>: Your Azure AI Language resource endpoint (e.g., https://your-resource.cognitiveservices.azure.com)
# - <your-authoring-api-version>: Authoring API version (e.g., "2023-04-01")
# - <your-key>: Your Azure AI Language API key
# - <your-trained-model-label>: The label of your trained model (e.g., "model-v1")

ENDPOINT="https://<your-endpoint>"
API_VERSION_AUTH="<your-authoring-api-version>"
KEY="<your-key>"

curl -sS -X PUT \
  "$ENDPOINT/language/authoring/analyze-conversations/projects/restaurant-bot/deployments/production?api-version=$API_VERSION_AUTH" \
  -H "Ocp-Apim-Subscription-Key: $KEY" \
  -H "Content-Type: application/json" \
  -d '{
        "trainedModelLabel": "<your-trained-model-label>"
      }'

# Note: This API deploys a trained CLU (Conversational Language Understanding) model to a deployment slot.
# Required setup:
# - Create a CLU project in Azure AI Language Studio (e.g., "restaurant-bot")
# - Train a model and note the trained model label
# - Replace all placeholders with your actual values
# 
# Deployment process:
# - Project name: "restaurant-bot" (specified in URL path)
# - Deployment name: "production" (specified in URL path, can be any name like "staging", "test", etc.)
# - trainedModelLabel: The specific version of your trained model to deploy
# 
# This is an asynchronous operation. The API returns immediately, but deployment takes time.
# To check deployment status, use a GET request to the same endpoint.
# Once deployed, the model can be used via the analyze-conversations API for intent and entity extraction.
