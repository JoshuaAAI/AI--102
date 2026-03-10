#!/bin/bash
# Azure AI Language - Sentiment Analysis API with Opinion Mining
# Required environment variables:
# - AZURE_LANGUAGE_ENDPOINT: Your Azure AI Language resource endpoint
# - AZURE_LANGUAGE_KEY: Your Azure AI Language API key from Azure portal

curl -s -X POST "$AZURE_LANGUAGE_ENDPOINT/language/:analyze-text?api-version=2024-11-01" \
  -H "Ocp-Apim-Subscription-Key: $AZURE_LANGUAGE_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "kind": "SentimentAnalysis",
    "parameters": { "opinionMining": true, "stringIndexType": "TextElements_v8" },
    "analysisInput": {
      "documents": [
        { "id": "1", "language": "en", "text": "Shipping was late, but support was excellent." }
      ]
    }
  }'

# Note: This API performs sentiment analysis on text with opinion mining enabled.
# Sentiment analysis returns overall sentiment (positive, negative, neutral, mixed) with confidence scores.
# Opinion mining (aspect-based sentiment) identifies specific targets (e.g., "shipping", "support") and their associated sentiments.
# The response includes document-level sentiment, sentence-level sentiment, and opinion targets with assessments.
# stringIndexType specifies how to calculate character offsets (TextElements_v8 is recommended for Unicode support).
