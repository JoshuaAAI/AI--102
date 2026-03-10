#!/bin/bash

# Azure AI Content Understanding - Document Analysis (Preview)
# This script demonstrates the Content Understanding API for document analysis
# Provides unified access to document analysis capabilities

# Placeholder values - replace with your actual values:
# - {endpoint}: Your Azure AI Content Understanding endpoint
# - {key}: Your subscription key
# - {request-id}: Operation ID returned from the analysis request

# Prerequisites:
# 1. Create an Azure AI Content Understanding resource
# 2. Get the endpoint and subscription key
# 3. Prepare document URL (publicly accessible or with SAS token)

### Step 1: Submit Document Analysis Request
# The prebuilt-documentAnalyzer provides comprehensive document analysis:
# - Text extraction (OCR)
# - Layout analysis (tables, paragraphs, sections)
# - Key-value pairs
# - Document structure
curl -i -X POST "{endpoint}/contentunderstanding/analyzers/prebuilt-documentAnalyzer:analyze?api-version=2025-05-01-preview" \
  -H "Ocp-Apim-Subscription-Key: {key}" \
  -H "Content-Type: application/json" \
  -d '{"url":"https://github.com/Azure-Samples/azure-ai-content-understanding-python/raw/main/data/invoice.pdf"}'

# Response includes:
# - Operation-Location header: URL to check analysis status
# - request-id: Unique identifier for this analysis operation

###

### Step 2: Get Analysis Results
# Poll this endpoint until status is "Succeeded", "Failed", or "Canceled"
# Use the request-id from the Operation-Location header or response
curl -i -X GET "{endpoint}/contentunderstanding/analyzerResults/{request-id}?api-version=2025-05-01-preview" \
  -H "Ocp-Apim-Subscription-Key: {key}"

# Response includes:
# - status: Current operation status (NotStarted, Running, Succeeded, Failed)
# - result: Analysis results when status is Succeeded
#   - contents: Extracted text and structure
#   - tables: Detected tables with cells
#   - keyValuePairs: Form fields and values
# - error: Error details if status is Failed
