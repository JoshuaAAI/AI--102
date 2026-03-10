#!/bin/bash

# Azure AI Document Intelligence - Analyze Invoice with Query Fields
# This script analyzes invoices using the prebuilt invoice model with custom query fields
# Extracts structured data from invoice documents

# Placeholder values - replace with your actual values:
# - ENDPOINT: Your Document Intelligence endpoint (e.g., https://your-subdomain.cognitiveservices.azure.com)
# - API: Document Intelligence API version (e.g., 2024-11-30)
# - KEY: Your Document Intelligence subscription key (set as environment variable)
# - urlSource: URL to your invoice document with SAS token

ENDPOINT="https://<your-subdomain>.cognitiveservices.azure.com"
API="2024-11-30"

# Analyze invoice document with custom query fields
# The prebuilt-invoice model extracts:
# - Standard invoice fields (vendor, customer, date, items, totals)
# - Custom query fields specified in the request
# Parameters:
# - features=queryFields: Enable custom field extraction
# - queryFields: Comma-separated list of custom fields to extract
curl -sS -X POST \
  "$ENDPOINT/documentintelligence/documentModels/prebuilt-invoice:analyze?_overload=analyzeDocument&api-version=$API&features=queryFields&queryFields=InvoiceId,Total" \
  -H "Ocp-Apim-Subscription-Key: $KEY" \
  -H "Content-Type: application/json" \
  -d '{ "urlSource": "https://<storage>/invoices/invoice-001.pdf?sv=..." }'

# Response includes:
# - Operation-Location header: URL to check analysis status
# - Extracted fields: InvoiceId, Total, and all standard invoice fields
# - Confidence scores for each extracted field
# Use GET on Operation-Location to retrieve the final results
