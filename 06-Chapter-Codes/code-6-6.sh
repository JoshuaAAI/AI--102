#!/bin/bash
# Azure AI Language - PII (Personally Identifiable Information) Entity Recognition API
# Required environment variables:
# - AZURE_LANGUAGE_ENDPOINT: Your Azure AI Language resource endpoint
# - AZURE_LANGUAGE_KEY: Your Azure AI Language API key from Azure portal

curl -s -X POST "$AZURE_LANGUAGE_ENDPOINT/language/:analyze-text?api-version=2024-11-01" \
  -H "Ocp-Apim-Subscription-Key: $AZURE_LANGUAGE_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "kind": "PiiEntityRecognition",
    "parameters": {
      "domain": "none",
      "piiCategories": ["Person", "PhoneNumber", "Email"],
      "stringIndexType": "TextElements_v8",
      "loggingOptOut": true
    },
    "analysisInput": {
      "documents": [
        { "id": "1", "language": "es", "text": "Llama a Pablo Piovano al 3493415005 o ppiova@hotmail.com" }
      ]
    }
  }'

# Note: This API detects and extracts personally identifiable information (PII) from text.
# The piiCategories parameter specifies which types of PII to detect (Person, PhoneNumber, Email, etc.).
# Setting domain="none" detects PII across all domains (can also specify "phi" for healthcare data).
# loggingOptOut=true prevents the service from logging your text data for service improvement.
# The response includes detected PII entities with their category, confidence score, and character offsets.
# Common PII categories: Person, Email, PhoneNumber, Address, CreditCard, SSN, DateTime, URL, IPAddress, etc.
