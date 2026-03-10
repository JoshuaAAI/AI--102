#!/bin/bash

# Azure AI Document Intelligence - Compose Model with Multiple Document Types
# This script creates a composed model that can handle multiple document types
# Automatically classifies and routes documents to the appropriate specialized model

# Placeholder values - replace with your actual values:
# - ENDPOINT: Your Document Intelligence endpoint
# - API: Document Intelligence API version (e.g., 2024-11-30)
# - KEY: Your Document Intelligence subscription key (set as environment variable)

# Prerequisites:
# 1. Train individual custom models for each document type (invoice, receipt, PO)
# 2. Train a classifier model to identify document types
# 3. Have the model IDs for all trained models

ENDPOINT="https://<your-subdomain>.cognitiveservices.azure.com"
API="2024-11-30"

# Compose a model that handles multiple document types
# Composed models:
# - Accept any document type defined in docTypes
# - Automatically classify the document using the classifier
# - Route to the appropriate specialized model for analysis
# Benefits:
# - Single endpoint for multiple document types
# - Automatic document classification
# - Better accuracy with specialized models per type
curl -sS -X POST \
  "$ENDPOINT/documentintelligence/documentModels:compose?api-version=$API" \
  -H "Ocp-Apim-Subscription-Key: $KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "modelId": "finance-compose-v1",           # ID for the composed model
    "classifierId": "finance-classifier-v1",   # Trained classifier to identify doc types
    "split": "auto",                           # Auto-split multi-page documents by type
    "docTypes": {
      "invoice": { "modelId": "invoices-neural-v1" },    # Invoice-specific model
      "receipt": { "modelId": "receipts-template-v2" },  # Receipt-specific model
      "po":      { "modelId": "po-neural-v3" }           # Purchase order model
    }
  }'

# Response includes:
# - modelId: The composed model ID to use for analysis
# - docTypes: List of supported document types
# Usage: Call analyze with the composed modelId, it will auto-classify and extract fields
