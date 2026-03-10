#!/bin/bash

# Azure AI Translator - Document Translation with Custom Model and Glossary
# This script translates entire documents stored in Azure Blob Storage
# Supports custom models and glossaries for specialized terminology

# Placeholder values - replace with your actual values:
# - DT_ENDPOINT: Your Azure Translator resource endpoint (e.g., https://your-resource.cognitiveservices.azure.com)
# - API: Document Translation API version (e.g., 2024-05-01)

# Prerequisites:
# 1. Upload source documents to Azure Blob Storage container
# 2. Create target container for translated documents
# 3. Generate SAS tokens with read/write permissions for containers
# 4. (Optional) Upload glossary files in TSV or XLIFF format
# 5. Set environment variables: TRANSLATOR_KEY, TRANSLATOR_REGION, CATEGORY_ID

DT_ENDPOINT="https://<your-resource>.cognitiveservices.azure.com"
API="2024-05-01"

# Submit a document translation batch job
# The API translates all documents in the source container
# Supported formats: PDF, DOCX, XLSX, PPTX, HTML, TXT, and more
# Request structure:
# - source.sourceUrl: Azure Blob Storage URL with SAS token for source container
# - targets[].targetUrl: Azure Blob Storage URL with SAS token for target container
# - targets[].language: Target language code
# - targets[].category: Custom model Category ID (optional)
# - targets[].glossaries: Array of glossary files for consistent terminology (optional)
curl -i -X POST "$DT_ENDPOINT/translator/document/batches?api-version=$API" \
  -H "Ocp-Apim-Subscription-Key: $TRANSLATOR_KEY" \
  -H "Ocp-Apim-Subscription-Region: $TRANSLATOR_REGION" \
  -H "Content-Type: application/json" \
  -d '{
        "inputs": [{
          "source": {
            "sourceUrl": "https://<storage>.blob.core.windows.net/source?sv=..."
          },
          "targets": [{
            "targetUrl": "https://<storage>.blob.core.windows.net/target?sv=...",
            "language": "en",
            "category": "'"$CATEGORY_ID"'",
            "glossaries": [{
              "glossaryUrl": "https://<storage>.blob.core.windows.net/glossaries/es-en.tsv?sv=...",
              "format": "tsv"
            }]
          }]
        }]
      }'

# Response includes:
# - id: Batch job ID for tracking status
# - Location header: URL to check translation status
# Use GET on the Location URL to monitor progress and retrieve translated documents
