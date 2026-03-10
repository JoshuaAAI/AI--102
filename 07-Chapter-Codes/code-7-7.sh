#!/bin/bash

# Azure AI Document Intelligence - Batch Analysis with PDF Output
# This script processes multiple documents in Azure Blob Storage in batch mode
# Creates searchable PDFs from scanned documents

# Placeholder values - replace with your actual values:
# - ENDPOINT: Your Document Intelligence endpoint
# - API: Document Intelligence API version (e.g., 2024-11-30)
# - KEY: Your Document Intelligence subscription key (set as environment variable)
# - containerUrl: Input container with SAS token containing documents to process
# - resultContainerUrl: Output container with SAS token for results

# Prerequisites:
# 1. Upload documents to Azure Blob Storage input container
# 2. Create output container for results
# 3. Generate SAS tokens with read/write permissions

ENDPOINT="https://<your-subdomain>.cognitiveservices.azure.com"
API="2024-11-30"

# Submit batch analysis job
# The prebuilt-read model extracts text from documents
# With output=pdf, creates searchable PDFs with OCR text layer
# Use cases:
# - Convert scanned PDFs to searchable PDFs
# - Extract text from images in bulk
# - Process large document collections efficiently
curl -sS -X POST \
  "$ENDPOINT/documentintelligence/documentModels/prebuilt-read:analyzeBatch?api-version=$API&output=pdf" \
  -H "Ocp-Apim-Subscription-Key: $KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "azureBlobSource": {
      "containerUrl": "https://<storage>/input?sv=...",  # Input container with documents
      "prefix": "docs/"                                  # Optional: Only process files in this folder
    },
    "resultContainerUrl": "https://<storage>/output?sv=...",  # Output container for results
    "resultPrefix": "run-2025-10-20/"                         # Optional: Prefix for output files
  }'

# Response includes:
# - Operation-Location header: URL to check batch job status
# Results are written to the output container:
# - Searchable PDFs (if output=pdf)
# - JSON result files with extracted text and layout
# Use GET on Operation-Location to monitor progress
