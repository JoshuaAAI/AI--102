# Azure AI Translator - Custom Translator using Python SDK
# This example demonstrates text translation using a custom translation model
# Custom models provide better accuracy for domain-specific content

# Installation:
# pip install requests

import os
import requests

# Environment variables required:
# TRANSLATOR_KEY: Your Azure Translator subscription key
# TRANSLATOR_REGION: Your Azure region (e.g., "eastus", "westeurope")
# CATEGORY_ID: Your custom model's Category ID from Custom Translator portal

endpoint = "https://api.cognitive.microsofttranslator.com/translate"

# Configure translation parameters
params = {
    "api-version": "3.0",
    "from": "es",  # Source language: Spanish
    "to": "en",    # Target language: English
    "category": os.environ["CATEGORY_ID"],  # Custom model ID
    "allowFallback": "false"  # Fail if custom model unavailable (don't use general model)
}

headers = {
    "Ocp-Apim-Subscription-Key": os.environ["TRANSLATOR_KEY"],
    "Ocp-Apim-Subscription-Region": os.environ["TRANSLATOR_REGION"],
    "Content-Type": "application/json; charset=UTF-8"
}

# Text to translate (can be an array of multiple text items)
body = [{"Text": "El controlador se instaló correctamente en Contoso IoT."}]

res = requests.post(endpoint, params=params, headers=headers, json=body, timeout=15)

# Check if custom model was used
# X-MT-System header format: "custom:<category-id>" confirms custom model usage
print("X-MT-Systems:", res.headers.get("X-MT-Systems"))

# Response format:
# [{
#   "translations": [{"text": "translated text", "to": "en"}]
# }]
print(res.json())
