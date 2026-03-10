#!/bin/bash
# Azure AI Vision Image Analysis - REST API Call
# Replace the following placeholders:
# - <your-resource>: Your Azure AI Vision resource name
# - <VISION_KEY>: Your Azure AI Vision API key from Azure portal
# - <IMAGE_URL>: Public URL of the image to analyze

curl -X POST \
  "https://<your-resource>.cognitiveservices.azure.com/computervision/imageanalysis:analyze?api-version=2024-02-01&features=tags,objects,read,caption,denseCaptions,people,smartCrops&language=en" \
  -H "Ocp-Apim-Subscription-Key: <VISION_KEY>" \
  -H "Content-Type: application/json" \
  -d '{"url":"<IMAGE_URL>"}'

# Note: This API call analyzes an image from a URL using Azure AI Vision.
# Features analyzed: tags, objects, OCR text (read), caption, dense captions, people detection, and smart crops.
# The response will be a JSON object containing the analysis results for all requested features.
# API version 2024-02-01 is the latest stable version at the time of writing.
