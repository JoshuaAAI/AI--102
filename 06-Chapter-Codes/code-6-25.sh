#!/bin/bash

# Azure AI Translator - Custom Translator (Translation with Custom Model)
# This script translates text using a trained custom translation model
# Custom models improve translation quality for domain-specific terminology

# Prerequisites:
# 1. Create and train a custom translation model in Custom Translator portal
# 2. Deploy the model and obtain the Category ID
# 3. Set environment variables: TRANSLATOR_KEY, TRANSLATOR_REGION, CATEGORY_ID

# Translate ES->EN using your custom model (without fallback to general model)
# Parameters:
# - from: Source language code (e.g., "es" for Spanish)
# - to: Target language code (e.g., "en" for English)
# - category: Your custom model's Category ID
# - allowFallback=false: Ensures only your custom model is used (fails if model unavailable)
curl -s -X POST "https://api.cognitive.microsofttranslator.com/translate?api-version=3.0&from=es&to=en&category=$CATEGORY_ID&allowFallback=false" \
  -H "Ocp-Apim-Subscription-Key: $TRANSLATOR_KEY" \
  -H "Ocp-Apim-Subscription-Region: $TRANSLATOR_REGION" \
  -H "Content-Type: application/json; charset=UTF-8" \
  -d '[{ "Text": "El flujo de caja libre creció un 18% interanual." }]'
# The X-MT-System response header confirms if the custom model was used.
# Format: "custom:<category-id>" indicates custom model usage
