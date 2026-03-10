#!/bin/bash
# Azure AI Translator - Text Translation API
# Required environment variables:
# - TRANSLATOR_KEY: Your Azure Translator API key from Azure portal
# - TRANSLATOR_REGION: Your Azure Translator resource region (e.g., "eastus", "westeurope")

curl -s -X POST "https://api.cognitive.microsofttranslator.com/translate?api-version=3.0&to=en&to=fr" \
  -H "Ocp-Apim-Subscription-Key: $TRANSLATOR_KEY" \
  -H "Ocp-Apim-Subscription-Region: $TRANSLATOR_REGION" \
  -H "Content-Type: application/json; charset=UTF-8" \
  -d '[{ "Text": "Hola, ¿qué tal estuvo el Microsoft Build?" }]'

# Note: This API translates text to multiple target languages in a single request.
# The "to" query parameter specifies target languages (en=English, fr=French).
# Source language is auto-detected if not specified with "from" parameter.
# The response includes translations for each target language with detected source language information.
# You can translate up to 100 text elements in a single request with a maximum of 50,000 characters total.
