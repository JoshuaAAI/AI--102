#!/bin/bash
# Azure AI Language - Language Detection API
# Required environment variables:
# - AZURE_LANGUAGE_ENDPOINT: Your Azure AI Language resource endpoint (e.g., https://your-resource.cognitiveservices.azure.com/)
# - AZURE_LANGUAGE_KEY: Your Azure AI Language API key from Azure portal

curl -s -X POST "$AZURE_LANGUAGE_ENDPOINT/language/:analyze-text?api-version=2024-11-01" \
  -H "Ocp-Apim-Subscription-Key: $AZURE_LANGUAGE_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "kind": "LanguageDetection",
    "analysisInput": {
      "documents": [
        { "id": "1", "text": "Bonjour à tous!" },
        { "id": "2", "text": "¿Cómo estás?" }
      ]
    }
  }'

# Note: This API detects the language of provided text documents.
# The response includes detected language codes (e.g., "fr" for French, "es" for Spanish) with confidence scores.
# You can submit multiple documents in a single request (up to 1000 documents or 1MB total).
# API version 2024-11-01 is the latest version at the time of writing.
